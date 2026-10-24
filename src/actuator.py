# -*- coding: utf-8 -*-
"""
Module: actuator.py
Description: Safe virtual actuator interface for Euro Truck Simulator 2 using vgamepad.
             Provides controlled throttle and brake actuation, emergency global kill-switch,
             automatic neutral reset, real-time cyber-physical watchdog, and isolated manual
             override detection (keyboard and optional XInput controller).
"""

import os
import sys
import time
import json
import ctypes
from typing import Optional, Tuple, Callable, List, Dict, Any

try:
    import vgamepad as vg
    VGAMEPAD_AVAILABLE = True
except ImportError:
    vg = None
    VGAMEPAD_AVAILABLE = False


# Win32 Virtual Key Codes
VK_MAP: Dict[str, int] = {
    "SPACE": 0x20,
    "DOWN": 0x28,
    "UP": 0x26,
    "S": 0x53,
    "W": 0x57,
    "A": 0x41,
    "D": 0x44,
    "F9": 0x78,
    "F10": 0x79,
    "ESCAPE": 0x1B,
}

VK_SPACE = 0x20
VK_DOWN = 0x28
VK_S = 0x53
VK_W = 0x57
VK_UP = 0x26
VK_F10 = 0x79  # Global Kill-switch (Not bound by default in ETS2)


# XInput C-ABI Structures
class XINPUT_GAMEPAD(ctypes.Structure):
    _fields_ = [
        ("wButtons", ctypes.c_ushort),
        ("bLeftTrigger", ctypes.c_ubyte),
        ("bRightTrigger", ctypes.c_ubyte),
        ("sThumbLX", ctypes.c_short),
        ("sThumbLY", ctypes.c_short),
        ("sThumbRX", ctypes.c_short),
        ("sThumbRY", ctypes.c_short),
    ]


class XINPUT_STATE(ctypes.Structure):
    _fields_ = [
        ("dwPacketNumber", ctypes.c_ulong),
        ("Gamepad", XINPUT_GAMEPAD),
    ]


def default_win32_key_state(vk_code: int) -> bool:
    """Check physical keyboard key state using Win32 GetAsyncKeyState."""
    if sys.platform != "win32":
        return False
    state = ctypes.windll.user32.GetAsyncKeyState(vk_code)
    return bool(state & 0x8000)


class TelemetryWatchdog:
    """
    Real-Time Cyber-Physical Safety Watchdog.
    Monitors telemetry vitality and game engine execution state.
    
    SAFETY RULE:
    If OFFSET_TIME has not updated for > 200 ms, OR sdkActive is False, OR paused is True,
    control is immediately disengaged and inputs are neutralized.
    """

    def __init__(
        self,
        timeout_sec: float = 0.200,
        time_provider: Callable[[], float] = time.monotonic
    ):
        self.timeout_sec = timeout_sec
        self.time_provider = time_provider
        self.last_telemetry_time_val: Optional[int] = None
        self.last_change_wallclock: Optional[float] = None

    def check(
        self,
        telemetry_time_timestamp: int,
        sdk_active: bool,
        paused: bool
    ) -> Tuple[bool, Optional[str]]:
        """
        Evaluate simulation vitality.
        Returns: (is_safe, failure_reason)
        """
        now = self.time_provider()

        # Check 1: sdkActive
        if not sdk_active:
            return False, "Watchdog: sdkActive is False (Simulator session inactive)"

        # Check 2: paused
        if paused:
            return False, "Watchdog: Game is paused"

        # Check 3: telemetry timestamp progression
        if self.last_telemetry_time_val is None:
            self.last_telemetry_time_val = telemetry_time_timestamp
            self.last_change_wallclock = now
            return True, None

        if telemetry_time_timestamp != self.last_telemetry_time_val:
            # Telemetry timestamp has advanced -> update last change timestamp
            self.last_telemetry_time_val = telemetry_time_timestamp
            self.last_change_wallclock = now
            return True, None
        else:
            # Timestamp has not changed
            frozen_duration = now - self.last_change_wallclock
            if frozen_duration > self.timeout_sec:
                return (
                    False,
                    f"Watchdog: Telemetry OFFSET_TIME frozen for {frozen_duration*1000:.1f} ms "
                    f"(> {self.timeout_sec*1000:.0f} ms limit)"
                )
            return True, None

    def reset(self):
        """Reset watchdog state tracking."""
        self.last_telemetry_time_val = None
        self.last_change_wallclock = None


class ManualOverrideDetector:
    """
    Detects manual driver intervention directly from physical human input channels.
    
    CRITICAL ARCHITECTURAL GUARANTEE:
    This detector strictly inspects physical human inputs (keyboard hardware state and
    optional physical XInput controller) and NEVER inspects the game's internal telemetry
    channel `truck_f.userBrake`. This prevents ADAS virtual gamepad braking from causing
    circular false-positive disengagements.
    
    DOCUMENTATION NOTE:
    Default detection monitors physical keyboard input via Win32 GetAsyncKeyState.
    An optional physical XInput controller polling mechanism is provided for setups
    where the human driver uses a physical controller/steering wheel.
    """

    def __init__(
        self,
        config_path: Optional[str] = None,
        key_state_getter: Callable[[int], bool] = default_win32_key_state,
        killswitch_vk: Optional[int] = None,
        brake_keys: Optional[List[int]] = None,
        enable_xinput_polling: Optional[bool] = None,
        xinput_controller_index: int = 0,
        xinput_brake_threshold: float = 0.10
    ):
        self.key_state_getter = key_state_getter
        
        # Load configuration if provided
        cfg = {}
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, "r", encoding="utf-8") as f:
                    cfg = json.load(f)
            except Exception as e:
                print(f"[OVERRIDE_DETECTOR] Warning: Failed to load config from {config_path}: {e}")
        elif os.path.exists("config/controls.json"):
            try:
                with open("config/controls.json", "r", encoding="utf-8") as f:
                    cfg = json.load(f)
            except Exception:
                pass

        # Resolve Kill-Switch key
        if killswitch_vk is not None:
            self.killswitch_vk = killswitch_vk
        else:
            ks_name = cfg.get("killswitch_key", "F10").upper()
            self.killswitch_vk = VK_MAP.get(ks_name, VK_F10)

        # Resolve Brake keys
        if brake_keys is not None:
            self.brake_keys = brake_keys
        else:
            key_names = cfg.get("override_keys", ["S", "DOWN", "SPACE"])
            resolved = []
            for k in key_names:
                k_up = str(k).upper()
                if k_up in VK_MAP:
                    resolved.append(VK_MAP[k_up])
                elif len(k_up) == 1:
                    resolved.append(ord(k_up))
            self.brake_keys = resolved or [VK_S, VK_DOWN, VK_SPACE]

        # XInput Polling configuration
        if enable_xinput_polling is not None:
            self.enable_xinput_polling = enable_xinput_polling
        else:
            self.enable_xinput_polling = cfg.get("enable_xinput_polling", False)

        self.xinput_controller_index = cfg.get("xinput_controller_index", xinput_controller_index)
        self.xinput_brake_threshold = cfg.get("xinput_brake_threshold", xinput_brake_threshold)

        # Initialize XInput library if enabled
        self._xinput_dll = None
        if self.enable_xinput_polling and sys.platform == "win32":
            for dll_name in ["xinput1_4.dll", "xinput1_3.dll", "xinput9_1_0.dll"]:
                try:
                    self._xinput_dll = ctypes.windll.LoadLibrary(dll_name)
                    break
                except Exception:
                    continue

    def is_killswitch_pressed(self) -> bool:
        """Returns True if the global kill-switch key is depressed."""
        return self.key_state_getter(self.killswitch_vk)

    def is_human_keyboard_brake_pressed(self) -> bool:
        """Returns True if any configured physical keyboard brake key is depressed."""
        for vk in self.brake_keys:
            if self.key_state_getter(vk):
                return True
        return False

    def is_physical_xinput_brake_pressed(self) -> Tuple[bool, float]:
        """
        Poll physical XInput controller left trigger.
        Returns: (is_pressed, trigger_float)
        """
        if not self._xinput_dll:
            return False, 0.0

        state = XINPUT_STATE()
        res = self._xinput_dll.XInputGetState(self.xinput_controller_index, ctypes.byref(state))
        if res == 0:  # ERROR_SUCCESS
            lt_val = state.Gamepad.bLeftTrigger / 255.0
            if lt_val >= self.xinput_brake_threshold:
                return True, lt_val
        return False, 0.0

    def check_disengagement(self) -> Tuple[bool, Optional[str]]:
        """
        Check if manual override or kill-switch requires disengagement.
        Returns: (disengage_required, reason_string)
        """
        # 1. Kill-Switch check (Highest Priority)
        if self.is_killswitch_pressed():
            return True, f"Global Emergency Kill-Switch Activated (Key 0x{self.killswitch_vk:02X})"

        # 2. Keyboard Human Brake Override
        if self.is_human_keyboard_brake_pressed():
            return True, "Driver Physical Brake Override Detected"

        # 3. Optional Physical XInput Controller Override
        if self.enable_xinput_polling:
            xinput_pressed, val = self.is_physical_xinput_brake_pressed()
            if xinput_pressed:
                return True, f"Driver Physical XInput Controller Brake Override Detected (LT={val:.2f})"

        return False, None


class ETS2Actuator:
    """
    Virtual Xbox 360 controller actuator for ETS2 longitudinal & lateral control.
    Integrates real-time watchdog and manual override detector.
    """

    def __init__(
        self,
        override_detector: Optional[ManualOverrideDetector] = None,
        watchdog: Optional[TelemetryWatchdog] = None,
        auto_enable: bool = False
    ):
        if not VGAMEPAD_AVAILABLE:
            raise RuntimeError("vgamepad package is not available. Please install vgamepad and ViGEmBus.")

        self._pad = vg.VX360Gamepad()
        self.override_detector = override_detector or ManualOverrideDetector()
        self.watchdog = watchdog or TelemetryWatchdog(timeout_sec=0.200)
        self.is_engaged: bool = auto_enable
        self.is_killed: bool = False
        self.last_disengage_reason: Optional[str] = None
        
        # Current applied values
        self.current_throttle: float = 0.0
        self.current_brake: float = 0.0
        self.current_steer: float = 0.0

        # Always start at neutral
        self.reset()

    def engage(self):
        """Engage the ADAS actuator control."""
        if self.is_killed:
            print("[ACTUATOR] Cannot engage: Kill-switch was activated. Call unkill() first.")
            return
        self.is_engaged = True
        self.last_disengage_reason = None
        self.watchdog.reset()
        print("[ACTUATOR] Engaged: ADAS in control.")

    def disengage(self, reason: str = "Manual Disengage"):
        """Disengage ADAS and immediately reset controls to neutral."""
        self.is_engaged = False
        self.last_disengage_reason = reason
        self.reset()
        print(f"[ACTUATOR] Disengaged: {reason}. Controls reset to neutral.")

    def trigger_killswitch(self, reason: str = "Kill-Switch Pressed"):
        """Emergency kill-switch: locks out engagement and zeroes all outputs."""
        self.is_killed = True
        self.disengage(reason)
        print(f"[ACTUATOR ALERT] EMERGENCY KILL-SWITCH ACTIVATED: {reason}")

    def unkill(self):
        """Reset kill-switch lockout."""
        self.is_killed = False
        print("[ACTUATOR] Kill-switch cleared. Actuator ready for engagement.")

    def reset(self):
        """Reset all virtual controller triggers and joysticks to neutral (zero)."""
        self.current_throttle = 0.0
        self.current_brake = 0.0
        self.current_steer = 0.0
        
        self._pad.right_trigger_float(0.0)
        self._pad.left_trigger_float(0.0)
        self._pad.left_joystick_float(x_value_float=0.0, y_value_float=0.0)
        self._pad.update()

    def apply(
        self,
        throttle: float,
        brake: float,
        steer: float = 0.0,
        telemetry_time: Optional[int] = None,
        sdk_active: Optional[bool] = None,
        paused: Optional[bool] = None
    ) -> bool:
        """
        Apply controlled throttle, brake, and steering inputs.
        
        Args:
            throttle: Normalized throttle [0.0, 1.0]
            brake: Normalized brake [0.0, 1.0]
            steer: Normalized steer [-1.0, 1.0] (0.0 is center)
            telemetry_time: Optional OFFSET_TIME timestamp for watchdog verification
            sdk_active: Optional sdkActive flag for watchdog
            paused: Optional paused flag for watchdog
            
        Returns:
            True if inputs were applied successfully, False if disengaged/inhibited.
        """
        # 1. Watchdog Vitality Check (if telemetry parameters provided)
        if telemetry_time is not None and sdk_active is not None and paused is not None:
            is_safe, watchdog_reason = self.watchdog.check(telemetry_time, sdk_active, paused)
            if not is_safe:
                self.disengage(watchdog_reason or "Watchdog Triggered")
                return False

        # 2. Check for manual override or emergency kill-switch
        disengage_needed, reason = self.override_detector.check_disengagement()
        if disengage_needed:
            if "Kill-Switch" in (reason or ""):
                self.trigger_killswitch(reason)
            else:
                self.disengage(reason)
            return False

        # 3. Check if currently engaged
        if not self.is_engaged or self.is_killed:
            self.reset()
            return False

        # 4. Clamp values strictly
        throttle_clamped = max(0.0, min(1.0, float(throttle)))
        brake_clamped = max(0.0, min(1.0, float(brake)))
        steer_clamped = max(-1.0, min(1.0, float(steer)))

        # 5. Enforce mutual exclusion: do not apply throttle and brake simultaneously
        if brake_clamped > 0.05:
            throttle_clamped = 0.0

        self.current_throttle = throttle_clamped
        self.current_brake = brake_clamped
        self.current_steer = steer_clamped

        # 6. Send to virtual Xbox 360 controller
        self._pad.right_trigger_float(throttle_clamped)
        self._pad.left_trigger_float(brake_clamped)
        self._pad.left_joystick_float(x_value_float=steer_clamped, y_value_float=0.0)
        self._pad.update()
        return True

    def close(self):
        """Cleanly reset and release virtual gamepad."""
        try:
            self.reset()
        except Exception:
            pass
        self.is_engaged = False


if __name__ == "__main__":
    print("Testing ETS2Actuator with Watchdog & Config...")
    actuator = ETS2Actuator(auto_enable=True)
    
    print("Testing Watchdog timeout (>200 ms with frozen OFFSET_TIME)...")
    t0 = 1000000  # constant timestamp
    actuator.apply(throttle=0.3, brake=0.0, telemetry_time=t0, sdk_active=True, paused=False)
    time.sleep(0.25)  # 250 ms freeze
    applied = actuator.apply(throttle=0.3, brake=0.0, telemetry_time=t0, sdk_active=True, paused=False)
    print(f"Applied after freeze: {applied} (Expected: False), Engaged: {actuator.is_engaged}")
    print(f"Disengage Reason: {actuator.last_disengage_reason}")
    actuator.close()
