"""Test GPIB resource discovery against a fake gpib-ctypes library.

:copyright: 2014-2024 by PyVISA-py Authors, see AUTHORS for more details.
:license: MIT, see LICENSE for more details.

"""

import pytest

from pyvisa import constants
from pyvisa_py.sessions import Session

from .fake_gpib import ALL_SAD, FIRST_SAD, NO_SAD, FakeBus, import_gpib_session_module


@pytest.fixture
def bus(monkeypatch):
    bus = FakeBus()
    import_gpib_session_module(monkeypatch, bus)
    return bus


def list_instr():
    cls = Session._session_classes[(constants.InterfaceType.gpib, "INSTR")]
    return cls.list_resources()


def test_primary_address_listener(bus):
    bus.listeners = {6: {NO_SAD}}
    assert list_instr() == ["GPIB0::6::INSTR"]


def test_secondary_address_listener(bus):
    bus.listeners = {9: {FIRST_SAD + 1}}
    assert list_instr() == ["GPIB0::9::1::INSTR"]


def test_device_ignoring_secondary_addresses_is_listed_once(bus):
    bus.listeners = {6: None}
    assert list_instr() == ["GPIB0::6::INSTR"]


def test_empty_addresses_are_not_scanned_for_secondaries(bus):
    """An empty primary address costs two checks, not 32 (pyvisa-py #249)."""
    bus.listeners = {6: {NO_SAD}}
    list_instr()
    # 30 addresses besides the board's own: 1 check for pad 6, 2 for the others
    assert len(bus.calls) == 1 + 29 * 2
    assert all(call[3] in (NO_SAD, ALL_SAD) for call in bus.calls)
