"""Sphinx configuration for the MicroPython library documentation."""

from pathlib import Path
import builtins
import sys
import time
import types


ROOT = Path(__file__).resolve().parents[1]
LIBS = ROOT / "libs"

# Each driver is a standalone MicroPython module kept in its own directory.
for library in ("KY040", "SH1106", "SI4703", "TM1637"):
    sys.path.insert(0, str(LIBS / library))

# The docs are built on a desktop, not on the Pico. Provide minimal stand-ins
# for hardware-only modules so autodoc can import and inspect the drivers.
micropython = types.ModuleType("micropython")
micropython.const = lambda value: value
sys.modules.setdefault("micropython", micropython)
if not hasattr(builtins, "const"):
    builtins.const = lambda value: value

machine = types.ModuleType("machine")


class Pin:
    IN = 0
    OUT = 1
    PULL_UP = 2
    IRQ_RISING = 4
    IRQ_FALLING = 8


machine.Pin = Pin
sys.modules.setdefault("machine", machine)

framebuf = types.ModuleType("framebuf")
framebuf.FrameBuffer = type("FrameBuffer", (), {})
framebuf.MONO_HMSB = 0
framebuf.MONO_VLSB = 1
sys.modules.setdefault("framebuf", framebuf)
sys.modules.setdefault("utime", types.ModuleType("utime"))

# MicroPython adds these helpers to `time`; the drivers import sleep_* at
# module load time. No hardware operations are run while building the docs.
time.sleep_ms = getattr(time, "sleep_ms", lambda _milliseconds: None)
time.sleep_us = getattr(time, "sleep_us", lambda _microseconds: None)

project = "Pico W FM Radio Libraries"
author = "BPC-DE2 project contributors"
release = "1.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

root_doc = "index"
exclude_patterns = ["_build"]
autodoc_typehints = "none"
autodoc_default_options = {
    "members": True,
    "show-inheritance": True,
}

html_theme = "alabaster"
