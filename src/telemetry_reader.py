# -*- coding: utf-8 -*-
"""
Module: telemetry_reader
Description: Reads real-time telemetry from Euro Truck Simulator 2 via SCS SDK
             shared memory map (Local\\SCSTelemetry).
"""

import mmap
import struct
from dataclasses import dataclass
from typing import Optional


@dataclass
class TelemetryData:
    connected: bool = False
    sdk_active: bool = False
    paused: bool = False
    
    # Speed variables (Native in m/s, converted to km/h)
    speed_ms: float = 0.0
    speed_kmh: float = 0.0
    
    # Navigation speed limit variables (Native in m/s, converted to km/h)
    speed_limit_ms: float = 0.0
    speed_limit_kmh: float = 0.0
    
    # User input controls (for override / disengagement detection)
    user_throttle: float = 0.0
    user_brake: float = 0.0
    
    # Special semantic state flags
    is_unrestricted_autobahn: bool = False  # True if limit == 0.0 m/s
    is_opposing_or_unmapped: bool = False   # True if limit < 0.0 m/s
    is_reverse: bool = False                # True if speed < 0.0 m/s


class SCSTelemetryReader:
    MAP_NAME = "Local\\SCSTelemetry"
    MAP_SIZE = 32 * 1024  # 32 KB buffer mapped by RenCloud scs-sdk-plugin

    # Byte offsets according to scs-telemetry-common.hpp / scsTelemetryMap_s:
    OFFSET_SDK_ACTIVE = 0       # bool (1 byte)
    OFFSET_PAUSED = 4           # bool (1 byte)
    OFFSET_SPEED = 948          # float (4 bytes, truck_f.speed in m/s)
    OFFSET_USER_THROTTLE = 960  # float (4 bytes, truck_f.userThrottle)
    OFFSET_USER_BRAKE = 964     # float (4 bytes, truck_f.userBrake)
    OFFSET_SPEED_LIMIT = 1068   # float (4 bytes, truck_f.speedLimit in m/s)

    def __init__(self):
        self._mmap: Optional[mmap.mmap] = None
        self._is_connected: bool = False

    def connect(self) -> bool:
        """Attempt to connect to the shared memory block created by ETS2 plugin."""
        try:
            self._mmap = mmap.mmap(0, self.MAP_SIZE, self.MAP_NAME, access=mmap.ACCESS_READ)
            self._is_connected = True
            return True
        except FileNotFoundError:
            self._is_connected = False
            self._mmap = None
            return False
        except Exception as e:
            self._is_connected = False
            self._mmap = None
            return False

    @property
    def is_connected(self) -> bool:
        return self._is_connected

    def read(self) -> TelemetryData:
        """Read and parse the latest telemetry frame from shared memory."""
        if not self._is_connected or self._mmap is None:
            if not self.connect():
                return TelemetryData(connected=False)

        try:
            self._mmap.seek(0)
            
            # Read sdkActive and paused flags
            sdk_active = bool(struct.unpack("?", self._mmap[self.OFFSET_SDK_ACTIVE:self.OFFSET_SDK_ACTIVE + 1])[0])
            paused = bool(struct.unpack("?", self._mmap[self.OFFSET_PAUSED:self.OFFSET_PAUSED + 1])[0])

            # Read truck speed (m/s)
            speed_ms = struct.unpack("f", self._mmap[self.OFFSET_SPEED:self.OFFSET_SPEED + 4])[0]
            
            # Read user pedal inputs (0.0 to 1.0)
            user_throttle = struct.unpack("f", self._mmap[self.OFFSET_USER_THROTTLE:self.OFFSET_USER_THROTTLE + 4])[0]
            user_brake = struct.unpack("f", self._mmap[self.OFFSET_USER_BRAKE:self.OFFSET_USER_BRAKE + 4])[0]

            # Read navigation speed limit (m/s)
            speed_limit_ms = struct.unpack("f", self._mmap[self.OFFSET_SPEED_LIMIT:self.OFFSET_SPEED_LIMIT + 4])[0]

            # Unit conversions: 1 m/s = 3.6 km/h
            speed_kmh = speed_ms * 3.6
            
            # Semantic interpretation of speed limit
            is_unrestricted = abs(speed_limit_ms) < 1e-4
            is_opposing = speed_limit_ms < -1e-4
            
            if is_unrestricted:
                speed_limit_kmh = 0.0
            elif is_opposing:
                speed_limit_kmh = -1.0  # Invalid / opposing traffic
            else:
                speed_limit_kmh = speed_limit_ms * 3.6

            return TelemetryData(
                connected=True,
                sdk_active=sdk_active,
                paused=paused,
                speed_ms=speed_ms,
                speed_kmh=speed_kmh,
                speed_limit_ms=speed_limit_ms,
                speed_limit_kmh=speed_limit_kmh,
                user_throttle=user_throttle,
                user_brake=user_brake,
                is_unrestricted_autobahn=is_unrestricted,
                is_opposing_or_unmapped=is_opposing,
                is_reverse=speed_ms < -1e-4
            )

        except Exception as e:
            # Memory mapping might be closed if game exited
            self._is_connected = False
            if self._mmap is not None:
                try:
                    self._mmap.close()
                except Exception:
                    pass
                self._mmap = None
            return TelemetryData(connected=False)

    def close(self):
        """Release shared memory handle."""
        if self._mmap is not None:
            try:
                self._mmap.close()
            except Exception:
                pass
            self._mmap = None
        self._is_connected = False


if __name__ == "__main__":
    reader = SCSTelemetryReader()
    print("Testing SCSTelemetryReader connection...")
    if reader.connect():
        print("[SUCCESS] Connected to Local\\SCSTelemetry!")
        data = reader.read()
        print(f"SDK Active: {data.sdk_active}, Paused: {data.paused}")
        print(f"Truck Speed: {data.speed_kmh:.1f} km/h ({data.speed_ms:.2f} m/s)")
        print(f"Speed Limit: {data.speed_limit_kmh:.1f} km/h ({data.speed_limit_ms:.2f} m/s)")
    else:
        print("[INFO] Local\\SCSTelemetry shared memory not found. Make sure ETS2 is running with the plugin installed.")
