# HIL: UEFI and firmware, from zero

Max ~34 words per topic, plus commands. Goal: understand what runs before the operating system, in plain language, without assuming prior knowledge.

> You said you only know "DEX". In firmware the matching word is **DXE** (a boot stage). In Android, **DEX** is a bytecode file — unrelated. DXE appears in topic 6.

## 1. Firmware
Software baked into a chip on the motherboard. It runs before any operating system, wakes the hardware, and decides what boots. Think permanent, rarely changed, and very powerful.

## 2. BIOS vs UEFI
BIOS is the old 1980s firmware standard: slow, 16-bit, limited to small disks. UEFI replaced it: 64-bit, graphical, network-capable, and able to boot huge drives. Modern PCs say "UEFI".

## 3. Why you see "BIOS" everywhere
People still call the firmware setup screen "the BIOS", and Windows says "UEFI Firmware Settings". Same idea: the low-level menu before the OS. The label survived the technology.

## 4. The firmware chip
Firmware lives in flash memory (SPI NOR) soldered to the board. It holds the UEFI code, settings, and boot entries. Losing power keeps it; a bad update can corrupt it.

## 5. Power-on, simplified
Five stages: SEC (verify CPU), PEI (memory), DXE (drivers), BDS (choose boot target), Runtime (hand control to the OS). You only notice the middle two when something breaks.

## 6. What DXE means
DXE = Driver Execution Environment. It loads drivers for disks, USB, graphics, and network, then exposes them to the boot process. If you saw "DEX", DXE is almost certainly it.

## 7. UEFI is a tiny OS
Before Windows or Linux starts, UEFI already has filesystems, networking, a shell, and apps. It can update itself, download things, and run diagnostics — all while looking like a menu.

## 8. Boot entries
UEFI stores a list in NVRAM: name, disk, and path to a `.efi` file. The boot menu and `efibootmgr` edit that list. Wrong or missing entry = "no bootable device".

## 9. The ESP
The EFI System Partition is a small FAT32 partition, usually 100–500 MB, holding bootloaders like `bootmgfw.efi` (Windows) or `grubx64.efi` (Linux). Firmware reads FAT32, nothing else.

## 10. Secure Boot
A UEFI feature that only runs bootloaders signed by trusted keys. It blocks some malware and some Linux distros. Turn it off to install unsigned drivers, then back on.

## 11. Legacy / CSM
Compatibility Support Module pretends to be old BIOS so ancient systems boot. It conflicts with Secure Boot and modern installs. On new machines, leave it off.

## 12. The setup screen
Press Del, F2, or F10 at power-on (varies by vendor) to enter UEFI setup. There you change boot order, enable virtualization, set passwords, or update firmware. It's stored in NVRAM.

## 13. Updating firmware
Download only from the vendor, put it on a FAT32 USB, and follow their tool. Never interrupt power. Laptops should be plugged in and charged; a failed flash can brick the board.

## 14. Recovery
Many boards have dual firmware chips or a recovery jumper / USB mode. If an update fails, vendor docs describe re-flashing. A hardware programmer (CH341A) is the last resort.

## 15. Inspect from Linux
Confirm you booted UEFI and list the boot entries:
```bash
[ -d /sys/firmware/efi ] && echo UEFI || echo BIOS
sudo efibootmgr -v
```

## 16. Inspect from Windows
Check the mode and list firmware boot entries:
```cmd
msinfo32
bcdedit /enum firmware
```
"BIOS Mode: UEFI" confirms it. The entries show what the board will try.

## 17. Where settings live
Settings sit in NVRAM (battery-backed or flash). "Load defaults" wipes your tweaks but not the firmware. Clearing CMOS is the hardware version of the same reset.

## 18. Why it matters for you
Dual-booting, Secure Boot errors, GPU drivers, virtualization, and disk detection all start here. Understanding these five minutes saves hours of reinstalling the wrong thing.

## 19. Glossary
- **UEFI**: modern firmware interface.
- **DXE**: driver-loading boot stage.
- **ESP**: FAT32 boot partition.
- **NVRAM**: where boot entries and settings live.
- **CSM**: legacy compatibility mode.
- **Secure Boot**: signature check on bootloaders.

## Exercises (write them yourself)
1. **Identify your machine.** Use topic 15 or 16 and write down: firmware mode, vendor, and version.
2. **Look, don't touch.** Enter UEFI setup and find boot order, Secure Boot state, and the virtualization toggle. Change nothing yet.
3. **Explain the ESP.** In one sentence, say why a missing ESP breaks booting even when the OS partition is intact.
