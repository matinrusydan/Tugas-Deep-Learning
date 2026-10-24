# -*- coding: utf-8 -*-
"""
Script: log_telemetry_10hz.py
Description: High-frequency (10 Hz / configurable) telemetry logging script for
             Euro Truck Simulator 2 with Hotkey Marker (F9) support and Session Labeling.
             Captures actual truck speed, navigation speed limits, plugin revision,
             game version, and annotated events for M5 ground-truth evaluation.
"""

import os
import sys
import time
import csv
import ctypes
import argparse
from datetime import datetime

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.telemetry_reader import SCSTelemetryReader

# Win32 Virtual Key Code for F9
VK_F9 = 0x78


def is_f9_pressed() -> bool:
    """Check if physical F9 key is pressed using Win32 GetAsyncKeyState."""
    if sys.platform != "win32":
        return False
    return bool(ctypes.windll.user32.GetAsyncKeyState(VK_F9) & 0x8000)


def run_logger(
    output_csv: str = None,
    duration_sec: float = None,
    session_label: str = "default_session",
    target_freq_hz: float = 10.0
):
    os.makedirs("outputs/telemetry_logs", exist_ok=True)
    if output_csv is None:
        ts_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_label = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in session_label)
        output_csv = f"outputs/telemetry_logs/telemetry_log_{safe_label}_{ts_str}.csv"

    reader = SCSTelemetryReader()
    print("=" * 75)
    print("   ETS2 Telemetry Logger with F9 Marker Support (SCS SDK / Shared Memory)")
    print("=" * 75)
    print(f"Session Label : {session_label}")
    print(f"Output CSV    : {output_csv}")
    print(f"Target Freq   : {target_freq_hz:.1f} Hz (Period: {1.0/target_freq_hz*1000:.0f} ms)")
    print("Hotkey Marker : Tekan [F9] kapan saja untuk menandai kejadian rambu (MARK)")
    print("Waiting for game telemetry and active driving session...")

    # Wait for active connection and driving session
    last_print = 0
    while True:
        data = reader.read()
        if data.connected and data.game_running and data.sdk_active:
            print(f"\n[CONNECTED] Game running (ETS2 v{data.version_major}.{data.version_minor}, Plugin rev {data.plugin_revision}).")
            print("SDK is active. Starting logging session. Press Ctrl+C to stop.")
            break
        
        now = time.monotonic()
        if now - last_print > 1.0:
            status = data.status_message if data.connected else "game tidak berjalan"
            print(f"  [Waiting] Status: {status}...", end="\r")
            last_print = now
        time.sleep(0.5)

    fieldnames = [
        "event_type",               # "DATA" or "MARK"
        "session_label",            # Name of the experimental session
        "timestamp_wallclock_ms",   # Unix epoch milliseconds (time.time() * 1000)
        "timestamp_iso",            # ISO 8601 string
        "elapsed_sec",              # Seconds from start of logging session
        "marker_note",              # Annotation text for MARK events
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

    period_sec = 1.0 / target_freq_hz
    prev_f9 = False
    mark_counter = 0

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

                wallclock_ms = int(time.time() * 1000)
                iso_str = datetime.now().isoformat()

                # Check F9 rising edge for event marker
                curr_f9 = is_f9_pressed()
                if curr_f9 and not prev_f9:
                    mark_counter += 1
                    marker_note = f"MARK_{mark_counter}_F9_HOTKEY"
                    mark_row = {
                        "event_type": "MARK",
                        "session_label": session_label,
                        "timestamp_wallclock_ms": wallclock_ms,
                        "timestamp_iso": iso_str,
                        "elapsed_sec": f"{elapsed:.3f}",
                        "marker_note": marker_note,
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
                    writer.writerow(mark_row)
                    f.flush()
                    print(f"\n>>> [MARK #{mark_counter}] Hotkey F9 pressed at t={elapsed:6.2f}s | Speed={data.speed_kmh:5.1f} km/h | Limit={data.speed_limit_kmh:5.1f} km/h (Wallclock: {wallclock_ms} ms)")

                prev_f9 = curr_f9

                # Regular DATA row
                row = {
                    "event_type": "DATA",
                    "session_label": session_label,
                    "timestamp_wallclock_ms": wallclock_ms,
                    "timestamp_iso": iso_str,
                    "elapsed_sec": f"{elapsed:.3f}",
                    "marker_note": "",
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

                # Live status display every 10 frames (~1 sec at 10 Hz)
                if frame_idx % int(target_freq_hz) == 0:
                    f.flush()
                    limit_str = "No Limit" if data.is_unrestricted_autobahn else f"{data.speed_limit_kmh:.0f} km/h"
                    if data.is_opposing_or_unmapped:
                        limit_str = "Opposing/Unmapped"
                    print(f"[{elapsed:6.1f}s] Speed: {data.speed_kmh:5.1f} km/h | Limit: {limit_str:18s} | Gas: {data.user_throttle:.2f} | Brake: {data.user_brake:.2f} | Marks: {mark_counter}", end="\r")

                # Sleep to maintain requested frequency
                loop_duration = time.monotonic() - loop_start
                sleep_time = period_sec - loop_duration
                if sleep_time > 0:
                    time.sleep(sleep_time)

        except KeyboardInterrupt:
            print("\n[INFO] Logging session terminated by user (Ctrl+C).")
        finally:
            reader.close()
            print(f"[COMPLETED] Log saved to {output_csv} ({frame_idx} data frames, {mark_counter} markers captured).")


def parse_arguments():
    parser = argparse.ArgumentParser(description="ETS2 Telemetry Logger with F9 Marker Support")
    parser.add_argument("--label", type=str, default="driving_session", help="Session label / name")
    parser.add_argument("--duration", type=float, default=None, help="Target recording duration in seconds")
    parser.add_argument("--output", type=str, default=None, help="Custom output CSV file path")
    parser.add_argument("--freq", type=float, default=10.0, help="Logging frequency in Hz (default: 10.0)")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_arguments()
    run_logger(
        output_csv=args.output,
        duration_sec=args.duration,
        session_label=args.label,
        target_freq_hz=args.freq
    )
