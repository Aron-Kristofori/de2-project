"""
radio_display.py - show Si4703 RDS info and volume on a small SH1106 OLED (128x64).
 
Screen layout (8x8 font, 16 characters per line):
 
    +--------------------------+
    |  STATION  (2x size)      |  y  0..15   station name (RDS PS)
    |                          |
    |  scrolling RadioText...  |  y 24..31   RadioText, scrolls if longer than the screen
    |                          |
    |  VOL [########    ] 07   |  y 48..55   volume bar + number
    +--------------------------+
 
The frequency is deliberately not shown.
 
Nothing here blocks: call RadioDisplay.update() as often as you like from your main
loop. It polls RDS every ~40 ms, advances the scroller on its own timer, and only
redraws (and sends to the OLED) the parts that changed.
 
Example:
 
    from machine import Pin, I2C
    import si4703, sh1106
    from radio_display import RadioDisplay
 
    si4703.hardware_reset(Pin(22), Pin(0))          # before creating the I2C bus
    i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400_000)
    radio = si4703.SI4703(i2c)
    oled = sh1106.SH1106_I2C(128, 64, i2c, None, 0x3c)
 
    radio.tune(98.5)
    ui = RadioDisplay(radio, oled)
 
    while True:
        ui.update()                                  # non-blocking, call often
        # ... read your buttons here, e.g. ui.volume_up() / ui.volume_down()
 
Both devices share one I2C bus (radio 0x10, OLED 0x3C). If you see bus errors at
400 kHz, drop to freq=100_000: the display then updates more slowly.
"""
import time
import framebuf
 
 
class RadioDisplay:
    PS_Y = 0       # station name, 16 px tall (2x font)
    RT_Y = 24      # RadioText line (page-aligned: one OLED page)
    VOL_Y = 48     # volume line (page-aligned: one OLED page)
 
    def __init__(self, radio, oled, scroll_ms=60, scroll_px=2, pause_ms=2000,
                 rds_poll_ms=40, idle_text="FM RADIO"):
        """
        radio        si4703.SI4703 instance
        oled         sh1106.SH1106_I2C instance
        scroll_ms    time between scroll steps of long RadioText
        scroll_px    pixels moved per scroll step
        pause_ms     how long the RadioText rests at its start before scrolling
        rds_poll_ms  RDS polling interval (the Si4703 needs <= ~40 ms)
        idle_text    shown in place of the station name until RDS delivers one
        """
        self.radio = radio
        self.oled = oled
        self.scroll_ms = scroll_ms
        self.scroll_px = scroll_px
        self.pause_ms = pause_ms
        self.rds_poll_ms = rds_poll_ms
        self.idle_text = idle_text
 
        self.w = oled.width
        self.cols = self.w // 8
        self.redraw()
 
    # ---------------- public API ----------------
 
    def update(self):
        """Call frequently from the main loop. Never blocks."""
        now = time.ticks_ms()
        if time.ticks_diff(now, self._t_rds) >= self.rds_poll_ms:
            self._t_rds = now
            self.radio.rds_poll()
            self._refresh_ps()
            self._refresh_rt(now)
        self._refresh_volume()
        self._scroll(now)
        self.oled.show()            # only sends pages that changed
 
    def redraw(self):
        """Clear the screen and draw everything again."""
        now = time.ticks_ms()
        self._t_rds = now
        self._t_scroll = now
        self._pause_until = now
        self._ps = None
        self._rt = ""
        self._rt_off = 0
        self._vol = None
        self.oled.fill(0)
        self._refresh_ps()
        self._draw_rt()
        self._refresh_volume()
        self.oled.show(True)
 
    def set_volume(self, volume):
        self.radio.set_volume(volume)
 
    def volume_up(self, step=1):
        self.radio.set_volume(self.radio.get_volume() + step)
 
    def volume_down(self, step=1):
        self.radio.set_volume(self.radio.get_volume() - step)
 
    # ---------------- station name ----------------
 
    def _refresh_ps(self):
        ps = self.radio.ps.strip() if self.radio.ps_complete else ""
        if ps == self._ps:
            return
        self._ps = ps
        self._draw_ps(ps or self.idle_text)
 
    def _draw_ps(self, text):
        oled = self.oled
        text = text[:self.cols]
        oled.fill_rect(0, self.PS_Y, self.w, 16, 0)
        if len(text) * 16 > self.w:                 # too wide for 2x: use normal size
            oled.text(text, (self.w - len(text) * 8) // 2, self.PS_Y + 4)
            return
 
        # Render the text at 1x into a scratch buffer, then draw every set pixel as 2x2.
        n = len(text) * 8
        col = bytearray(n)                          # MONO_VLSB, 8 rows: one byte per column
        framebuf.FrameBuffer(col, n, 8, framebuf.MONO_VLSB).text(text, 0, 0, 1)
        x0 = (self.w - n * 2) // 2
        y0 = self.PS_Y
        for cx in range(n):
            bits = col[cx]
            if bits:
                for cy in range(8):
                    if bits & (1 << cy):
                        oled.fill_rect(x0 + cx * 2, y0 + cy * 2, 2, 2, 1)
 
    # ---------------- RadioText ----------------
 
    def _refresh_rt(self, now):
        rt = self.radio.radiotext
        if rt == self._rt:
            return
        old = self._rt
        self._rt = rt
        if not old or not rt.startswith(old[:8]):   # genuinely new text: restart scroller
            self._rt_off = 0
            self._pause_until = time.ticks_add(now, self.pause_ms)
        else:                                       # same text still arriving: keep position
            self._rt_off = min(self._rt_off, self._loop_width())
        self._draw_rt()
 
    def _loop_width(self):
        return (len(self._rt) + 3) * 8              # text + 3 spaces of gap
 
    def _draw_rt(self):
        oled = self.oled
        y = self.RT_Y
        rt = self._rt
        oled.fill_rect(0, y, self.w, 8, 0)
        if not rt:
            return
        if len(rt) <= self.cols:                    # fits: show centered, no scrolling
            oled.text(rt, (self.w - len(rt) * 8) // 2, y)
        else:                                       # draw twice so the text wraps around
            off = self._rt_off
            oled.text(rt, -off, y)
            oled.text(rt, self._loop_width() - off, y)
 
    def _scroll(self, now):
        if len(self._rt) <= self.cols:
            return
        if time.ticks_diff(now, self._t_scroll) < self.scroll_ms:
            return
        self._t_scroll = now
        if time.ticks_diff(now, self._pause_until) < 0:
            return                                  # resting at the start
        self._rt_off += self.scroll_px
        if self._rt_off >= self._loop_width():
            self._rt_off = 0
            self._pause_until = time.ticks_add(now, self.pause_ms)
        self._draw_rt()
 
    # ---------------- volume ----------------
 
    def _refresh_volume(self):
        vol = self.radio.get_volume()
        if vol == self._vol:
            return
        self._vol = vol
        self._draw_volume(vol)
 
    def _draw_volume(self, vol):
        oled = self.oled
        y = self.VOL_Y
        bx = 28                                     # bar starts after the "VOL" label
        bw = self.w - 2 * bx                        # outer width of the bar
        oled.fill_rect(0, y, self.w, 8, 0)
        oled.text("VOL", 0, y)
        oled.rect(bx, y, bw, 8, 1)
        fill = vol * (bw - 4) // 15
        if fill:
            oled.fill_rect(bx + 2, y + 2, fill, 4, 1)
        oled.text("%2d" % vol, bx + bw + 4, y)
 
