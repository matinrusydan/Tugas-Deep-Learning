# -*- coding: utf-8 -*-
"""
Tests for Manual Override Detection and Isolation.
Verifies that:
1. ADAS braking outputs do NOT trigger false positive disengagements.
2. Physical human brake inputs immediately trigger disengagement.
3. Emergency kill-switch (F10) triggers lockout disengagement.
4. Contrasts against a naive telemetry-dependent detector that falsely disengages.
"""

import os
import sys
import unittest

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.actuator import (
    ManualOverrideDetector,
    ETS2Actuator,
    VK_S,
    VK_DOWN,
    VK_F10,
    VK_SPACE
)


class MockKeyController:
    """Mock key state provider simulating physical keyboard hardware state."""
    def __init__(self):
        self.pressed_keys = set()

    def press(self, vk: int):
        self.pressed_keys.add(vk)

    def release(self, vk: int):
        self.pressed_keys.discard(vk)

    def get_state(self, vk: int) -> bool:
        return vk in self.pressed_keys


class TestOverrideIsolation(unittest.TestCase):

    def setUp(self):
        self.mock_keys = MockKeyController()
        self.detector = ManualOverrideDetector(key_state_getter=self.mock_keys.get_state)
        self.actuator = ETS2Actuator(override_detector=self.detector, auto_enable=True)

    def tearDown(self):
        self.actuator.close()

    def test_adas_brake_does_not_trigger_disengage(self):
        """
        Proof of Isolation:
        Applying 100% brake through ADAS actuator must NOT register as a manual
        override on the physical keyboard hook / poller.
        """
        self.assertTrue(self.actuator.is_engaged)
        
        # ADAS commands maximum braking
        success = self.actuator.apply(throttle=0.0, brake=1.0)
        self.assertTrue(success)
        self.assertEqual(self.actuator.current_brake, 1.0)
        self.assertEqual(self.actuator.current_throttle, 0.0)

        # Verification: Physical detector reports NO human override
        override_needed, reason = self.detector.check_disengagement()
        self.assertFalse(override_needed)
        self.assertIsNone(reason)

        # Actuator remains actively engaged
        self.assertTrue(self.actuator.is_engaged)

    def test_human_brake_triggers_immediate_disengage(self):
        """
        Driver Intervention:
        When a human driver physically presses the brake pedal (e.g. 'S' or 'Down Arrow'),
        the actuator must immediately disengage and reset outputs to neutral.
        """
        self.assertTrue(self.actuator.is_engaged)

        # ADAS was cruising with throttle
        self.actuator.apply(throttle=0.6, brake=0.0)
        self.assertEqual(self.actuator.current_throttle, 0.6)

        # Driver presses 'S' (physical brake)
        self.mock_keys.press(VK_S)
        
        # Detector flags override
        override_needed, reason = self.detector.check_disengagement()
        self.assertTrue(override_needed)
        self.assertIn("Driver Physical Brake Override Detected", reason)

        # Next actuator update must disengage and neutralize controls
        success = self.actuator.apply(throttle=0.6, brake=0.0)
        self.assertFalse(success)
        self.assertFalse(self.actuator.is_engaged)
        self.assertEqual(self.actuator.current_throttle, 0.0)
        self.assertEqual(self.actuator.current_brake, 0.0)
        self.assertIn("Driver Physical Brake Override Detected", self.actuator.last_disengage_reason)

    def test_emergency_killswitch_f10(self):
        """
        Global Emergency Kill-Switch:
        Pressing F10 must disengage ADAS and lock out further actuation until unkill().
        """
        self.assertTrue(self.actuator.is_engaged)

        # Human presses F10
        self.mock_keys.press(VK_F10)

        override_needed, reason = self.detector.check_disengagement()
        self.assertTrue(override_needed)
        self.assertIn("Kill-Switch", reason)

        # Actuator applies update
        success = self.actuator.apply(throttle=0.5, brake=0.0)
        self.assertFalse(success)
        self.assertTrue(self.actuator.is_killed)
        self.assertFalse(self.actuator.is_engaged)

        # Re-engaging without unkill is rejected
        self.mock_keys.release(VK_F10)
        self.actuator.engage()
        self.assertFalse(self.actuator.is_engaged)

        # Unkill allows re-engagement
        self.actuator.unkill()
        self.actuator.engage()
        self.assertTrue(self.actuator.is_engaged)

    def test_contrast_with_naive_telemetry_override(self):
        """
        Demonstrates the failure mode of a naive telemetry-dependent check:
        In ETS2, vgamepad injection causes truck_f.userBrake to report > 0.
        A naive system monitoring userBrake directly would experience self-disengagement.
        """
        def naive_telemetry_check(telemetry_user_brake: float) -> bool:
            return telemetry_user_brake > 0.05

        # When ADAS applies 80% brake, the game telemetry channel receives 0.8
        adas_command_brake = 0.8
        simulated_game_telemetry_brake = adas_command_brake

        # Naive detector fails by triggering false disengage
        naive_disengaged = naive_telemetry_check(simulated_game_telemetry_brake)
        self.assertTrue(naive_disengaged, "Naive check falsely trips on ADAS's own brake command!")

        # Physical detector succeeds by ignoring game telemetry channel and isolating human input
        physical_disengaged, _ = self.detector.check_disengagement()
        self.assertFalse(physical_disengaged, "Physical detector correctly ignores ADAS brake command.")

    def test_config_loading_custom_keys(self):
        """Verifies that custom keys from config/controls.json or explicit dict are respected."""
        custom_detector = ManualOverrideDetector(
            key_state_getter=self.mock_keys.get_state,
            killswitch_vk=0x1B,  # ESC
            brake_keys=[0x41]     # 'A' key
        )
        self.assertEqual(custom_detector.killswitch_vk, 0x1B)
        self.assertIn(0x41, custom_detector.brake_keys)
        
        self.mock_keys.press(0x41)
        needed, reason = custom_detector.check_disengagement()
        self.assertTrue(needed)
        self.assertIn("Driver Physical Brake Override Detected", reason)
        self.mock_keys.release(0x41)


if __name__ == "__main__":
    unittest.main()
