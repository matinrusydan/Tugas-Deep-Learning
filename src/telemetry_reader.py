# -*- coding: utf-8 -*-
"""
Module: telemetry_reader
Description: Reads real-time telemetry from Euro Truck Simulator 2 via SCS SDK
             shared memory map (Local\\SCSTelemetry).
"""

import sys
import time
import mmap
import struct
import ctypes
from dataclasses import dataclass
from typing import Optional


@dataclass
class TelemetryData:
    connected: bool = False
    game_running: bool = False
    sdk_active: bool = False
    paused: bool = False
    
    # Plugin & Game Version Metadata
    plugin_revision: int = 0
    version_major: int = 0
    version_minor: int = 0
    game_id: int = 0  # 1 = ETS2, 2 = ATS, 0 = Unknown
    time_timestamp: int = 0
    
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
    is_unrestricted_autobahn: bool = False  # Candidate: limit == 0.0 m/s (perlu diukur)
    is_opposing_or_unmapped: bool = False   # Candidate: limit < 0.0 m/s (perlu diukur)
    is_reverse: bool = False                # speed < 0.0 m/s
    
    status_message: str = "Game tidak berjalan"


class SCSTelemetryReader:
    MAP_NAME = "Local\\SCSTelemetry"
    MAP_SIZE = 32 * 1024  # 32 KB buffer mapped by RenCloud scs-sdk-plugin

    # Byte offsets according to scs-telemetry-common.hpp / scsTelemetryMap_s (Tag V.1.12.1):
    OFFSET_SDK_ACTIVE = 0           # bool (1 byte)
    OFFSET_PAUSED = 4               # bool (1 byte)
    OFFSET_TIME = 8                 # unsigned long long (8 bytes)
    OFFSET_PLUGIN_REVISION = 40     # unsigned int (4 bytes)
    OFFSET_VERSION_MAJOR = 44       # unsigned int (4 bytes)
    OFFSET_VERSION_MINOR = 48       # unsigned int (4 bytes)
    OFFSET_GAME = 52                # unsigned int (4 bytes)
    OFFSET_SPEED = 948              # float (4 bytes, truck_f.speed in m/s)
    OFFSET_USER_THROTTLE = 960      # float (4 bytes, truck_f.userThrottle)
    OFFSET_USER_BRAKE = 964         # float (4 bytes, truck_f.userBrake)
    OFFSET_SPEED_LIMIT = 1068       # float (4 bytes, truck_f.speedLimit in m/s)

    FILE_MAP_READ = 0x0004

    def __init__(self):
        self._mmap: Optional[mmap.mmap] = None
        self._is_connected: bool = False

    @staticmethod
    def is_shared_memory_available() -> bool:
        """Check using Win32 OpenFileMappingW to avoid creating a phantom blank mapping."""
        if sys.platform != "win32":
            return False
        h_map = ctypes.windll.kernel32.OpenFileMappingW(
            SCSTelemetryReader.FILE_MAP_READ,
            False,
            SCSTelemetryReader.MAP_NAME
        )
        if h_map != 0:
            ctypes.windll.kernel32.CloseHandle(h_map)
            return True
        return False

    def connect(self) -> bool:
        """
        Attempt to connect to the shared memory block created by the ETS2 telemetry plugin.
        Strict verification:
        1. Checks if the mapping already exists via OpenFileMappingW (does not create empty map).
        2. Verifies that the memory is not a fresh blank map (checks version/time).
        """
        if not self.is_shared_memory_available():
            self._is_connected = False
            self._mmap = None
            return False

        try:
            self._mmap = mmap.mmap(0, self.MAP_SIZE, self.MAP_NAME, access=mmap.ACCESS_READ)
            
            # Quick sanity check on content to make sure it's not all zeros
            rev, ver_maj, ver_min = struct.unpack("3I", self._mmap[self.OFFSET_PLUGIN_REVISION:self.OFFSET_PLUGIN_REVISION + 12])
            time_val = struct.unpack("Q", self._mmap[self.OFFSET_TIME:self.OFFSET_TIME + 8])[0]
            
            if rev == 0 and ver_maj == 0 and time_val == 0:
                # Blank / newly created mapping by another process, game not actually running
                self._is_connected = False
                self._mmap.close()
                self._mmap = None
                return False

            self._is_connected = True
            return True
        except Exception:
            self._is_connected = False
            if self._mmap is not None:
                try:
                    self._mmap.close()
                except Exception:
                    pass
                self._mmap = None
            return False

    @property
    def is_connected(self) -> bool:
        return self._is_connected

    def read(self) -> TelemetryData:
        """
        Read and parse the latest telemetry frame from shared memory.
        Success is strictly defined as: sdkActive == True AND game is running.
        If mapping is blank or not created by the game, reports 'game tidak berjalan'.
        """
        if not self._is_connected or self._mmap is None:
            if not self.connect():
                return TelemetryData(
                    connected=False,
                    game_running=False,
                    sdk_active=False,
                    status_message="game tidak berjalan"
                )

        try:
            self._mmap.seek(0)
            
            # Read sdkActive and paused flags
            sdk_active = bool(struct.unpack("?", self._mmap[self.OFFSET_SDK_ACTIVE:self.OFFSET_SDK_ACTIVE + 1])[0])
            paused = bool(struct.unpack("?", self._mmap[self.OFFSET_PAUSED:self.OFFSET_PAUSED + 1])[0])

            # Read time and version metadata
            time_val = struct.unpack("Q", self._mmap[self.OFFSET_TIME:self.OFFSET_TIME + 8])[0]
            plugin_rev = struct.unpack("I", self._mmap[self.OFFSET_PLUGIN_REVISION:self.OFFSET_PLUGIN_REVISION + 4])[0]
            ver_major = struct.unpack("I", self._mmap[self.OFFSET_VERSION_MAJOR:self.OFFSET_VERSION_MAJOR + 4])[0]
            ver_minor = struct.unpack("I", self._mmap[self.OFFSET_VERSION_MINOR:self.OFFSET_VERSION_MINOR + 4])[0]
            game_id = struct.unpack("I", self._mmap[self.OFFSET_GAME:self.OFFSET_GAME + 4])[0]

            # Read truck speed (m/s)
            speed_ms = struct.unpack("f", self._mmap[self.OFFSET_SPEED:self.OFFSET_SPEED + 4])[0]
            
            # Read user pedal inputs (0.0 to 1.0)
            user_throttle = struct.unpack("f", self._mmap[self.OFFSET_USER_THROTTLE:self.OFFSET_USER_THROTTLE + 4])[0]
            user_brake = struct.unpack("f", self._mmap[self.OFFSET_USER_BRAKE:self.OFFSET_USER_BRAKE + 4])[0]

            # Read navigation speed limit (m/s)
            speed_limit_ms = struct.unpack("f", self._mmap[self.OFFSET_SPEED_LIMIT:self.OFFSET_SPEED_LIMIT + 4])[0]

            # Evaluate game_running status
            game_running = (ver_major > 0 or plugin_rev > 0) and time_val > 0

            if not game_running:
                return TelemetryData(
                    connected=False,
                    game_running=False,
                    sdk_active=False,
                    status_message="game tidak berjalan"
                )

            # Determine success status message
            if sdk_active:
                status_msg = "aktif (sdkActive=True)"
            else:
                status_msg = "game berjalan (menu/loading - sdkActive=False)"

            # Unit conversions: 1 m/s = 3.6 km/h
            speed_kmh = speed_ms * 3.6
            
            # Semantic interpretation of speed limit (to be measured/verified)
            is_unrestricted = abs(speed_limit_ms) < 1e-4
            is_opposing = speed_limit_ms < -1e-4
            
            if is_unrestricted:
                speed_limit_kmh = 0.0
            elif is_opposing:
                speed_limit_kmh = -1.0  # Invalid / opposing traffic (to be tested)
            else:
                speed_limit_kmh = speed_limit_ms * 3.6

            return TelemetryData(
                connected=True,
                game_running=game_running,
                sdk_active=sdk_active,
                paused=paused,
                plugin_revision=plugin_rev,
                version_major=ver_major,
                version_minor=ver_minor,
                game_id=game_id,
                time_timestamp=time_val,
                speed_ms=speed_ms,
                speed_kmh=speed_kmh,
                speed_limit_ms=speed_limit_ms,
                speed_limit_kmh=speed_limit_kmh,
                user_throttle=user_throttle,
                user_brake=user_brake,
                is_unrestricted_autobahn=is_unrestricted,
                is_opposing_or_unmapped=is_opposing,
                is_reverse=speed_ms < -1e-4,
                status_message=status_msg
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
            return TelemetryData(
                connected=False,
                game_running=False,
                sdk_active=False,
                status_message=f"game tidak berjalan ({e})"
            )

    def close(self):
        """Release shared memory handle."""
        if self._mmap is not None:
            try:
                self._mmap.close()
            except Exception:
                pass
            self._mmap = None
        self._is_connected = False


def self_check_loop():
    """
    Self-check diagnostic routine running at 1 Hz.
    Prints sdkActive, paused, speed (km/h), and speed limit (km/h) per second.
    If the game is not running, reports 'game tidak berjalan'.
    """
    print("=" * 70)
    print("   ETS2 Telemetry Reader Self-Check (--self-check, 1 Hz)")
    print("=" * 70)
    print("Mengecek koneksi ke Local\\SCSTelemetry... Tekan Ctrl+C untuk berhenti.")

    reader = SCSTelemetryReader()
    try:
        while True:
            data = reader.read()
            if not data.connected or not data.game_running:
                print(f"[{time.strftime('%H:%M:%S')}] Status: game tidak berjalan")
            else:
                limit_str = f"{data.speed_limit_kmh:.1f} km/h" if data.speed_limit_kmh >= 0 else "N/A"
                print(
                    f"[{time.strftime('%H:%M:%S')}] "
                    f"sdkActive={data.sdk_active} | "
                    f"paused={data.paused} | "
                    f"speed={data.speed_kmh:5.1f} km/h | "
                    f"speed_limit={limit_str} | "
                    f"plugin_rev={data.plugin_revision} | "
                    f"game_ver={data.version_major}.{data.version_minor}"
                )
            time.sleep(1.0)
    except KeyboardInterrupt:
        print("\nSelf-check dihentikan oleh pengguna.")
    finally:
        reader.close()


if __name__ == "__main__":
    if "--self-check" in sys.argv:
        self_check_loop()
    else:
        reader = SCSTelemetryReader()
        print("Testing SCSTelemetryReader connection...")
        data = reader.read()
        if data.connected and data.game_running and data.sdk_active:
            print("[SUCCESS] Connected to Local\\SCSTelemetry (Game running & SDK active)!")
            print(f"Plugin Revision : {data.plugin_revision}")
            print(f"Game Version    : {data.version_major}.{data.version_minor} (Game ID: {data.game_id})")
            print(f"SDK Active      : {data.sdk_active}, Paused: {data.paused}")
            print(f"Truck Speed     : {data.speed_kmh:.1f} km/h ({data.speed_ms:.2f} m/s)")
            print(f"Speed Limit     : {data.speed_limit_kmh:.1f} km/h ({data.speed_limit_ms:.2f} m/s)")
        else:
            print(f"[STATUS] {data.status_message}")
            print("Gunakan flag '--self-check' untuk memantau status secara berkala (1 Hz).")
