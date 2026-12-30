"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import flicker_2


def test_version_is_set() -> None:
    assert flicker_2.__version__
