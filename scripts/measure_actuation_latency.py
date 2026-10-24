# -*- coding: utf-8 -*-
"""
Script: measure_actuation_latency.py
Description: Measures end-to-end latency from ADAS input command to detected
             vehicle dynamic response over 30 experimental trials.
             Computes median and 95th percentile (p95) latency.
"""

import os
import sys
import time
import math
import statistics
from typing import List, Tuple

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.telemetry_reader import SCSTelemetryReader
from src.actuator import ETS2Actuator, ManualOverrideDetector


def calculate_percentile(data: List[float], percentile: float) -> float:
    """Calculate the p-th percentile of a sorted list of numbers."""
    if not data:
        return 0.0
    sorted_data = sorted(data)
    k = (len(sorted_data) - 1) * (percentile / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_data[int(k)]
    d0 = sorted_data[int(f)] * (c - k)
    d1 = sorted_data[int(c)] * (k - f)
    return d0 + d1


def measure_driver_ipc_latency(trials: int = 30) -> List[float]:
    """
    Measures the baseline driver IPC dispatch latency of vgamepad (ViGEmBus).
    Records time for trigger float conversion and USB report dispatch.
    """
    actuator = ETS2Actuator(auto_enable=True)
    latencies_ms = []

    try:
        for i in range(trials):
            # Alternating trigger inputs
            val = 0.5 if (i % 2 == 0) else 1.0
            t_start = time.perf_counter()
            actuator.apply(throttle=val, brake=0.0)
            t_end = time.perf_counter()
            
            elapsed_ms = (t_end - t_start) * 1000.0
            latencies_ms.append(elapsed_ms)
            time.sleep(0.01)  # 10 ms spacing
    finally:
        actuator.close()

    return latencies_ms


def measure_simulator_step_latency(
    reader: SCSTelemetryReader,
    actuator: ETS2Actuator,
    trials: int = 30,
    speed_delta_threshold_ms: float = 0.05,
    timeout_sec: float = 3.0
) -> List[float]:
    """
    Measures physical response latency in ETS2 simulator:
    From actuator command issue to first detected speed delta in shared memory.
    """
    latencies_ms = []

    print(f"\n[LIVE MEASUREMENT] Running {trials} step latency trials in simulator...")
    for trial_idx in range(1, trials + 1):
        # 1. Ensure truck is in a steady state
        actuator.apply(throttle=0.0, brake=0.0)
        time.sleep(1.0)
        
        baseline_frame = reader.read()
        if not baseline_frame.connected or not baseline_frame.sdk_active:
            print(f"[ABORT] Trial {trial_idx}: Telemetry connection lost or SDK not active.")
            break

        baseline_speed = baseline_frame.speed_ms
        
        # 2. Issue step command (Throttle Step: 0.0 -> 1.0)
        t_cmd = time.perf_counter()
        actuator.apply(throttle=1.0, brake=0.0)

        # 3. High-frequency polling for telemetry speed response
        detected = False
        t_resp = t_cmd
        while (time.perf_counter() - t_cmd) < timeout_sec:
            frame = reader.read()
            if abs(frame.speed_ms - baseline_speed) >= speed_delta_threshold_ms:
                t_resp = time.perf_counter()
                detected = True
                break
            time.sleep(0.001)  # 1 ms polling

        # 4. Reset throttle
        actuator.apply(throttle=0.0, brake=0.0)

        if detected:
            latency_ms = (t_resp - t_cmd) * 1000.0
            latencies_ms.append(latency_ms)
            print(f"  Trial {trial_idx:2d}/{trials}: {latency_ms:6.2f} ms (Delta Speed: {abs(frame.speed_ms - baseline_speed)*3.6:.2f} km/h)")
        else:
            print(f"  Trial {trial_idx:2d}/{trials}: TIMEOUT (No dynamic speed change detected within {timeout_sec}s)")

        # Cooldown between trials
        time.sleep(1.5)

    return latencies_ms


def main():
    trials = 30
    print("=" * 70)
    print(f"   ETS2 ADAS Actuation Latency Benchmark ({trials} Trials)")
    print("=" * 70)

    reader = SCSTelemetryReader()
    telemetry = reader.read()

    if telemetry.connected and telemetry.game_running and telemetry.sdk_active:
        print("[ENVIRONMENT] Active ETS2 simulation session detected!")
        actuator = ETS2Actuator(auto_enable=True)
        try:
            results = measure_simulator_step_latency(reader, actuator, trials=trials)
            data_label = "Simulator End-to-End Latency (Actuator -> Physics Speed Delta)"
        finally:
            actuator.close()
            reader.close()
    else:
        print("[ENVIRONMENT] Simulator not actively driving (game not running or in menu).")
        print("M1 Status: Mengukur software driver dispatch latency baseline (ViGEmBus IPC).")
        results = measure_driver_ipc_latency(trials=trials)
        data_label = "Actuator Driver IPC Dispatch Latency (ViGEmBus USB report)"

    if not results:
        print("[ERROR] No valid latency measurements obtained.")
        return

    # Statistical computation
    median_val = statistics.median(results)
    p95_val = calculate_percentile(results, 95.0)
    mean_val = statistics.mean(results)
    min_val = min(results)
    max_val = max(results)

    print("\n" + "=" * 70)
    print(f"   LATENCY BENCHMARK RESULTS ({data_label})")
    print("=" * 70)
    print(f"Jumlah Percobaan  : {len(results)} trials")
    print(f"Minimum           : {min_val:6.2f} ms")
    print(f"Rata-rata (Mean)  : {mean_val:6.2f} ms")
    print(f"Median (p50)      : {median_val:6.2f} ms")
    print(f"Persentil 95 (p95): {p95_val:6.2f} ms")
    print(f"Maksimum          : {max_val:6.2f} ms")
    print("=" * 70)
    
    if "Driver IPC" in data_label:
        print("\n[CATATAN INTEGRITAS M1]:")
        print("- Latensi driver IPC di atas mengukur overhead software virtual controller.")
        print("- Latensi dinamika fisik truk (dari throttle/rem hingga speed berubah di simulator)")
        print("  BELUM DAPAT DIUKUR karena sesi game ETS2 belum dijalankan secara aktif.")
        print("  Harness ini siap dijalankan secara otomatis saat pengguna mengemudikan truk di game.")


if __name__ == "__main__":
    main()
