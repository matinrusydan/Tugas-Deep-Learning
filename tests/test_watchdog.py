# -*- coding: utf-8 -*-
"""
Unit tests for Real-Time Cyber-Physical Safety Watchdog.
Verifies that:
1. If OFFSET_TIME does not advance for > 200 ms, control is disengaged and reset.
2. If sdkActive is False, control is disengaged and reset.
3. If paused is True, control is disengaged and reset.
4. Normal telemetry stream keeps control engaged.
"""

import os
import sys
import unittest

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.actuator import ETS2Actuator, TelemetryWatchdog, ManualOverrideDetector


class MockTimeProvider:
    def __init__(self, start_time: float = 100.0):
        self.current_time = start_time

    def get_time(self) -> float:
        return self.current_time

    def advance(self, delta_sec: float):
        self.current_time += delta_sec


class TestWatchdog(unittest.TestCase):

    def setUp(self):
        self.time_provider = MockTimeProvider(100.0)
        self.watchdog = TelemetryWatchdog(
            timeout_sec=0.200,
            time_provider=self.time_provider.get_time
        )
        self.override_detector = ManualOverrideDetector(key_state_getter=lambda vk: False)
        self.actuator = ETS2Actuator(
            override_detector=self.override_detector,
            watchdog=self.watchdog,
            auto_enable=True
        )

    def tearDown(self):
        self.actuator.close()

    def test_watchdog_frozen_offset_time_disengages(self):
        """
        Safety Rule: If OFFSET_TIME freezes for > 200 ms, control must disengage
        and commands must be neutralized immediately.
        """
        self.assertTrue(self.actuator.is_engaged)

        # Frame 1: at t=100.0s, OFFSET_TIME = 100000
        applied = self.actuator.apply(
            throttle=0.4,
            brake=0.0,
            telemetry_time=100000,
            sdk_active=True,
            paused=False
        )
        self.assertTrue(applied)
        self.assertEqual(self.actuator.current_throttle, 0.4)

        # Simulator freezes: advance clock by 250 ms (> 200 ms timeout), OFFSET_TIME still 100000
        self.time_provider.advance(0.250)
        applied = self.actuator.apply(
            throttle=0.4,
            brake=0.0,
            telemetry_time=100000,
            sdk_active=True,
            paused=False
        )
        self.assertFalse(applied)
        self.assertFalse(self.actuator.is_engaged)
        self.assertEqual(self.actuator.current_throttle, 0.0)
        self.assertEqual(self.actuator.current_brake, 0.0)
        self.assertIn("OFFSET_TIME frozen", self.actuator.last_disengage_reason or "")

    def test_watchdog_sdk_active_false_disengages(self):
        """
        Safety Rule: If player returns to game menu (sdkActive=False), control disengages.
        """
        self.assertTrue(self.actuator.is_engaged)

        applied = self.actuator.apply(
            throttle=0.5,
            brake=0.0,
            telemetry_time=100000,
            sdk_active=False,
            paused=False
        )
        self.assertFalse(applied)
        self.assertFalse(self.actuator.is_engaged)
        self.assertEqual(self.actuator.current_throttle, 0.0)
        self.assertIn("sdkActive is False", self.actuator.last_disengage_reason or "")

    def test_watchdog_paused_true_disengages(self):
        """
        Safety Rule: If game is paused, control disengages and neutralizes outputs.
        """
        self.assertTrue(self.actuator.is_engaged)

        applied = self.actuator.apply(
            throttle=0.5,
            brake=0.0,
            telemetry_time=100000,
            sdk_active=True,
            paused=True
        )
        self.assertFalse(applied)
        self.assertFalse(self.actuator.is_engaged)
        self.assertEqual(self.actuator.current_throttle, 0.0)
        self.assertIn("Game is paused", self.actuator.last_disengage_reason or "")

    def test_watchdog_healthy_stream_keeps_engaged(self):
        """
        Normal Operation: Continuously advancing OFFSET_TIME within timeout keep ADAS engaged.
        """
        self.assertTrue(self.actuator.is_engaged)

        telemetry_time = 100000
        for _ in range(10):
            self.time_provider.advance(0.050)  # 50 ms progression (20 Hz)
            telemetry_time += 50
            applied = self.actuator.apply(
                throttle=0.3,
                brake=0.0,
                telemetry_time=telemetry_time,
                sdk_active=True,
                paused=False
            )
            self.assertTrue(applied)
            self.assertTrue(self.actuator.is_engaged)
            self.assertEqual(self.actuator.current_throttle, 0.3)


if __name__ == "__main__":
    unittest.main()
