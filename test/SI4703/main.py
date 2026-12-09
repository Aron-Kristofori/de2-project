from machine import I2C, Pin
import fm_tuner

# Project wiring: RST=GPIO22, I2C0 SDA=GPIO4, SCL=GPIO5.
fm_tuner.hardware_reset(Pin(22), Pin(4))
i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
radio = fm_tuner.SI4703(i2c)

radio.set_band(fm_tuner.BAND_87_108)
radio.set_spacing(fm_tuner.SPACING_100K)
radio.set_deemphasis(fm_tuner.DEEMPH_50US)
radio.set_volume(3)

print("Tuned:", radio.tune(98.5), "MHz")
print("Frequency:", radio.get_frequency(), "MHz")
print("Volume:", radio.get_volume())
print("Signal:", radio.rssi(), "dBuV")
print("RDS group received:", radio.rds_poll())

if radio.rds_wait(5000):
    print("Station:", radio.ps, "PI:", radio.pi, "PTY:", radio.pty)
    print("RadioText:", radio.radiotext)
else:
    print("No station name received; check reception/RDS.")

radio.dump()
