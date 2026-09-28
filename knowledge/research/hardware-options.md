# Hardware options

Prices are estimates from UK listings and were not all verified.

| Option | Cost | Difficulty | Notes |
|---|---|---|---|
| A. Arduino Uno + 16x2 I2C LCD | £20-35 | Easy | Big tutorial base, 2 KB RAM tight, may not be allowed |
| B. Pico / Pico W + SSD1306 OLED | £15-25 | Easy-medium | 264 KB RAM, MicroPython, 3.3 V only. Current leading candidate |
| C. ESP32 + OLED + Wi-Fi | £20-30 | Medium-hard | Systems integration, high failure risk. Better as extension |
| D. Raspberry Pi + touchscreen | £80-150 | Medium | Little electronics content |

## Inputs
Tactile buttons (Up/Down/OK/Back), rotary encoder with push (KY-040) for numbers, potentiometers into the ADC for simulated vitals, 4x4 keypad for direct entry.

## Synthetic patient data
On-device seeded random generator (standalone), laptop over USB serial (repeatable tests), Wi-Fi from the web app (highest risk). Plan: on-device generator with seed button plus a serial test mode. The web calculator is the reference.

## Build path
Simulate in Wokwi (Pico/Uno/ESP32) or Tinkercad (Uno) -> breadboard -> stripboard with header sockets or KiCad PCB (about £5-15 for 5 boards, 1-2 weeks) -> enclosure (3D print or project box).

## Open
Which chip is permitted for the assessed circuit. Eduqas A-level Electronics was reported (unconfirmed) as preferring PICAXE; this project is a different qualification, so **check the actual Pearson brief**.

Sources: thepihut.com Pico W; uk.robotshop.com Uno; wokwi.com/micropython; picaxe.com/teaching.
