# python_tests/test_countdown.py
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


def _load_countdown():
    here = Path(__file__).resolve().parent
    count_py = here / "count.py"

    spec = importlib.util.spec_from_file_location("count_module", count_py)
    assert spec is not None and spec.loader is not None, f"Couldn't load module from {count_py}"

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[union-attr]
    return module.countdown


def test_countdown_step_1_basic() -> None:
    countdown = _load_countdown()
    assert list(countdown(3)) == [3, 2, 1, 0]


def test_countdown_zero() -> None:
    countdown = _load_countdown()
    assert list(countdown(0)) == [0]


def test_countdown_negative_is_empty() -> None:
    countdown = _load_countdown()
    assert list(countdown(-1)) == []


def test_countdown_step_divides_evenly_hits_zero() -> None:
    countdown = _load_countdown()
    assert list(countdown(10, 2)) == [10, 8, 6, 4, 2, 0]


def test_countdown_step_does_not_divide_evenly_stops_above_zero() -> None:
    countdown = _load_countdown()
    assert list(countdown(10, 3)) == [10, 7, 4, 1]


def test_countdown_step_larger_than_n_yields_just_n() -> None:
    countdown = _load_countdown()
    assert list(countdown(5, 10)) == [5]


def test_countdown_step_equal_to_n_yields_n_then_zero() -> None:
    countdown = _load_countdown()
    assert list(countdown(6, 6)) == [6, 0]


@pytest.mark.parametrize("bad_step", [0, -1, -5])
def test_countdown_rejects_non_positive_step(bad_step: int) -> None:
    countdown = _load_countdown()
    with pytest.raises(ValueError):
        list(countdown(10, bad_step))


def test_countdown_is_lazy_iterator() -> None:
    countdown = _load_countdown()
    it = countdown(10, 3)
    assert iter(it) is it  # typical iterator property
    assert next(it) == 10
    assert next(it) == 7
