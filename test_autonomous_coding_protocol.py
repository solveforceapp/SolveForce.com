import pytest

from autonomous_coding_protocol import transcode_language, transcode_list


def test_transcode_language():
    assert transcode_language("EN") == "English"
    assert transcode_language("en") == "English"
    assert transcode_language("Unknown") == "Unknown"


def test_transcode_list():
    codes = ["EN", "ES", "RU"]
    assert transcode_list(codes) == ["English", "Spanish", "Russian"]
