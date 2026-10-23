# Dokumentasi Telemetri SCS SDK & Plugin Wrapper ETS2

Direktori ini memuat spesifikasi teknis dan berkas resmi untuk integrasi antarmuka telemetri simulator Euro Truck Simulator 2 (ETS2).

---

## 1. Berkas Header Resmi SCS Software Telemetry SDK

* **Nama Berkas:** `scssdk_telemetry_truck_common_channels.h`
* **Lokasi di Repo:** `telemetry/include/scssdk_telemetry_truck_common_channels.h`
* **URL Sumber Resmi / Mirror Repositori:**
  `https://raw.githubusercontent.com/dmariaa/ets2-data-capture/main/scs_sdk_1_12/include/common/scssdk_telemetry_truck_common_channels.h`  
  *(Berkas SDK versi 1.12 yang dirilis resmi oleh SCS Software untuk Euro Truck Simulator 2 dan American Truck Simulator)*.

### Saluran Kecepatan & Batas Kecepatan (Dikutip Persis dari Header):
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

| Nama Makro SDK | String Saluran (*Channel*) | Tipe Data | Satuan Fisik | Semantik Nilai Khusus |
| :--- | :--- | :---: | :---: | :--- |
| `SCS_TELEMETRY_TRUCK_CHANNEL_speed` | `"truck.speed"` | `float` | **meter per detik (m/s)** | Negatif jika bergerak mundur (*reverse movement*). |
| `SCS_TELEMETRY_TRUCK_CHANNEL_navigation_speed_limit` | `"truck.navigation.speed.limit"` | `float` | **meter per detik (m/s)** | **`0.0`** jika zona tanpa batas kecepatan (misal: Autobahn Jerman); bernilai **negatif** jika kendaraan melawan arah lajur atau berada pada segmen jalan tanpa data batas peta. Menghormati pengaturan game *"Route Advisor speed limit"*. |

---

## 2. Plugin Komunitas Shared Memory (`scs-telemetry.dll`)

* **Sumber:** `RenCloud/scs-sdk-plugin` (Rilis Resmi `V.1.12.1`)
* **URL Unduhan:** `https://github.com/RenCloud/scs-sdk-plugin/releases/download/V.1.12.1/release_v_1_12_1.zip`
* **Lokasi Berkas di Repo:** `telemetry/plugins/scs-telemetry.dll` (Win64 build, 42.496 bytes)
* **Lokasi Instalasi di Game ETS2:**  
  `D:\SteamLibrary\steamapps\common\Euro Truck Simulator 2\bin\win_x64\plugins\scs-telemetry.dll`
* **Mekanisme IPC:** Windows Memory-Mapped File (`Local\SCSTelemetry`) dengan ukuran blok memori 32 KB.

### Pemetaan Byte Offset Struct Shared Memory (`scsTelemetryMap_s`):
* `sdkActive`: Offset 0 (`bool`, 1 byte)
* `paused`: Offset 4 (`bool`, 1 byte)
* `truck_f.speed`: Offset 948 (`float`, 4 bytes, satuan $\text{m/s}$)
* `truck_f.userThrottle`: Offset 960 (`float`, 4 bytes, rentang $0.0 - 1.0$)
* `truck_f.userBrake`: Offset 964 (`float`, 4 bytes, rentang $0.0 - 1.0$)
* `truck_f.speedLimit`: Offset 1068 (`float`, 4 bytes, satuan $\text{m/s}$)
