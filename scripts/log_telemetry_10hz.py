# -*- coding: utf-8 -*-
"""
Script: log_telemetry_10hz.py
Description: High-frequency (10 Hz) telemetry logging script for Euro Truck Simulator 2.
             Captures actual truck speed, navigation speed limits, plugin revision,
             and game version to CSV for telemetry vs visual speed sign analysis.
"""

import os
import sys
import time
import csv
from datetime import datetime

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.telemetry_reader import SCSTelemetryReader


def run_logger(output_csv: str = None, duration_sec: float = None):
    os.makedirs("outputs/telemetry_logs", exist_ok=True)
    if output_csv is None:
        ts_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_csv = f"outputs/telemetry_logs/telemetry_log_{ts_str}.csv"

    reader = SCSTelemetryReader()
    print("=" * 70)
    print("   ETS2 10 Hz Telemetry Logger (SCS SDK / Local\\SCSTelemetry)")
    print("=" * 70)
    print(f"Output CSV : {output_csv}")
    print("Sampling   : 10 Hz (100 ms interval)")
    print("Waiting for game telemetry and active driving session...")

    # Wait for active connection and driving session
    last_print = 0
    while True:
        data = reader.read()
        if data.connected and data.game_running and data.sdk_active:
            print(f"\n[CONNECTED] Game running (ETS2 v{data.version_major}.{data.version_minor}, Plugin rev {data.plugin_revision}).")
            print("SDK is active. Starting 10 Hz logging session. Press Ctrl+C to stop.")
            break
        
        now = time.monotonic()
        if now - last_print > 1.0:
            status = data.status_message if data.connected else "game tidak berjalan"
            print(f"  [Waiting] Status: {status}...", end="\r")
            last_print = now
        time.sleep(0.5)

    fieldnames = [
        "timestamp_iso",
        "elapsed_sec",
        "plugin_revision",
        "game_version_major",
        "game_version_minor",
        "game_id",
        "sdk_active",
        "paused",
        "speed_ms",
        "speed_kmh",
        "speed_limit_ms",
        "speed_limit_kmh",
        "user_throttle",
        "user_brake",
        "is_unrestricted_autobahn",
        "is_opposing_or_unmapped"
    ]

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        start_time = time.monotonic()
        frame_idx = 0

        try:
            while True:
                loop_start = time.monotonic()
                elapsed = loop_start - start_time

                if duration_sec and elapsed >= duration_sec:
                    print(f"\n[INFO] Target duration of {duration_sec}s reached.")
                    break

                data = reader.read()
                if not data.connected or not data.game_running:
                    print(f"\n[WARNING] Game connection lost: {data.status_message}")
                    break

                row = {
                    "timestamp_iso": datetime.now().isoformat(),
                    "elapsed_sec": f"{elapsed:.3f}",
                    "plugin_revision": data.plugin_revision,
                    "game_version_major": data.version_major,
                    "game_version_minor": data.version_minor,
                    "game_id": data.game_id,
                    "sdk_active": data.sdk_active,
                    "paused": data.paused,
                    "speed_ms": f"{data.speed_ms:.4f}",
                    "speed_kmh": f"{data.speed_kmh:.2f}",
                    "speed_limit_ms": f"{data.speed_limit_ms:.4f}",
                    "speed_limit_kmh": f"{data.speed_limit_kmh:.2f}",
                    "user_throttle": f"{data.user_throttle:.3f}",
                    "user_brake": f"{data.user_brake:.3f}",
                    "is_unrestricted_autobahn": data.is_unrestricted_autobahn,
                    "is_opposing_or_unmapped": data.is_opposing_or_unmapped
                }
                writer.writerow(row)
                frame_idx += 1

                # Live status display every 10 frames (1 sec)
                if frame_idx % 10 == 0:
                    f.flush()
                    limit_str = "No Limit" if data.is_unrestricted_autobahn else f"{data.speed_limit_kmh:.0f} km/h"
                    if data.is_opposing_or_unmapped:
                        limit_str = "Opposing/Unmapped"
                    print(f"[{elapsed:6.1f}s] Speed: {data.speed_kmh:5.1f} km/h | Limit: {limit_str:18s} | Gas: {data.user_throttle:.2f} | Brake: {data.user_brake:.2f}", end="\r")

                # Sleep to maintain 10 Hz (100 ms)
                loop_duration = time.monotonic() - loop_start
                sleep_time = 0.100 - loop_duration
                if sleep_time > 0:
                    time.sleep(sleep_time)

        except KeyboardInterrupt:
            print("\n[INFO] Logging session terminated by user (Ctrl+C).")
        finally:
            reader.close()
            print(f"[COMPLETED] Log saved to {output_csv} ({frame_idx} samples captured).")


if __name__ == "__main__":
    dur = float(sys.argv[1]) if len(sys.argv) > 1 else None
    run_logger(duration_sec=dur)
