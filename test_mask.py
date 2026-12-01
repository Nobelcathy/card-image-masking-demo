from PIL import Image

from mask import find_sensitive, luhn_valid, mask_image, ocr_lines


def kinds(line):
    return [kind for kind, _, _ in find_sensitive(line)]


def test_luhn():
    assert luhn_valid("4111111111111111")
    assert not luhn_valid("4111111111111112")


def test_detects_each_type():
    assert kinds("Card: 4111-1111-1111-1111") == ["card_number"]
    assert kinds("Expiry: 12/30") == ["expiry"]
    assert kinds("CVV: 123") == ["cvv"]


def test_ignores_other_numbers():
    assert kinds("Order ID: 1234567890123") == []
    assert kinds("Date: 30/11/2026") == []


def test_end_to_end():
    masked, counts = mask_image(Image.open("samples/input.png"))
    assert counts == {"card_number": 1, "expiry": 1, "cvv": 1}
    text = " ".join(t for line in ocr_lines(masked) for t, _ in line)
    assert "4111" not in text and "12/30" not in text
