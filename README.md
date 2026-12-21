# ESP32 Repeater + Deauther (Experimental)

Experimental fork of ESP32 WiFi Repeater with WiFi security testing features.
Based on `Ibneilyas124/ESP32_Wifi_Repeater` (v2.1.0-stable).

## Features

### Repeater (safe, unchanged)
- NAT/NAPT WiFi repeater
- 5 upstream networks with fast failover
- Blue LED status indicator, Setup Mode signal meter
- Online OTA update
- Whitelist, Website blocklist, Connected devices, Failed login log, Connection history
- One-Click diagnosis, Speed/ping tools
- Config export/import, Factory reset

### Cyber tools (password: Falcon@123)
- Target scan
- Deauth monitor (passive)
- PMKID / Handshake capture (passive)
- Deauth attack (active injection — **experimental, may break the repeater's own WiFi**)
- Evil Twin / Beacon spam (active injection — **experimental**)

## Build
Every push to `main` triggers GitHub Actions to build:
- `esp32-wifi-repeater.bin` (OTA update)
- `full-flash-0x0.bin` (full flash at 0x0)
- `bootloader.bin`, `partition-table.bin`

## Safety notice
This repo is **experimental**. Active injection features (deauth attack, evil twin) may
disrupt the repeater's own WiFi. Recover via USB-TTL + PC if the firmware becomes unstable.
For stable repeater use, refer to `Ibneilyas124/ESP32_Wifi_Repeater` (v2.1.0-stable).
