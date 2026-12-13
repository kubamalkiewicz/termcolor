"""Tests for the lab-fork custom feature: termcolor.gradient / termcolor.rainbow"""

from __future__ import annotations

import pytest

import termcolor
from termcolor import RESET, gradient, rainbow


def test_gradient_endpoints() -> None:
    out = gradient("ab", (255, 0, 0), (0, 0, 255), force_color=True)
    assert out == f"\x1b[38;2;255;0;0ma{RESET}\x1b[38;2;0;0;255mb{RESET}"


def test_gradient_single_char_and_empty() -> None:
    assert gradient("x", (1, 2, 3), (9, 9, 9), force_color=True).startswith(
        "\x1b[38;2;1;2;3mx"
    )
    assert gradient("", (0, 0, 0), (255, 255, 255), force_color=True) == ""


def test_gradient_respects_no_color() -> None:
    assert gradient("plain", (255, 0, 0), (0, 0, 255), no_color=True) == "plain"


def test_gradient_rejects_bad_rgb() -> None:
    with pytest.raises(ValueError):
        gradient("x", (300, 0, 0), (0, 0, 0), force_color=True)


def test_rainbow_skips_whitespace() -> None:
    out = rainbow("a b", force_color=True)
    assert out == f"\x1b[38;2;255;0;0ma{RESET} \x1b[38;2;255;127;0mb{RESET}"


def test_rainbow_no_color() -> None:
    assert rainbow("hi", no_color=True) == "hi"


def test_exported() -> None:
    assert "gradient" in termcolor.__all__
    assert "rainbow" in termcolor.__all__
