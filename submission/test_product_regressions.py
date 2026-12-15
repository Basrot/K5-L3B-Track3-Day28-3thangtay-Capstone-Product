"""Additional product behavior checks, separate from the frozen lab tests."""
import pytest

from product import voice


@pytest.mark.parametrize('transcript, expected', [
    ('đê hát hai không bảy', 'DH-207'),
    ('ĐÊ HÁT   hai, không bảy', 'DH-207'),
    ('đê hát hai bảy', None),
    ('DH-207, tôi sửa lại DH-482', 'DH-482'),
    ('đê hát hai không bảy, tôi sửa lại DH-482', 'DH-482'),
    ('DH-482, tôi sửa lại đê hát hai không bảy', 'DH-207'),
    ('DH-482, tôi sửa lại đê hát hai', None),
    ('DH-482, tôi sửa lại DH-27', None),
])
def test_voice_slots_and_corrections(transcript, expected):
    out = voice.parse(transcript)
    assert out['order_id'] == expected
    assert out['ask_back'] is (expected is None)
    if expected is not None:
        assert out['evidence'] and out['evidence'] in transcript
