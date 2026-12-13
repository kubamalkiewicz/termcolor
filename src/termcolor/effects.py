"""Custom extension (lab fork): gradient and rainbow text effects.

Builds on the existing :func:`termcolor.colored` (24-bit RGB support), so it
respects the same NO_COLOR / FORCE_COLOR / tty rules as the rest of the library.
"""

from __future__ import annotations

from termcolor.termcolor import _check_rgb, can_colorize, colored

RAINBOW: tuple[tuple[int, int, int], ...] = (
    (255, 0, 0),
    (255, 127, 0),
    (255, 255, 0),
    (0, 200, 0),
    (0, 0, 255),
    (75, 0, 130),
    (148, 0, 211),
)


def _lerp(
    a: tuple[int, int, int], b: tuple[int, int, int], t: float
) -> tuple[int, int, int]:
    return (
        round(a[0] + (b[0] - a[0]) * t),
        round(a[1] + (b[1] - a[1]) * t),
        round(a[2] + (b[2] - a[2]) * t),
    )


def gradient(
    text: object,
    start: tuple[int, int, int],
    end: tuple[int, int, int],
    *,
    no_color: bool | None = None,
    force_color: bool | None = None,
) -> str:
    """Colour each character of *text* along a linear RGB gradient.

    Example:
        gradient("Hello, World!", (255, 0, 0), (0, 0, 255))  # red -> blue
    """
    _check_rgb(start)
    _check_rgb(end)
    result = str(text)
    if not can_colorize(no_color=no_color, force_color=force_color):
        return result
    n = len(result)
    if n == 0:
        return result
    out = []
    for i, ch in enumerate(result):
        t = i / (n - 1) if n > 1 else 0.0
        out.append(colored(ch, _lerp(start, end, t), force_color=True))
    return "".join(out)


def rainbow(
    text: object,
    *,
    no_color: bool | None = None,
    force_color: bool | None = None,
) -> str:
    """Cycle the characters of *text* through the colours of the rainbow.

    Whitespace is left uncoloured so the colour sequence follows visible letters.
    """
    result = str(text)
    if not can_colorize(no_color=no_color, force_color=force_color):
        return result
    out = []
    i = 0
    for ch in result:
        if ch.isspace():
            out.append(ch)
            continue
        out.append(colored(ch, RAINBOW[i % len(RAINBOW)], force_color=True))
        i += 1
    return "".join(out)
