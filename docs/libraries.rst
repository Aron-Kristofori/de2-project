Library overview
================

The ``libs/`` folder contains four hardware drivers and one display helper.
The modules target MicroPython and are intended to run on the Pico, not on a
desktop Python interpreter.

.. list-table::
   :header-rows: 1

   * - Folder
     - Module(s)
     - Purpose
   * - ``TM1637``
     - ``tm1637``
     - Controls a four-digit TM1637 seven-segment display, including decimal
       points and formatting helpers.
   * - ``SH1106``
     - ``sh1106``, ``display``
     - ``sh1106`` is the low-level I2C/SPI OLED driver. ``display`` provides
       the radio UI: station name, scrolling RadioText, and volume.
   * - ``KY040``
     - ``rotary``, ``rotary_irq_rp2``
     - ``rotary`` implements the encoder state machine; ``rotary_irq_rp2``
       connects it to Raspberry Pi Pico GPIO interrupts.
   * - ``SI4703``
     - ``fm_tuner``
     - Tunes the FM receiver, controls volume, and polls/decodes RDS data.

Hardware and runtime notes
--------------------------

* The drivers depend on MicroPython modules such as ``machine``, ``framebuf``,
  ``micropython``, and ``utime``. ``docs/conf.py`` provides lightweight
  stand-ins for Sphinx imports; it does not emulate or test the hardware.
* ``fm_tuner.hardware_reset()`` must run before creating the I2C bus, with the
  tuner SDA line held low during reset. The Si4703 default address is ``0x10``.
* ``RadioDisplay.update()`` is non-blocking and should be called frequently.
  It polls RDS on a timer; the Si4703 driver recommends polling at least every
  ~40 ms.
* The tuner and OLED can share an I2C bus (the project uses addresses ``0x10``
  and ``0x3c`` respectively).
* The KY040 driver is based on Mike Teachman's MicroPython rotary encoder
  library. The TM1637 and SH1106 drivers retain their upstream license and
  attribution notices in the source files.
