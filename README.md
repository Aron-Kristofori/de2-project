# Group Project: FM Radio Receiver for Raspberry Pi Pico W
This group project implemented an FM Radio Receiver, using the Si4703 chip, controlled by the Raspberry Pi Pico W. The Pico was the central component, coordinating input and output components via logic specified in src/main.py. The finished FM Radio Receiver can be tuned using a rotary encoder, the volume can be adjusted with a potentiometer. The commands are sent to the Si4703 board which takes the FM signal from the headphone cable and also has an integrated Audio Amplifier. Information can be seen on an OLED screen, which shows the  volume and RDS information of the radio station. The frequency is displayed on a separate 4-digit 7-segment display.

To get started it's enough to clone the repo and follow the Wiring Diagram. Use the rotary encoder to set the frequency and the potentiometer to set the volume.

<<<<<<< HEAD
![Poster](./res/de2_poster.pdf)
=======
Visit https://aron-kristofori.github.io/de2-project/ for the Sphinx documentation.
>>>>>>> 1e73c141e721efc3418e0430985f2988d2da6050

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

## Documentation
Sphinx documentation for the libraries in `libs/` is in `docs/`. Build it with:

```sh
python3 -m pip install -r docs/requirements.txt
python3 -m sphinx -b html docs docs/_build/html
```

Open `docs/_build/html/index.html` to view the generated documentation.

## Responsibilities
Aron - peripherals (7-segment, rotary encoder, potentiometer)

Ondra - FM-Radio library, OLED RDS display

## Pin/Bus Plan

|Pins |Device |
|---|---|
|#26 ADC0 | Potentiometer |
|#17 DIO ; #16 CLK | 4-digit 7-segment display|
|#13 DT; #12 CLK | KY-040 Rotary Encoder|
|#22 RST | SI4703 FM Tuner|

Bus Plan
|Bus |Device |
|---|---|
|I2C0 (#4 SDA, #5 SCL)| SI4703 FM Tuner|
|I2C0 (#4 SDA, #5 SCL)| SH1106 OLED Display|

## Timing plan
The Pico runs a control loop where all the input devices are polled, then if any changes are detected, commands are sent to the respective output devices.
A timer that runs at least every 40ms is used to poll RDS information and draw it to the OLED display.
The loop then sleeps for 50ms before beginning again.
