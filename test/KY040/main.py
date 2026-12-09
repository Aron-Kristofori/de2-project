import time
from rotary_irq_rp2 import RotaryIRQ

# Project wiring: CLK=GPIO12, DT=GPIO13.
encoder = RotaryIRQ(
    pin_num_clk=12,
    pin_num_dt=13,
    min_val=0,
    max_val=10,
    range_mode=RotaryIRQ.RANGE_WRAP,
    pull_up=True,
)

changed = False


def on_change():
    global changed
    changed = True


encoder.add_listener(on_change)
encoder.set(value=5)
print("Set value:", encoder.value())
encoder.reset()
print("Turn the encoder; Ctrl+C to stop.")

try:
    while True:
        if changed:
            changed = False
            print("Encoder value:", encoder.value())
        time.sleep_ms(50)
except KeyboardInterrupt:
    pass
finally:
    encoder.remove_listener(on_change)
    encoder.close()
