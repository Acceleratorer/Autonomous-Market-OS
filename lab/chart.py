"""BTCUSDT terminal charts. Prices share one scale; only closed candles are drawn."""

import math
import os
import shutil
import sys
import time
from datetime import datetime, timedelta, timezone

VN = timezone(timedelta(hours=7))


def _clock(ms, seconds=False):
    return datetime.fromtimestamp(ms / 1000, VN).strftime(
        "%H:%M:%S" if seconds else "%H:%M"
    )


def _vt():
    if not sys.stdout.isatty() or os.getenv("TERM") == "dumb":
        return False
    if os.name != "nt":
        return True
    import ctypes
    import msvcrt

    handle = ctypes.c_void_p(msvcrt.get_osfhandle(sys.stdout.fileno()))
    mode = ctypes.c_ulong()
    api = ctypes.windll.kernel32
    return bool(
        api.GetConsoleMode(handle, ctypes.byref(mode))
        and api.SetConsoleMode(handle, mode.value | 4)
    )


def _draw(data, width, color, height, projection=None):
    width = width or shutil.get_terminal_size().columns - 1
    height = max(3, height)
    if color is None:
        color = "NO_COLOR" not in os.environ and _vt()
    try:
        "│█░─◆".encode(sys.stdout.encoding or "utf-8")
        wick, up, down, flat, point = "│█░─◆"
    except UnicodeEncodeError:
        wick, up, down, flat, point = "|+#-*"

    def ink(s, code):
        return f"\033[{code}m{s}\033[0m" if color else s

    def move(x):
        return 92 if x > 0 else 91 if x < 0 else 37

    price = float(data["price"])
    bars = data["candles"]
    if not bars or not math.isfinite(price) or price <= 0:
        raise ValueError("Missing BTCUSDT quote or candles")
    extra = 0
    axis = (
        len(
            f"{max(price, max(x[2] for x in bars), projection[3] if projection else 0):,.2f}"
        )
        + 3
    )
    step = 3 if width >= 75 else 2
    future = []
    spacing = step
    if projection:
        minutes, target, lower, upper, estimates = projection
        previous = bars[-1][4]
        if not estimates:
            estimates = [(minutes, target, lower, upper)]
        if estimates[-1] != (minutes, target, lower, upper):
            raise ValueError("Forecast endpoint mismatch")
        prev_min = 0
        for m, value, lo, hi in estimates:
            if not (
                prev_min < m <= minutes
                and 0 < lo <= hi
                and value > 0
                and all(map(math.isfinite, (lo, hi, value)))
            ):
                raise ValueError("Invalid forecast path")
            future.append((m, previous, value, lo, hi))
            previous, prev_min = value, m
        spacing = max(2, min(5, round((width - axis) / (2 * len(future)))))
        extra = 1 + max(8, len(future) * spacing)
    count = max(1, (width - axis - extra) // step)
    bars = bars[-count:]
    last = bars[-1]
    opened, high, low, close = last[1:5]
    anchor = last[0] + 60_000
    stamp = _clock(data["received_ms"], True)
    title = f"BTCUSDT  {price:,.2f}  {stamp} VN"
    if width >= 60:
        title += f"   /   {len(bars)} x 1m   /   Binance"
    lines = [title[:width]]
    if width >= 64:
        lines.append(f"O {opened:,.2f}   H {high:,.2f}   L {low:,.2f}   C {close:,.2f}")
    top = max(b[2] for b in bars)
    bottom = min(b[3] for b in bars)
    if projection:
        for _, o, c, lo, hi in future:
            top = max(top, hi, c, o)
            bottom = min(bottom, lo, c, o)
    if top == bottom:
        top += 0.01
        bottom -= 0.01
    delta = (top - bottom) / (height - 1)

    def row(y):
        return round((top - y) / delta)

    if width >= axis + extra + step:
        grid = [[" " * step] * len(bars) for _ in range(height)]
        for i, (_, o, h, l, c, _) in enumerate(bars):
            body = up if c > o else down if c < o else flat
            for j in range(row(h), row(l) + 1):
                char = body if row(max(o, c)) <= j <= row(min(o, c)) else wick
                grid[j][i] = ink(char.center(step), move(c - o))
        for j, cells in enumerate(grid):
            y = top - delta * j
            label = (
                f"{y:>{axis - 2},.2f}"
                if j % 2 == 0 or j == height - 1
                else " " * (axis - 2)
            )
            line = ink(label + " " + wick, 90) + "".join(cells)
            if projection:
                line += ink(wick, 90)
                line += " " * ((extra - 1 - len(future) * spacing) // 2)
                for _, o, c, lo, hi in future:
                    glyph = " "
                    if row(max(o, c)) <= j <= row(min(o, c)):
                        glyph = up if c > o else down if c < o else flat
                    elif row(hi) <= j <= row(lo):
                        glyph = wick
                    tint = "38;5;39" if c > o else "38;5;208" if c < o else 37
                    line += ink(glyph.center(spacing), tint)
            lines.append(line.rstrip())
        gap = len(bars) * step
        times = _clock(anchor)
        if gap >= 12:
            times = _clock(bars[0][0] + 60_000) + times.rjust(gap - 5)
        labels = ""
        if projection:
            end = f"+{minutes}m"
            start = f"+{future[0][0]}m"
            labels = " " + (
                start + end.rjust(extra - 1 - len(start))
                if len(future) > 1 and extra >= len(start) + len(end) + 2
                else end.center(extra - 1)
            )
        lines.append((" " * axis + times.rjust(gap)[-gap:] + labels).rstrip())
        if projection and wick == "│":
            label = (
                "B3  "
                + ink("█ tăng", "38;5;39")
                + "  "
                + ink("░ giảm", "38;5;208")
                + "  ·  râu Q25–Q75"
            )
            if width >= 40:
                lines.append(label)
    if width >= 42 and wick == "│":
        lines.append(
            ink(up + " tăng", 92)
            + "   "
            + ink(down + " giảm", 91)
            + f"   {flat} ngang   đóng {_clock(anchor)} VN"
        )
    elif width >= 42:
        lines.append(
            ink(up + " up", 92)
            + "   "
            + ink(down + " down", 91)
            + f"   {flat} flat   close {_clock(anchor)} VN"
        )
    if projection:
        dst = anchor + minutes * 60_000
        when = _clock(dst)
        if (
            datetime.fromtimestamp(dst / 1000, VN).date()
            != datetime.fromtimestamp(anchor / 1000, VN).date()
        ):
            when += " (+1d)"
        text = f"{point} +{minutes}m {when} VN  {target:,.2f}"
        if width >= 48:
            text += f"  {(target / close - 1) * 100:+.3f}%"
        lines.append(ink(text[:width], 96))
        if lower != upper:
            lines.append(f"Q25-Q75  {lower:,.2f} - {upper:,.2f}"[:width])
    return "\n".join(lines)


def render(data, *, width=None, color=None, height=12):
    return _draw(data, width, color, height)


def forecast(
    data,
    minutes,
    target,
    *,
    estimates=None,
    low=None,
    high=None,
    width=None,
    color=None,
):
    bounds = (target if low is None else low, target if high is None else high)
    return _draw(data, width, color, 10, (minutes, target, *bounds, estimates))


def _wait(seconds):
    if os.name != "nt" or not sys.stdin.isatty():
        time.sleep(seconds)
        return False
    import msvcrt

    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if msvcrt.kbhit() and msvcrt.getwch() in ("q", "Q", "\x1b"):
            return True
        time.sleep(0.08)
    return False


def live(fetch, interval=5, overlay=None):
    """Refresh in an alternate screen. Redirected output gets one snapshot."""
    if not 1 <= interval <= 300:
        raise ValueError("Chart refresh interval must be 1..300 seconds")
    terminal = sys.stdout.isatty()
    vt = _vt()
    hint = "Q / Esc" if os.name == "nt" and sys.stdin.isatty() else "Ctrl+C"
    try:
        if vt:
            print("\033[?1049h\033[?25l", end="", flush=True)
        while True:
            try:
                data = fetch(60)
                frame = render(
                    data,
                    height=max(
                        3, min(18, shutil.get_terminal_size().lines - 8 - bool(overlay))
                    ),
                )
                if overlay:
                    frame += (
                        "\n"
                        + overlay(data)[
                            : max(1, shutil.get_terminal_size().columns - 1)
                        ]
                    )
            except (OSError, ValueError):
                if not terminal:
                    raise
                frame = "Binance offline. Retrying..."
            if not terminal:
                print(frame)
                return
            status = f"Refresh {interval}s   /   {hint} to exit"
            prefix = "\033[H\033[2J" if vt else ""
            print(prefix + frame + "\n" + status, flush=True)
            if _wait(interval):
                return
    except KeyboardInterrupt:
        pass
    finally:
        if vt:
            print("\033[0m\033[?25h\033[?1049l", end="", flush=True)
