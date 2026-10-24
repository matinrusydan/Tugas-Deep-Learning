# Dokumentasi Telemetri SCS SDK & Plugin Wrapper ETS2

Direktori ini memuat spesifikasi teknis dan berkas resmi untuk integrasi antarmuka telemetri simulator Euro Truck Simulator 2 (ETS2).

---

## 1. Berkas Header Telemetry SDK (Salinan Pihak Ketiga)

* **Nama Berkas:** `scssdk_telemetry_truck_common_channels.h`
* **Lokasi di Repo:** `telemetry/include/scssdk_telemetry_truck_common_channels.h`
* **Sumber Berkas:** Berasal dari **salinan repositori pihak ketiga** (`dmariaa/ets2-data-capture`), **BUKAN mirror resmi langsung dari SCS Software**.  
  URL: `https://raw.githubusercontent.com/dmariaa/ets2-data-capture/main/scs_sdk_1_12/include/common/scssdk_telemetry_truck_common_channels.h`  
  *(Mencerminkan header SCS SDK versi 1.12 untuk Euro Truck Simulator 2 dan American Truck Simulator)*.

### Saluran Kecepatan & Batas Kecepatan (Dikutip Persis dari Komentar Header):
```c
/**
 * @brief Speedometer speed in meters per second.
 *
 * Uses negative value to represent reverse movement.
 *
 * Type: float
 */
#define SCS_TELEMETRY_TRUCK_CHANNEL_speed                       "truck.speed"

/**
 * @brief The value of truck's navigation speed limit (in m/s).
 *
 * This is the value used by the advisor and respects the
 * current state of the "Route Advisor speed limit" option.
 *
 * Type: float
 */
#define SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit      "truck.navigation.speed.limit"
```

| Nama Makro SDK | String Channel | Tipe Data | Satuan Fisik Asli | Semantik Nilai Khusus (Berdasarkan Teks Header) |
| :--- | :--- | :---: | :---: | :--- |
| `SCS_TELEMETRY_TRUCK_CHANNEL_speed` | `"truck.speed"` | `float` | **meter per detik (m/s)** | Bernilai negatif saat bergerak mundur (*reverse movement*). |
| `SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit` | `"truck.navigation.speed.limit"` | `float` | **meter per detik (m/s)** | Menghormati pengaturan game *"Route Advisor speed limit"*. *(Catatan: Nilai 0.0 dan nilai negatif tidak didefinisikan dalam komentar header SDK resmi; perilaku sebenarnya perlu diukur langsung di simulator)*. |

---

## 2. Nilai yang Diharapkan (Belum Diukur di Simulator)

Berdasarkan konversi satuan metrik standar ($v_{\text{km/h}} = v_{\text{m/s}} \times 3.6$):
* Batas 50 km/jam $\to$ diestimasi bernilai $50 / 3.6 \approx 13.8889\text{ m/s}$ *(perlu diukur)*
* Batas 60 km/jam $\to$ diestimasi bernilai $60 / 3.6 \approx 16.6667\text{ m/s}$ *(perlu diukur)*
* Batas 70 km/jam $\to$ diestimasi bernilai $70 / 3.6 \approx 19.4444\text{ m/s}$ *(perlu diukur)*
* Batas 80 km/jam $\to$ diestimasi bernilai $80 / 3.6 \approx 22.2222\text{ m/s}$ *(perlu diukur)*
* Batas 100 km/jam $\to$ diestimasi bernilai $100 / 3.6 \approx 27.7778\text{ m/s}$ *(perlu diukur)*
* Batas 120 km/jam $\to$ diestimasi bernilai $120 / 3.6 \approx 33.3333\text{ m/s}$ *(perlu diukur)*
* Autobahn tanpa batas / segmen tanpa batas kecepatan $\to$ *(perlu diukur; semantik nilai seperti 0.0 atau representasi lain tidak terdokumentasi di header)*
* Kondisi nilai negatif $\to$ *(perlu diukur; header hanya menyatakan nilai negatif pada `truck.speed` untuk gerak mundur, tidak pada `truck.navigation.speed.limit`)*

---

## 3. Hipotesis Disparitas Telemetri vs Rambu Visual Layar (Untuk Diuji)

Berikut adalah 4 hipotesis teknis mengenai perbedaan informasi batas kecepatan telemetri navigasi GPS vs persepsi visual rambu di kaca kabin:

1. **Hipotesis Disparitas Spasial (Lookahead Horizon vs Instantaneous Trigger):**
   * *Hipotesis:* Telemetri navigasi GPS diperkirakan berganti seketika saat truk melewati node peta navigasi game, sedangkan rambu visual fisik di layar sudah terlihat oleh mata/kamera dari jarak 50–100 meter sebelumnya.
   * *Status:* Hipotesis untuk diuji melalui pencatatan log sinkron video dan telemetri.
2. **Hipotesis Disparitas Jalur Keluar (Off-Ramp / Conditional Signs):**
   * *Hipotesis:* Rambu visual batas 60 km/jam atau 40 km/jam di jalur keluar tol diperkirakan tidak langsung mengubah batas kecepatan telemetri truk selama rute GPS truk belum berbelok penuh ke dalam geometri jalan keluar.
   * *Status:* Hipotesis untuk diuji saat menyetir di persimpangan jalan keluar tol.
3. **Hipotesis Pengaruh Opsi Route Advisor (Batas Mobil vs Batas Truk):**
   * *Hipotesis:* Pengaturan opsi game *"Route Advisor speed limit"* (apakah diatur ke Mobil atau Truk) mempengaruhi nilai numerik yang dilaporkan oleh saluran `truck.navigation.speed.limit`.
   * *Status:* Hipotesis untuk diuji dengan membandingkan nilai telemetri pada kedua setelan opsi game.
4. **Hipotesis Zona Bebas Batas Autobahn:**
   * *Hipotesis:* Representasi nilai telemetri navigation speed limit pada segmen Autobahn tanpa batas kecepatan (apakah bernilai 0.0, nilai maksimum, atau nilai default) perlu diobservasi secara langsung di simulator.
   * *Status:* Hipotesis untuk diuji saat melintasi ruas Autobahn Jerman.

---

## 4. Plugin Komunitas Shared Memory (`scs-telemetry.dll`)

* **Sumber Repositori:** `RenCloud/scs-sdk-plugin` (Tag Rilis Resmi: `V.1.12.1`)
* **URL Unduhan:** `https://github.com/RenCloud/scs-sdk-plugin/releases/download/V.1.12.1/release_v_1_12_1.zip`
* **Header Struct:** `telemetry/include/scs-telemetry-common.hpp` (URL: `https://raw.githubusercontent.com/RenCloud/scs-sdk-plugin/V.1.12.1/scs-telemetry/inc/scs-telemetry-common.hpp`)
* **Lokasi Berkas di Repo:** `telemetry/plugins/scs-telemetry.dll` (Win64 build, 42.496 bytes)
* **Lokasi Instalasi di Game ETS2:**  
  `D:\SteamLibrary\steamapps\common\Euro Truck Simulator 2\bin\win_x64\plugins\scs-telemetry.dll`
* **Mekanisme IPC:** Windows Memory-Mapped File (`Local\SCSTelemetry`) dengan ukuran blok memori 32 KB.

### Pemetaan Byte Offset Struct Shared Memory (`scsTelemetryMap_s`):
* `OFFSET_SDK_ACTIVE`: Offset 0 (`bool`, 1 byte)
* `OFFSET_PAUSED`: Offset 4 (`bool`, 1 byte)
* `OFFSET_TIME`: Offset 8 (`unsigned long long`, 8 bytes)
* `OFFSET_PLUGIN_REVISION`: Offset 40 (`unsigned int`, 4 bytes)
* `OFFSET_VERSION_MAJOR`: Offset 44 (`unsigned int`, 4 bytes)
* `OFFSET_VERSION_MINOR`: Offset 48 (`unsigned int`, 4 bytes)
* `OFFSET_GAME`: Offset 52 (`unsigned int`, 4 bytes: 1=ETS2, 2=ATS)
* `OFFSET_SPEED`: Offset 948 (`float`, 4 bytes, satuan $\text{m/s}$)
* `OFFSET_USER_THROTTLE`: Offset 960 (`float`, 4 bytes, rentang $0.0 - 1.0$)
* `OFFSET_USER_BRAKE`: Offset 964 (`float`, 4 bytes, rentang $0.0 - 1.0$)
* `OFFSET_SPEED_LIMIT`: Offset 1068 (`float`, 4 bytes, satuan $\text{m/s}$)
