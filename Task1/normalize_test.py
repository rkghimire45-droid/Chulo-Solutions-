import pytest
from normalize import normalize_phone


# valid test case

def test_valid_with_country_code():
    assert normalize_phone("+9779812345678") == "+9779812345678"


def test_valid_starting_with_zero():
    assert normalize_phone("09812345678") == "+9779812345678"


def test_valid_10_digit_number():
    assert normalize_phone("9812345678") == "+9779812345678"



# Invalid test cases


def test_invalid_short_number():
    with pytest.raises(ValueError):
        normalize_phone("981234567")


def test_invalid_wrong_prefix():
    with pytest.raises(ValueError):
        normalize_phone("9612345678")


def test_invalid_characters():
    with pytest.raises(ValueError):
        normalize_phone("98A2345678")


# Edge test cases


def test_edge_case_with_spaces_and_dashes():
    assert normalize_phone("98-1234-5678") == "+9779812345678"


def test_edge_case_wrong_country_length():
    with pytest.raises(ValueError):
        normalize_phone("+977981234567")
