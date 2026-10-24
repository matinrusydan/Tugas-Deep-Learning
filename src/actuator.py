# -*- coding: utf-8 -*-
"""
Module: actuator.py
Description: Safe virtual actuator interface for Euro Truck Simulator 2 using vgamepad.
             Provides controlled throttle and brake actuation, emergency global kill-switch,
             automatic neutral reset, and isolated manual override detection.
"""

import sys
import time
import ctypes
from typing import Optional, Tuple, Callable

try:
    import vgamepad as vg
    VGAMEPAD_AVAILABLE = True
except ImportError:
    vg = None
    VGAMEPAD_AVAILABLE = False


# Win32 Virtual Key Codes
VK_SPACE = 0x20
VK_DOWN = 0x28
VK_S = 0x53
VK_W = 0x57
VK_UP = 0x26
VK_F10 = 0x79  # Global Kill-switch (Not bound by default in ETS2)


def default_win32_key_state(vk_code: int) -> bool:
    """Check physical keyboard key state using Win32 GetAsyncKeyState."""
    if sys.platform != "win32":
        return False
    # Most significant bit set indicates key is currently pressed down
    state = ctypes.windll.user32.GetAsyncKeyState(vk_code)
    return bool(state & 0x8000)


class ManualOverrideDetector:
    """
    Detects manual driver intervention directly from physical human input channels.
    
    CRITICAL ARCHITECTURAL GUARANTEE:
    This detector strictly inspects physical human inputs (keyboard / physical controller)
    and NEVER inspects the game's internal telemetry channel `truck_f.userBrake`.
    This guarantees that ADAS actuator brake commands (sent via vgamepad) do NOT
    cause false positive disengagement.
    """

    def __init__(
        self,
        key_state_getter: Callable[[int], bool] = default_win32_key_state,
        killswitch_vk: int = VK_F10
    ):
        self.key_state_getter = key_state_getter
        self.killswitch_vk = killswitch_vk
        
        # Keys considered manual braking in ETS2 default keyboard layouts:
        # S (Brake/Reverse), Down Arrow (Secondary Brake), Space (Handbrake)
        self.brake_keys = [VK_S, VK_DOWN, VK_SPACE]
        # Keys considered manual throttle:
        self.throttle_keys = [VK_W, VK_UP]

    def is_killswitch_pressed(self) -> bool:
        """Returns True if the global kill-switch key (default F10) is depressed."""
        return self.key_state_getter(self.killswitch_vk)

    def is_human_brake_pressed(self) -> bool:
        """Returns True if any physical human brake key (S, Down, Space) is depressed."""
        for vk in self.brake_keys:
            if self.key_state_getter(vk):
                return True
        return False

    def is_human_throttle_pressed(self) -> bool:
        """Returns True if any physical human throttle key (W, Up) is depressed."""
        for vk in self.throttle_keys:
            if self.key_state_getter(vk):
                return True
        return False

    def check_disengagement(self) -> Tuple[bool, Optional[str]]:
        """
        Check if manual override or kill-switch requires disengagement.
        Returns: (disengage_required, reason_string)
        """
        if self.is_killswitch_pressed():
            return True, f"Global Emergency Kill-Switch Activated (Key 0x{self.killswitch_vk:02X})"

        if self.is_human_brake_pressed():
            return True, "Driver Physical Brake Override Detected"

        return False, None


class ETS2Actuator:
    """
    Virtual Xbox 360 controller actuator for ETS2 longitudinal & lateral control.
    """

    def __init__(
        self,
        override_detector: Optional[ManualOverrideDetector] = None,
        auto_enable: bool = False
    ):
        if not VGAMEPAD_AVAILABLE:
            raise RuntimeError("vgamepad package is not available. Please install vgamepad and ViGEmBus.")

        self._pad = vg.VX360Gamepad()
        self.override_detector = override_detector or ManualOverrideDetector()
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

    def apply(self, throttle: float, brake: float, steer: float = 0.0) -> bool:
        """
        Apply controlled throttle, brake, and steering inputs.
        
        Args:
            throttle: Normalized throttle [0.0, 1.0]
            brake: Normalized brake [0.0, 1.0]
            steer: Normalized steer [-1.0, 1.0] (0.0 is center)
            
        Returns:
            True if inputs were applied successfully, False if disengaged/inhibited.
        """
        # 1. Check for manual override or emergency kill-switch
        disengage_needed, reason = self.override_detector.check_disengagement()
        if disengage_needed:
            if "Kill-Switch" in (reason or ""):
                self.trigger_killswitch(reason)
            else:
                self.disengage(reason)
            return False

        # 2. Check if currently engaged
        if not self.is_engaged or self.is_killed:
            self.reset()
            return False

        # 3. Clamp values strictly
        throttle_clamped = max(0.0, min(1.0, float(throttle)))
        brake_clamped = max(0.0, min(1.0, float(brake)))
        steer_clamped = max(-1.0, min(1.0, float(steer)))

        # 4. Enforce mutual exclusion: do not apply throttle and brake simultaneously
        if brake_clamped > 0.05:
            throttle_clamped = 0.0

        self.current_throttle = throttle_clamped
        self.current_brake = brake_clamped
        self.current_steer = steer_clamped

        # 5. Send to virtual Xbox 360 controller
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
    print("Testing ETS2Actuator standalone...")
    detector = ManualOverrideDetector()
    actuator = ETS2Actuator(override_detector=detector)
    
    print("Engaging actuator...")
    actuator.engage()
    
    print("Applying test throttle 0.25...")
    applied = actuator.apply(throttle=0.25, brake=0.0)
    print(f"Applied successfully: {applied}")
    time.sleep(0.5)
    
    print("Applying test brake 0.50 (should override throttle)...")
    applied = actuator.apply(throttle=0.25, brake=0.50)
    print(f"Applied successfully: {applied}, Current Throttle: {actuator.current_throttle}, Brake: {actuator.current_brake}")
    time.sleep(0.5)
    
    print("Resetting to neutral...")
    actuator.reset()
    actuator.disengage("Test Complete")
    actuator.close()
    print("[SUCCESS] Actuator test completed cleanly.")
