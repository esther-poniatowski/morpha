"""Tests for the re-exports of morpha.utils.typing."""

import importlib
import re

from morpha.utils import typing as morpha_typing


def _documented_locations() -> dict[str, str]:
    """Return the canonical module of each name that the module docstring lists."""
    rows = re.findall(r"^(\w+(?:, \w+)*) : ([\w.]+)$", morpha_typing.__doc__ or "", re.MULTILINE)
    return {name: module for names, module in rows for name in names.split(", ")}


def test_docstring_lists_the_exported_names() -> None:
    assert set(_documented_locations()) == set(morpha_typing.__all__)


def test_each_name_comes_from_its_documented_module() -> None:
    for name, module in _documented_locations().items():
        canonical = getattr(importlib.import_module(module), name)
        assert getattr(morpha_typing, name) is canonical
