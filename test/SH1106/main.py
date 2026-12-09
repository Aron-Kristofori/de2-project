from machine import I2C, Pin
import time
from sh1106 import SH1106_I2C
from display import RadioDisplay

# Project wiring: I2C0 SDA=GPIO4, SCL=GPIO5.
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
oled = SH1106_I2C(128, 64, i2c, None, 0x3C)

# Exercise basic drawing and display controls.
oled.sleep(False)
oled.fill(0)
oled.text("SH1106 TEST", 0, 0)
oled.line(0, 16, 127, 16, 1)
oled.rect(0, 20, 40, 20, 1)
oled.fill_rect(50, 20, 20, 20, 1)
oled.pixel(100, 30, 1)
oled.contrast(128)
oled.invert(False)
oled.show()
oled.flip(True)
oled.flip(False)


class DemoRadio:
    ps = "TEST FM"
    ps_complete = True
    radiotext = "Sample RadioText scrolls across the screen"

    def __init__(self):
        self.volume = 7

    def rds_poll(self):
        return True

    def get_volume(self):
        return self.volume

    def set_volume(self, volume):
        self.volume = max(0, min(15, volume))


ui = RadioDisplay(DemoRadio(), oled, scroll_ms=50, pause_ms=0, rds_poll_ms=0)
ui.update()
ui.set_volume(8)
ui.volume_up()
ui.volume_down()
time.sleep_ms(60)
ui.update()
ui.redraw()
