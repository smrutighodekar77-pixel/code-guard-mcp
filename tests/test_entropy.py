from mcp_server.entropy import entropy, has_random_string
from mcp_server.scanner import scan_file


def test_repeated_character_has_zero_entropy():
    assert entropy("aaaa") == 0


def test_flags_random_string():
    assert has_random_string('value = "q7Rm2Xk9Lp4Tz8Wv3Nc6Hb1Yd5"')


def test_ignores_normal_sentence():
    assert not has_random_string('message = "please enter your name to continue"')


def test_ignores_long_identifier():
    assert not has_random_string('name = "user_profile_settings_page"')


def test_scanner_marks_entropy_only_as_low_confidence(tmp_path):
    (tmp_path / "a.py").write_text('value = "q7Rm2Xk9Lp4Tz8Wv3Nc6Hb1Yd5"\n')
    assert scan_file(tmp_path, "a.py") == ["Line 1: random-looking string (low confidence)"]