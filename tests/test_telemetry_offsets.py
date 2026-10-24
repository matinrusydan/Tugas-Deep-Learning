# -*- coding: utf-8 -*-
"""
Tests for SCSTelemetryReader byte offsets against C++ struct definitions.
Header source: telemetry/include/scs-telemetry-common.hpp (Tag V.1.12.1)
URL: https://raw.githubusercontent.com/RenCloud/scs-sdk-plugin/V.1.12.1/scs-telemetry/inc/scs-telemetry-common.hpp
"""

import os
import sys
import unittest
import ctypes

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.telemetry_reader import SCSTelemetryReader, TelemetryData


# ---------------------------------------------------------------------------
# C-ABI Struct Definitions matching scs-telemetry-common.hpp (V.1.12.1)
# ---------------------------------------------------------------------------

class ScsValues(ctypes.Structure):
    _fields_ = [
        ("telemetry_plugin_revision", ctypes.c_uint32),
        ("version_major", ctypes.c_uint32),
        ("version_minor", ctypes.c_uint32),
        ("game", ctypes.c_uint32),
        ("telemetry_version_game_major", ctypes.c_uint32),
        ("telemetry_version_game_minor", ctypes.c_uint32),
    ]


class CommonUi(ctypes.Structure):
    _fields_ = [("time_abs", ctypes.c_uint32)]


class ConfigUi(ctypes.Structure):
    _fields_ = [
        ("gears", ctypes.c_uint32),
        ("gears_reverse", ctypes.c_uint32),
        ("retarderStepCount", ctypes.c_uint32),
        ("truckWheelCount", ctypes.c_uint32),
        ("selectorCount", ctypes.c_uint32),
        ("time_abs_delivery", ctypes.c_uint32),
        ("maxTrailerCount", ctypes.c_uint32),
        ("unitCount", ctypes.c_uint32),
        ("plannedDistanceKm", ctypes.c_uint32),
    ]


class TruckUi(ctypes.Structure):
    _fields_ = [
        ("shifterSlot", ctypes.c_uint32),
        ("retarderBrake", ctypes.c_uint32),
        ("lightsAuxFront", ctypes.c_uint32),
        ("lightsAuxRoof", ctypes.c_uint32),
        ("truck_wheelSubstance", ctypes.c_uint32 * 16),
        ("hshifterPosition", ctypes.c_uint32 * 32),
        ("hshifterBitmask", ctypes.c_uint32 * 32),
    ]


class GameplayUi(ctypes.Structure):
    _fields_ = [
        ("jobDeliveredDeliveryTime", ctypes.c_uint32),
        ("jobStartingTime", ctypes.c_uint32),
        ("jobFinishedTime", ctypes.c_uint32),
    ]


class CommonI(ctypes.Structure):
    _fields_ = [("restStop", ctypes.c_int32)]


class TruckI(ctypes.Structure):
    _fields_ = [
        ("gear", ctypes.c_int32),
        ("gearDashboard", ctypes.c_int32),
        ("hshifterResulting", ctypes.c_int32 * 32),
    ]


class GameplayI(ctypes.Structure):
    _fields_ = [("jobDeliveredEarnedXp", ctypes.c_int32)]


class CommonF(ctypes.Structure):
    _fields_ = [("scale", ctypes.c_float)]


class ConfigF(ctypes.Structure):
    _fields_ = [
        ("fuelCapacity", ctypes.c_float),
        ("fuelWarningFactor", ctypes.c_float),
        ("adblueCapacity", ctypes.c_float),
        ("adblueWarningFactor", ctypes.c_float),
        ("airPressureWarning", ctypes.c_float),
        ("airPressurEmergency", ctypes.c_float),
        ("oilPressureWarning", ctypes.c_float),
        ("waterTemperatureWarning", ctypes.c_float),
        ("batteryVoltageWarning", ctypes.c_float),
        ("engineRpmMax", ctypes.c_float),
        ("gearDifferential", ctypes.c_float),
        ("cargoMass", ctypes.c_float),
        ("truckWheelRadius", ctypes.c_float * 16),
        ("gearRatiosForward", ctypes.c_float * 24),
        ("gearRatiosReverse", ctypes.c_float * 8),
        ("unitMass", ctypes.c_float),
    ]


class TruckF(ctypes.Structure):
    _fields_ = [
        ("speed", ctypes.c_float),
        ("engineRpm", ctypes.c_float),
        ("userSteer", ctypes.c_float),
        ("userThrottle", ctypes.c_float),
        ("userBrake", ctypes.c_float),
        ("userClutch", ctypes.c_float),
        ("gameSteer", ctypes.c_float),
        ("gameThrottle", ctypes.c_float),
        ("gameBrake", ctypes.c_float),
        ("gameClutch", ctypes.c_float),
        ("cruiseControlSpeed", ctypes.c_float),
        ("airPressure", ctypes.c_float),
        ("brakeTemperature", ctypes.c_float),
        ("fuel", ctypes.c_float),
        ("fuelAvgConsumption", ctypes.c_float),
        ("fuelRange", ctypes.c_float),
        ("adblue", ctypes.c_float),
        ("oilPressure", ctypes.c_float),
        ("oilTemperature", ctypes.c_float),
        ("waterTemperature", ctypes.c_float),
        ("batteryVoltage", ctypes.c_float),
        ("lightsDashboard", ctypes.c_float),
        ("wearEngine", ctypes.c_float),
        ("wearTransmission", ctypes.c_float),
        ("wearCabin", ctypes.c_float),
        ("wearChassis", ctypes.c_float),
        ("wearWheels", ctypes.c_float),
        ("truckOdometer", ctypes.c_float),
        ("routeDistance", ctypes.c_float),
        ("routeTime", ctypes.c_float),
        ("speedLimit", ctypes.c_float),
        ("truck_wheelSuspDeflection", ctypes.c_float * 16),
        ("truck_wheelVelocity", ctypes.c_float * 16),
        ("truck_wheelSteering", ctypes.c_float * 16),
        ("truck_wheelRotation", ctypes.c_float * 16),
        ("truck_wheelLift", ctypes.c_float * 16),
        ("truck_wheelLiftOffset", ctypes.c_float * 16),
    ]


class ScsTelemetryMapStruct(ctypes.Structure):
    _fields_ = [
        ("sdkActive", ctypes.c_bool),
        ("placeHolder", ctypes.c_char * 3),
        ("paused", ctypes.c_bool),
        ("placeHolder2", ctypes.c_char * 3),
        ("time", ctypes.c_uint64),
        ("simulatedTime", ctypes.c_uint64),
        ("renderTime", ctypes.c_uint64),
        ("multiplayerTimeOffset", ctypes.c_int64),
        ("scs_values", ScsValues),
        ("common_ui", CommonUi),
        ("config_ui", ConfigUi),
        ("truck_ui", TruckUi),
        ("gameplay_ui", GameplayUi),
        ("buffer_ui", ctypes.c_char * 48),
        ("common_i", CommonI),
        ("truck_i", TruckI),
        ("gameplay_i", GameplayI),
        ("buffer_i", ctypes.c_char * 56),
        ("common_f", CommonF),
        ("config_f", ConfigF),
        ("truck_f", TruckF),
    ]


class TestTelemetryOffsets(unittest.TestCase):
    """Verifies that offsets defined in SCSTelemetryReader match scsTelemetryMap_s exactly."""

    def test_zone1_offsets(self):
        computed_sdk_active = ScsTelemetryMapStruct.sdkActive.offset
        computed_paused = ScsTelemetryMapStruct.paused.offset
        computed_time = ScsTelemetryMapStruct.time.offset

        self.assertEqual(computed_sdk_active, 0)
        self.assertEqual(computed_paused, 4)
        self.assertEqual(computed_time, 8)

        self.assertEqual(SCSTelemetryReader.OFFSET_SDK_ACTIVE, computed_sdk_active)
        self.assertEqual(SCSTelemetryReader.OFFSET_PAUSED, computed_paused)
        self.assertEqual(SCSTelemetryReader.OFFSET_TIME, computed_time)

    def test_zone2_version_offsets(self):
        zone2_base = ScsTelemetryMapStruct.scs_values.offset
        computed_rev = zone2_base + ScsValues.telemetry_plugin_revision.offset
        computed_ver_maj = zone2_base + ScsValues.version_major.offset
        computed_ver_min = zone2_base + ScsValues.version_minor.offset
        computed_game = zone2_base + ScsValues.game.offset

        self.assertEqual(computed_rev, 40)
        self.assertEqual(computed_ver_maj, 44)
        self.assertEqual(computed_ver_min, 48)
        self.assertEqual(computed_game, 52)

        self.assertEqual(SCSTelemetryReader.OFFSET_PLUGIN_REVISION, computed_rev)
        self.assertEqual(SCSTelemetryReader.OFFSET_VERSION_MAJOR, computed_ver_maj)
        self.assertEqual(SCSTelemetryReader.OFFSET_VERSION_MINOR, computed_ver_min)
        self.assertEqual(SCSTelemetryReader.OFFSET_GAME, computed_game)

    def test_zone4_truck_f_offsets(self):
        zone4_truck_f_base = ScsTelemetryMapStruct.truck_f.offset
        computed_speed = zone4_truck_f_base + TruckF.speed.offset
        computed_throttle = zone4_truck_f_base + TruckF.userThrottle.offset
        computed_brake = zone4_truck_f_base + TruckF.userBrake.offset
        computed_speed_limit = zone4_truck_f_base + TruckF.speedLimit.offset

        self.assertEqual(computed_speed, 948)
        self.assertEqual(computed_throttle, 960)
        self.assertEqual(computed_brake, 964)
        self.assertEqual(computed_speed_limit, 1068)

        self.assertEqual(SCSTelemetryReader.OFFSET_SPEED, computed_speed)
        self.assertEqual(SCSTelemetryReader.OFFSET_USER_THROTTLE, computed_throttle)
        self.assertEqual(SCSTelemetryReader.OFFSET_USER_BRAKE, computed_brake)
        self.assertEqual(SCSTelemetryReader.OFFSET_SPEED_LIMIT, computed_speed_limit)

    def test_reader_offline_behavior(self):
        reader = SCSTelemetryReader()
        data = reader.read()
        self.assertIsInstance(data, TelemetryData)
        if not SCSTelemetryReader.is_shared_memory_available():
            self.assertFalse(data.connected)
            self.assertFalse(data.game_running)
            self.assertFalse(data.sdk_active)
            self.assertIn("game tidak berjalan", data.status_message)


if __name__ == "__main__":
    unittest.main()
