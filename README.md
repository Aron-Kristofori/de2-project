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
7. ADKeyboard Module V3
   
## Libraries used
I2C, SH1106_I2C, TM1637.hs

## Responsibilities
Aron - 3d printed faceplate, peripherals (OLED, 7-segment, rotary encoder, potentiometer, ADKeyboard Module V3)
Ondra - SI4703 library

## Pin/Bus Plan

|Pins |Device |
|---|---|
|#31 ADC0; #33 AGND | Potentiometer |
|#32 ADC1; #33 AGND | ADKeyboard Module V3|
|#15 DIO ; #14 CLK | 4-digit 7-segment display|
|#19 SW; #17 DT; #16 CLK | KY-040 Rotary Encoder|
|#29 RST | SI4703 FM Tuner|

Bus Plan
|Bus |Device |
|---|---|
|I2C0 (#6 SDA, #7 SCL)| SI4703 FM Tuner|
|I2C0 (#6 SDA, #7 SCL)| SH1106 OLED Display|
