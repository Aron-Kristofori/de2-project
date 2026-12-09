from machine import Pin
from tm1637 import TM1637Decimal

# Project wiring: CLK=GPIO16, DIO=GPIO17.
display = TM1637Decimal(Pin(16), Pin(17))

display.brightness(4)
print("Brightness:", display.brightness())
display.show("TEST")
display.number(1234)
display.hex(0xBEEF)
display.numbers(12, 34)
display.temperature(25)
display.show("98.5")
display.scroll("HELLO", delay=100)
display.brightness(7)
