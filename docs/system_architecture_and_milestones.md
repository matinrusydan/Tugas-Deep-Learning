# Arsitektur Sistem ADAS Simulator-in-the-Loop (ETS2 + GTSRB)
## Peran: Senior Developer & Control Systems Engineer
**Tanggal:** 24 Oktober 2026  
**Status Dokumen:** Desain Arsitektur & Perencanaan Milestone M1–M5

---

## 1. Arsitektur Sistem Modular

Sistem dirancang sebagai aplikasi eksternal (*simulator-in-the-loop*) yang beroperasi berdampingan dengan proses Euro Truck Simulator 2 (`eurotrucks2.exe`) tanpa memodifikasi kode biner game (bukan mod `.scs`).

```mermaid
flowchart TD
    subgraph ETS2_Environment["Euro Truck Simulator 2 (Game Engine)"]
        GameEngine["ETS2 Graphics & Physics Engine"]
        SCS_SDK["SCS Telemetry C++ SDK (.dll)"]
        VJoyVirtual["DirectInput / XInput Virtual Gamepad"]
    end

    subgraph Perception_Pipeline["Pipeline Persepsi (Real-Time Vision)"]
        ScreenCap["screen_capture.py<br/>(D3DShot / MSS / WinRT)"]
        ROI["ROI Cropper<br/>(Upper-Right Windshield)"]
        Detector["sign_detector.py<br/>(Lightweight YOLO / Shape-Color)"]
        Classifier["sign_classifier.py<br/>(ResNet18 ONNX Runtime FP16)"]
        TempScale["Temperature Scaling Calibrator<br/>(Softmax / T)"]
    end

    subgraph State_and_Control["Manajemen Status & Kontrol Longitudinal"]
        StateManager["state_manager.py<br/>(Temporal Debouncing Window k)"]
        ActiveTarget["Active Target Speed Tracker<br/>(v_target)"]
        PIDController["controller.py<br/>(Longitudinal PID Controller)"]
        Actuator["actuator.py<br/>(vgamepad / Virtual X360)"]
    end

    subgraph Telemetry_and_Safety["Telemetri, Keamanan & Monitoring"]
        ShMem["Windows Shared Memory<br/>(Local\\SCSTelemetry)"]
        TelemReader["telemetry_reader.py<br/>(Truck Speed & Nav Limit @ 10-60 Hz)"]
        SafetyMonitor["Safety & Kill-Switch Monitor<br/>(Manual Brake Override / Hotkey F10)"]
        HUD["overlay.py<br/>(Real-Time Transparent HUD)"]
        CSVLogger["logger.py<br/>(10 Hz CSV Evaluation Log)"]
    end

    %% Data Flow Connections
    GameEngine -->|Screen Render 1080p 60FPS| ScreenCap
    ScreenCap --> ROI
    ROI --> Detector
    Detector -->|Cropped Sign 64x64| Classifier
    Classifier --> TempScale
    TempScale -->|Class ID + Calibrated Conf| StateManager

    StateManager -->|Confirmed Speed Limit| ActiveTarget
    ActiveTarget -->|v_target| PIDController

    GameEngine -->|SDK Channel Callbacks| SCS_SDK
    SCS_SDK -->|truck.speed & navigation.speed.limit| ShMem
    ShMem --> TelemReader
    TelemReader -->|v_actual (m/s -> km/h)| PIDController
    TelemReader -->|Game State & Status| SafetyMonitor

    SafetyMonitor -->|Disengage Signal| PIDController
    SafetyMonitor -->|Disengage Signal| Actuator

    PIDController -->|Control Effort u(t)| Actuator
    Actuator -->|Virtual Gas / Brake Axes| VJoyVirtual
    VJoyVirtual -->|Controls Truck| GameEngine

    ActiveTarget --> HUD
    TelemReader --> HUD
    PIDController --> CSVLogger
    TelemReader --> CSVLogger
```

---

## 2. Rincian Modul Repositori (`src/`)

| Nama Modul | Tanggung Jawab Utama | Antarmuka Masukan (Input) | Antarmuka Keluaran (Output) |
| :--- | :--- | :--- | :--- |
| **`telemetry_reader`** | Membaca shared memory `Local\SCSTelemetry` secara thread-safe dan memverifikasi game aktif | Blok memori Windows 32 KB | `TelemetryData` (`speed_kmh`, `speed_limit_kmh`, `sdk_active`, versi game) |
| **`screen_capture`** | Menangkap frame grafis game dengan target latensi rendah | Buffer frame DirectX/Desktop | Frame citra BGR (NumPy array) |
| **`sign_detector`** | Mempersempit area pencarian ke Region of Interest (kaca depan atas/kanan jalan) dan melokalisasi kotak rambu | Frame BGR ROI | Bounding box candidate `(x, y, w, h)` |
| **`sign_classifier`** | Inferensi transfer learning ResNet18 via ONNX Runtime FP16 + Temperature Scaling (Input $64 \times 64$) | Crop rambu $64 \times 64$ ternormalisasi | ID Kelas rambu (0..42) + Kepercayaan terkalibrasi ($P_{\text{conf}}$) |
| **`state_manager`** | Memvalidasi rambu dengan sliding window $k$ frame berturut-turut untuk meredam fluktuasi/false alarm | Aliran prediksi rambu per frame | Batas kecepatan target aktif ($v_{\text{target}}$) stabil |
| **`controller`** | Menghitung sinyal kontrol longitudinal gas/rem berdasarkan error kecepatan $e = v_{\text{target}} - v_{\text{actual}}$ | $v_{\text{target}}$, $v_{\text{actual}}$, $\Delta t$ | Sinyal kontrol $u(t) \in [-1.0, 1.0]$ |
| **`actuator`** | Menghantarkan sinyal gas ($u > 0$) dan rem ($u < 0$) ke simulator via driver gamepad virtual | Sinyal kontrol $u(t)$, Kill-switch flag | Axis virtual XInput/DirectInput |
| **`overlay`** | Menampilkan informasi HUD minimalis di atas layar game | Status ADAS, $v_{\text{target}}$, $v_{\text{actual}}$, $P_{\text{conf}}$ | Jendela transparan DirectX/Qt |
| **`logger`** | Mencatat seluruh variabel telemetri, persepsi, dan kontrol ke CSV pada frekuensi 10 Hz / 20 Hz | Seluruh snapshot frame data | Berkas log CSV di `outputs/` |
| **`evaluation`** | Menghitung metrik kuantitatif: error tracking, overshoot, settling time, latency budget breakdown | Berkas log CSV pengujian | Tabel ringkasan performa ADAS |

---

## 3. Spesifikasi Model ResNet18 & Pipeline Preprocessing (Tersinkronisasi dengan Notebook)

Sesuai dengan model baseline pada `notebooks/gtsrb_classification.ipynb` dan `src/gtsrb_dataset.py`:
* **Arsitektur:** ResNet18 (11.17M parameter, 43 kelas keluaran).
* **Ukuran Bobot Model:**
  * Format FP32 (PyTorch `.pth` / ONNX standard): **$\approx 45\text{ MB}$**
  * Format FP16 (ONNX Runtime kuantisasi/half-precision): **$\approx 22\text{ MB}$**
* **Dimensi Input:** **$64 \times 64$ piksel** (3 kanal RGB), bukan $32 \times 32$.
* **Pipeline Preprocessing Evaluasi:**
  1. Crop bounding box rambu dari Region of Interest (ROI).
  2. Resize citra ke ukuran seragam $(64, 64)$.
  3. Konversi format ke Tensor $[0.0, 1.0]$.
  4. Normalisasi standar ImageNet:  
     $$\mu = [0.485, 0.456, 0.406], \quad \sigma = [0.229, 0.224, 0.225]$$
* **Kalibrasi Pasca-Latih:** Temperature Scaling:  
  $$P_{\text{calibrated}} = \operatorname{softmax}\left(\frac{\mathbf{z}}{T}\right)$$  
  dengan parameter suhu $T$ optimal yang telah di-fit pada validation set notebook.

---

## 4. Rencana Milestone Bertahap (M1 — M5)

```mermaid
flowchart LR
    M1["M1: Telemetry & Kontrol Dasar<br/>(Baca speed, kirim gas/rem)"] --> M2["M2: Capture & Deteksi ROI<br/>(Screen capture, lokalisasi)"]
    M2 --> M3["M3: Integrasi ResNet18 ONNX<br/>(Klasifikasi GTSRB + Temp Scaling)"]
    M3 --> M4["M4: Closed-Loop Speed Adaptation<br/>(Debouncing k + PID + Safety)"]
    M4 --> M5["M5: Evaluasi & Benchmarking<br/>(Overshoot, Latensi, Domain Gap)"]
```

### Kriteria Selesai & Target Desain (Belum Diukur di Simulator):
1. **Milestone M1 (Telemetry & Basic Actuation):**
   * *Target Desain (Belum Diukur):* Modul `telemetry_reader` mampu memverifikasi `sdkActive == True` dan game berjalan; membaca `truck.speed` dan `navigation.speed.limit` pada 10 Hz tanpa memory leak; modul `actuator` mampu menggerakkan pedal gas dan rem virtual controller; kill-switch global memutus kontrol seketika; deteksi override fisik membedakan rem manusia dari rem ADAS.
2. **Milestone M2 (Screen Capture & ROI Detection):**
   * *Target Desain (Belum Diukur):* Screen capture ditargetkan berjalan $\ge 30\text{ FPS}$ dengan target latensi capture $\le 15\text{ ms}$; detektor ROI memangkas area rambu secara konsisten.
3. **Milestone M3 (ResNet18 ONNX Integration & Calibration):**
   * *Target Desain (Belum Diukur):* Model ResNet18 diekspor ke ONNX FP16 ($\approx 22\text{ MB}$); target latensi inferensi batch-1 $\le 5\text{ ms}$ pada laptop GPU RTX 3050; Temperature Scaling mengkalibrasi confidence score.
4. **Milestone M4 (Closed-Loop Speed Adaptation):**
   * *Target Desain (Belum Diukur):* Loop tertutup penuh: rambu terdeteksi $\to$ debouncing window $k$ frame $\to$ update $v_{\text{target}} \to$ PID longitudinal menyesuaikan kecepatan truk ke batas baru secara halus tanpa pengereman liar.
5. **Milestone M5 (Evaluasi Komprehensif & Benchmarking):**
   * *Target Desain (Belum Diukur):* Profiling latensi end-to-end terukur (median dan p95), evaluasi overshoot kecepatan, respon transisi, dan perbandingan variasi window $k = 1, 3, 5, 7$ pada rute uji konsisten ETS2.

---

## 5. Pertimbangan Teknis Khusus Hardware Laptop RTX 3050

1. **Alokasi VRAM (Target Desain):**
   * ETS2 1080p High: $\approx 2.2 - 2.8\text{ GB}$ VRAM.
   * ADAS vision pipeline dibatasi $\le 500\text{ MB}$ VRAM (ResNet18 FP16 model hanya $\approx 22\text{ MB}$).
2. **Pemisahan Threading:**
   * **Thread 1 (Perception Loop - Target 20–30 Hz):** Capture $\to$ Crop ROI $\to$ ONNX Inference.
   * **Thread 2 (Control Loop - Target 50–100 Hz):** Telemetry read $\to$ PID $\to$ Actuator dispatch.
3. **Protokol Keselamatan Simulasi:**
   * **Kill-Switch Global:** Tombol fisik yang TIDAK terikat dengan fungsi mengemudi bawaan di ETS2 (misal: tombol `F10`; hindari Spasi karena Spasi = handbrake di ETS2).
   * **Manual Brake Override:** Pemantauan langsung pada input fisik pemain (keyboard hook / polling XInput joystick fisik), terisolasi dari output vgamepad ADAS.
   * **Mode Single-Player:** Sistem hanya dirancang untuk simulasi pemain tunggal di ETS2, dilarang keras di multiplayer seperti TruckersMP.
