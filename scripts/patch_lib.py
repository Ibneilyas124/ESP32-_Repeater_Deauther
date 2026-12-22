#!/usr/bin/env python3
import subprocess, sys, os, shutil

LIB = "/opt/esp/idf/components/esp_wifi/lib/esp32/libnet80211.a"
TMP = "/tmp/patch_work"
os.makedirs(TMP, exist_ok=True)
shutil.copy(LIB, TMP + "/lib.a")
subprocess.check_call(["ar", "x", "lib.a", "ieee80211_output.o"], cwd=TMP)

out = subprocess.check_output(["xtensa-esp32-elf-objdump", "-d", "ieee80211_output.o"], cwd=TMP).decode()
func_addr = None
lines = out.splitlines()
for i, line in enumerate(lines):
    if "<ieee80211_raw_frame_sanity_check>:" in line:
        for j in range(i+1, min(i+5, len(lines))):
            parts = lines[j].split(":")
            if len(parts) >= 2:
                try:
                    func_addr = int(parts[0].strip(), 16)
                    break
                except ValueError:
                    continue
        break

if func_addr is None:
    print("ERROR: function not found")
    sys.exit(1)
print("func .text addr = 0x%x" % func_addr)

hout = subprocess.check_output(["xtensa-esp32-elf-objdump", "-h", "ieee80211_output.o"], cwd=TMP).decode()
text_file_off = None
for line in hout.splitlines():
    parts = line.split()
    if len(parts) >= 7 and parts[1] == ".text":
        text_file_off = int(parts[5], 16)
        break
if text_file_off is None:
    print("ERROR: .text fileoff not found")
    sys.exit(1)
print(".text file offset = 0x%x" % text_file_off)

data = bytearray(open(TMP + "/ieee80211_output.o", "rb").read())
patch_off = text_file_off + func_addr + 3
print("patch at 0x%x" % patch_off)
print("bytes before: %s" % data[patch_off:patch_off+2].hex())
data[patch_off:patch_off+4] = bytes([0x2c, 0x02, 0x0d, 0xf0])
open(TMP + "/ieee80211_output.o", "wb").write(data)
print("patched")

subprocess.check_call(["ar", "rcs", "lib.a", "ieee80211_output.o"], cwd=TMP)
shutil.copy(TMP + "/lib.a", LIB)
print("library updated")
