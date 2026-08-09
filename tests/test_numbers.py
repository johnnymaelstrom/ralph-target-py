"""Tests for ralph_target.numbers.roman_to_int."""

import pytest

from ralph_target.numbers import roman_to_int

# ---------------------------------------------------------------------------
# Examples from the ticket
# ---------------------------------------------------------------------------

class TestTicketExamples:
    def test_iii(self) -> None:
        assert roman_to_int("III") == 3

    def test_iv(self) -> None:
        assert roman_to_int("IV") == 4

    def test_ix(self) -> None:
        assert roman_to_int("IX") == 9

    def test_lviii(self) -> None:
        assert roman_to_int("LVIII") == 58

    def test_mcmxciv(self) -> None:
        assert roman_to_int("MCMXCIV") == 1994


# ---------------------------------------------------------------------------
# Single-letter numerals
# ---------------------------------------------------------------------------

class TestSingleLetters:
    def test_i(self) -> None:
        assert roman_to_int("I") == 1

    def test_v(self) -> None:
        assert roman_to_int("V") == 5

    def test_x(self) -> None:
        assert roman_to_int("X") == 10

    def test_l(self) -> None:
        assert roman_to_int("L") == 50

    def test_c(self) -> None:
        assert roman_to_int("C") == 100

    def test_d(self) -> None:
        assert roman_to_int("D") == 500

    def test_m(self) -> None:
        assert roman_to_int("M") == 1000


# ---------------------------------------------------------------------------
# Boundary values
# ---------------------------------------------------------------------------

class TestBoundaries:
    def test_minimum(self) -> None:
        assert roman_to_int("I") == 1

    def test_maximum(self) -> None:
        assert roman_to_int("MMMCMXCIX") == 3999


# ---------------------------------------------------------------------------
# Additional valid values (subtractive pairs)
# ---------------------------------------------------------------------------

class TestSubtractivePairs:
    def test_xl(self) -> None:
        assert roman_to_int("XL") == 40

    def test_xc(self) -> None:
        assert roman_to_int("XC") == 90

    def test_cd(self) -> None:
        assert roman_to_int("CD") == 400

    def test_cm(self) -> None:
        assert roman_to_int("CM") == 900


# ---------------------------------------------------------------------------
# Invalid inputs – must raise ValueError
# ---------------------------------------------------------------------------

class TestInvalidInputs:
    def test_empty_string(self) -> None:
        with pytest.raises(ValueError):
            roman_to_int("")

    def test_non_roman_character(self) -> None:
        with pytest.raises(ValueError):
            roman_to_int("ABC")

    def test_iiii_malformed(self) -> None:
        """IIII is not canonical – canonical form of 4 is IV."""
        with pytest.raises(ValueError):
            roman_to_int("IIII")

    def test_vx_malformed(self) -> None:
        """VX is not a valid subtractive pair."""
        with pytest.raises(ValueError):
            roman_to_int("VX")

    def test_ic_malformed(self) -> None:
        """IC is not a valid subtractive pair."""
        with pytest.raises(ValueError):
            roman_to_int("IC")

    def test_lowercase(self) -> None:
        with pytest.raises(ValueError):
            roman_to_int("iv")

    def test_mixed_case(self) -> None:
        with pytest.raises(ValueError):
            roman_to_int("Iv")
