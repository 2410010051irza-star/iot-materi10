# Dashboard Node-RED untuk Kontrol Relay dan Monitoring Suhu

Nama : Ahmad Irza Nor Rabiul Saputra
NPM  : 2410010051
Kelas: 5D Reguler Pagi BJM
Mata kuliah: Pemrograman Internet of Things (Pertemuan 10 - Kontrol Jarak Jauh)

## Deskripsi
Dashboard Node-RED untuk memantau suhu (gauge) dan mengontrol relay (switch) serta PWM LED (slider) lewat MQTT. ESP32 disimulasikan dengan program Python.

## Isi Repository
- `flow_materi10.json` : hasil ekspor flow Node-RED
- `simulasi_esp32.py`  : simulator ESP32 (Python, paho-mqtt)
- `screenshots/dashboard.png` : tampilan dashboard yang berjalan
- `video/demo.mp4` : video demo kontrol dari dashboard ke perangkat

## Topik MQTT (broker: broker.hivemq.com:1883)
| Fungsi | Topik | Payload |
|---|---|---|
| Suhu (monitoring) | iot/2410010051/sensor/suhu | angka, dikirim tiap 3 detik |
| Relay (GPIO 26) | iot/2410010051/aktuator/relay | ON / OFF |
| PWM LED (GPIO 2) | iot/2410010051/aktuator/pwm | 0 - 255 |

## Cara Menjalankan
1. Jalankan Node-RED, lalu import `flow_materi10.json`.
2. Pasang palet `node-red-dashboard`.
3. Jalankan simulator: `python simulasi_esp32.py`
4. Buka dashboard di http://localhost:1880/ui

## Screenshot
![Dashboard](screenshots/dashboard.png)