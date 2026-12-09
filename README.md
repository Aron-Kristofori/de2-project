# Group Project: FM Radio Reciever for Raspberry Pi Pico W

## Group Members
- Áron Kristofori
- Ondřej Polášek

# Top-Level schematic
![Top-Level schematic](./res/block_diagram.svg)

# Wiring Diagram
![Wiring Diagram](./res/wiring_diagram.svg)
## Hardware Used
1. Raspberry Pi Pico W
2. SI4703 I2C FM Tuner
3. I2C OLED Display Module - RDS Information (SH1106)
4. Potentiometer - Volume setting
5. 4-Digit LED Display - Frequency display (TM1637)
6. Rotary Encoder - Frequency tuning (KY040)
   
## Libraries used
- [micropython-rotary](https://github.com/MikeTeachman/micropython-rotary) by Mike Teachman
- [sh1106.py](https://github.com/robert-hh/SH1106) by Dopieralski, Hammelrath, Weber
- [micropython-tm1637](https://github.com/mcauser/micropython-tm1637) by Mike Causer
- MicroPython v1.29.0

## Responsibilities
Aron - peripherals (7-segment, rotary encoder, potentiometer)

Ondra - FM-Radio library, OLED RDS display

## Pin/Bus Plan

|Pins |Device |
|---|---|
|#31 ADC0; #33 AGND | Potentiometer |
|#22 DIO ; #21 CLK | 4-digit 7-segment display|
|#19 SW; #17 DT; #16 CLK | KY-040 Rotary Encoder|
|#29 RST | SI4703 FM Tuner|

Bus Plan
|Bus |Device |
|---|---|
|I2C0 (#6 SDA, #7 SCL)| SI4703 FM Tuner|
|I2C0 (#6 SDA, #7 SCL)| SH1106 OLED Display|
