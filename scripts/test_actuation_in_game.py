# -*- coding: utf-8 -*-
"""
Script: test_actuation_in_game.py
Description: In-Game Actuation Verification Script for Euro Truck Simulator 2 (Milestone M1).
             Tests:
             (a) Ramp throttle 0% -> 20% over 3 seconds, then return to neutral (20 Hz log).
             (b) ADAS brake 30% for 2 seconds, logging whether truck_f.userBrake rises in telemetry.
"""

import os
import sys
import time
import csv
import argparse
from datetime import datetime

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.telemetry_reader import SCSTelemetryReader
from src.actuator import ETS2Actuator, ManualOverrideDetector


def wait_for_active_driving(reader: SCSTelemetryReader, timeout_sec: float = 60.0) -> bool:
    """Waits until ETS2 is running, truck is in driving mode, and SDK is active."""
    print("Mengecek status game ETS2 dan saluran telemetri...")
    start_wait = time.monotonic()
    last_print = 0

    while (time.monotonic() - start_wait) < timeout_sec:
        data = reader.read()
        if data.connected and data.game_running and data.sdk_active:
            print(f"\n[TERHUBUNG] ETS2 Aktif (v{data.version_major}.{data.version_minor}, Plugin rev {data.plugin_revision}).")
            print(f"Kecepatan truk saat ini: {data.speed_kmh:.1f} km/h")
            return True
        
        now = time.monotonic()
        if now - last_print > 1.0:
            status = data.status_message if data.connected else "game tidak berjalan"
            print(f"  [Menunggu Sesi Menyetir] Status: {status}...", end="\r")
            last_print = now
        time.sleep(0.5)

    print(f"\n[TIMEOUT] Game ETS2 tidak terdeteksi dalam {timeout_sec:.0f} detik.")
    return False


def run_test_a_ramp_throttle(reader: SCSTelemetryReader, actuator: ETS2Actuator):
    """
    Test (a): Ramp throttle 0% -> 20% over 3.0s, then neutral.
    Logs speed, userThrottle, userBrake at 20 Hz (50 ms interval).
    """
    os.makedirs("outputs/actuation_tests", exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_csv = f"outputs/actuation_tests/test_a_ramp_throttle_{ts}.csv"

    print("\n" + "=" * 75)
    print("   UJI (a): RAMP GAS 0% -> 20% SELAMA 3 DETIK LALU NETRAL (20 Hz)")
    print("=" * 75)
    print(f"Berkas Log CSV : {log_csv}")
    print("Bersiap dalam 3 detik... Pastikan truk berada di jalur aman/lurus!")
    for i in range(3, 0, -1):
        print(f"  Mulai dalam {i}...", end="\r")
        time.sleep(1.0)
    print("\n[MULAI] Melakukan ramp throttle 0% -> 20%...")

    actuator.engage()

    fieldnames = [
        "timestamp_iso",
        "elapsed_sec",
        "commanded_throttle",
        "commanded_brake",
        "speed_kmh",
        "speed_ms",
        "user_throttle",
        "user_brake",
        "is_engaged"
    ]

    duration = 3.0
    freq_hz = 20.0
    period_sec = 1.0 / freq_hz
    total_steps = int(duration * freq_hz)

    samples = []
    start_time = time.monotonic()

    with open(log_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for step in range(total_steps + 1):
            loop_start = time.monotonic()
            elapsed = loop_start - start_time
            t_ratio = min(1.0, elapsed / duration)
            cmd_throttle = t_ratio * 0.20  # Ramp 0.0 -> 0.20

            # Read current telemetry for watchdog and logging
            data = reader.read()

            # Apply actuation
            applied = actuator.apply(
                throttle=cmd_throttle,
                brake=0.0,
                telemetry_time=data.time_timestamp,
                sdk_active=data.sdk_active,
                paused=data.paused
            )

            # Re-read telemetry to record response
            telem_resp = reader.read()

            row = {
                "timestamp_iso": datetime.now().isoformat(),
                "elapsed_sec": f"{elapsed:.3f}",
                "commanded_throttle": f"{cmd_throttle:.3f}",
                "commanded_brake": "0.000",
                "speed_kmh": f"{telem_resp.speed_kmh:.2f}",
                "speed_ms": f"{telem_resp.speed_ms:.4f}",
                "user_throttle": f"{telem_resp.user_throttle:.3f}",
                "user_brake": f"{telem_resp.user_brake:.3f}",
                "is_engaged": actuator.is_engaged
            }
            writer.writerow(row)
            samples.append(row)

            print(
                f"[{elapsed:4.2f}s] Cmd Gas: {cmd_throttle*100:4.1f}% | "
                f"Telem Gas: {telem_resp.user_throttle:.3f} | "
                f"Speed: {telem_resp.speed_kmh:5.1f} km/h | "
                f"Brake: {telem_resp.user_brake:.3f}",
                end="\r"
            )

            sleep_time = period_sec - (time.monotonic() - loop_start)
            if sleep_time > 0:
                time.sleep(sleep_time)

    # Reset to neutral
    print("\n[SELESAI RAMP] Me-reset kontrol ke netral...")
    actuator.reset()
    actuator.disengage("Uji (a) Ramp Selesai")
    time.sleep(1.0)

    # Summary
    init_spd = float(samples[0]["speed_kmh"])
    final_spd = float(samples[-1]["speed_kmh"])
    max_telem_gas = max(float(s["user_throttle"]) for s in samples)

    print("\n" + "-" * 75)
    print("   RINGKASAN HASIL UJI (a)")
    print("-" * 75)
    print(f"Kecepatan Awal Truk   : {init_spd:.2f} km/h")
    print(f"Kecepatan Akhir Truk  : {final_spd:.2f} km/h (Delta: {final_spd - init_spd:+.2f} km/h)")
    print(f"Maksimum Telemetri Gas: {max_telem_gas:.3f} (Perintah: 0.200)")
    print(f"Log tersimpan di      : {log_csv}")
    print("-" * 75)


def run_test_b_adas_brake(reader: SCSTelemetryReader, actuator: ETS2Actuator):
    """
    Test (b): Apply ADAS brake 30% for 2.0s.
    Logs and records whether truck_f.userBrake rises in telemetry.
    """
    os.makedirs("outputs/actuation_tests", exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_csv = f"outputs/actuation_tests/test_b_adas_brake_{ts}.csv"

    print("\n" + "=" * 75)
    print("   UJI (b): REM ADAS 30% SELAMA 2 DETIK (CEK KANAL userBrake)")
    print("=" * 75)
    print(f"Berkas Log CSV : {log_csv}")
    print("Bersiap dalam 3 detik...")
    for i in range(3, 0, -1):
        print(f"  Mulai dalam {i}...", end="\r")
        time.sleep(1.0)

    # Read baseline user_brake before applying ADAS brake
    baseline_data = reader.read()
    baseline_brake = baseline_data.user_brake
    print(f"\n[BASELINE] Nilai userBrake awal sebelum rem ADAS: {baseline_brake:.4f}")

    actuator.engage()

    fieldnames = [
        "timestamp_iso",
        "elapsed_sec",
        "commanded_throttle",
        "commanded_brake",
        "speed_kmh",
        "speed_ms",
        "user_throttle",
        "user_brake",
        "is_engaged"
    ]

    duration = 2.0
    freq_hz = 20.0
    period_sec = 1.0 / freq_hz
    total_steps = int(duration * freq_hz)

    samples = []
    start_time = time.monotonic()
    max_telem_brake = 0.0

    with open(log_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for step in range(total_steps + 1):
            loop_start = time.monotonic()
            elapsed = loop_start - start_time

            data = reader.read()

            # Apply 30% brake
            cmd_brake = 0.30
            applied = actuator.apply(
                throttle=0.0,
                brake=cmd_brake,
                telemetry_time=data.time_timestamp,
                sdk_active=data.sdk_active,
                paused=data.paused
            )

            telem_resp = reader.read()
            curr_telem_brake = telem_resp.user_brake
            if curr_telem_brake > max_telem_brake:
                max_telem_brake = curr_telem_brake

            row = {
                "timestamp_iso": datetime.now().isoformat(),
                "elapsed_sec": f"{elapsed:.3f}",
                "commanded_throttle": "0.000",
                "commanded_brake": f"{cmd_brake:.3f}",
                "speed_kmh": f"{telem_resp.speed_kmh:.2f}",
                "speed_ms": f"{telem_resp.speed_ms:.4f}",
                "user_throttle": f"{telem_resp.user_throttle:.3f}",
                "user_brake": f"{curr_telem_brake:.3f}",
                "is_engaged": actuator.is_engaged
            }
            writer.writerow(row)
            samples.append(row)

            print(
                f"[{elapsed:4.2f}s] Cmd Rem: {cmd_brake*100:4.1f}% | "
                f"Telem Rem: {curr_telem_brake:.3f} | "
                f"Speed: {telem_resp.speed_kmh:5.1f} km/h | "
                f"Gas: {telem_resp.user_throttle:.3f}",
                end="\r"
            )

            sleep_time = period_sec - (time.monotonic() - loop_start)
            if sleep_time > 0:
                time.sleep(sleep_time)

    # Reset to neutral
    print("\n[SELESAI REM] Me-reset kontrol ke netral...")
    actuator.reset()
    actuator.disengage("Uji (b) Rem Selesai")
    time.sleep(1.0)

    # Forensic Analysis of userBrake behavior
    delta_brake = max_telem_brake - baseline_brake
    brake_did_rise = delta_brake > 0.05

    print("\n" + "=" * 75)
    print("   HASIL UJI B: EVALUASI KANAL TELEMETRI userBrake TERHADAP REM ADAS")
    print("=" * 75)
    print(f"Nilai userBrake Baseline : {baseline_brake:.4f}")
    print(f"Nilai userBrake Maksimum : {max_telem_brake:.4f}")
    print(f"Kenaikan Nilai userBrake : {delta_brake:+.4f}")
    print(f"Status Kenaikan userBrake: {'YA (NAIK SIGNIFIKAN)' if brake_did_rise else 'TIDAK (TIDAK BERUBAH)'}")
    print("-" * 75)
    if brake_did_rise:
        print("[TEMUAN EMPIRIS PENTING]:")
        print("Game engine ETS2 MEMASUKKAN input rem virtual controller ke kanal SDK 'truck_f.userBrake'.")
        print("Hal ini MEMBUKTIKAN secara empiris bahwa:")
        print("  1. Deteksi override disengage ADAS TIDAK BOLEH memantau 'truck_f.userBrake'.")
        print("  2. Deteksi override HARUS terisolasi pada input fisik pengemudi (keyboard fisik/XInput fisik).")
    else:
        print("[TEMUAN EMPIRIS]:")
        print("Kanal 'truck_f.userBrake' tidak mencerminkan injeksi rem virtual controller.")
    print(f"Log tersimpan di: {log_csv}")
    print("=" * 75)


def main():
    parser = argparse.ArgumentParser(description="ETS2 In-Game Actuation Test Harness")
    parser.add_argument("--test", choices=["a", "b", "all"], default="all", help="Test to run: a, b, or all")
    parser.add_argument("--wait-timeout", type=float, default=60.0, help="Wait timeout for ETS2 in seconds")
    args = parser.parse_args()

    print("=" * 75)
    print("   ETS2 IN-GAME ACTUATION TEST HARNESS (Milestone M1)")
    print("=" * 75)

    reader = SCSTelemetryReader()
    if not wait_for_active_driving(reader, timeout_sec=args.wait_timeout):
        print("\n[GAGAL] Simulator ETS2 belum siap. Pastikan game aktif di kabin mengemudi.")
        sys.exit(1)

    actuator = ETS2Actuator(auto_enable=False)

    try:
        if args.test in ("a", "all"):
            run_test_a_ramp_throttle(reader, actuator)
            if args.test == "all":
                print("\nJeda 3 detik sebelum melanjutkan ke Uji (b)...")
                time.sleep(3.0)

        if args.test in ("b", "all"):
            run_test_b_adas_brake(reader, actuator)

    except KeyboardInterrupt:
        print("\n[INTERUPSI] Uji dihentikan oleh pengguna (Ctrl+C).")
    finally:
        actuator.reset()
        actuator.close()
        reader.close()
        print("\n[SELESAI] Seluruh aktuator telah dinetralkan dan ditutup.")


if __name__ == "__main__":
    main()
