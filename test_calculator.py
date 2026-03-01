"""Unit tests for programmer calculator."""

import unittest
from calculator import (
    parse_number, add, sub, and_, or_, xor, not_, shl, shr, format_result
)


class TestParseNumber(unittest.TestCase):
    """Tests for number parsing in different bases."""
    
    def test_parse_decimal(self):
        """Test parsing decimal numbers."""
        self.assertEqual(parse_number("42"), 42)
        self.assertEqual(parse_number("0"), 0)
        self.assertEqual(parse_number("999"), 999)
    
    def test_parse_hexadecimal(self):
        """Test parsing hexadecimal numbers."""
        self.assertEqual(parse_number("0x10"), 16)
        self.assertEqual(parse_number("0xFF"), 255)
        self.assertEqual(parse_number("0x0"), 0)
        self.assertEqual(parse_number("0xDEADBEEF"), 3735928559)
    
    def test_parse_binary(self):
        """Test parsing binary numbers."""
        self.assertEqual(parse_number("0b1010"), 10)
        self.assertEqual(parse_number("0b11111111"), 255)
        self.assertEqual(parse_number("0b0"), 0)
    
    def test_parse_octal(self):
        """Test parsing octal numbers."""
        self.assertEqual(parse_number("0o10"), 8)
        self.assertEqual(parse_number("0o77"), 63)
        self.assertEqual(parse_number("0o0"), 0)
    
    def test_parse_int(self):
        """Test parsing int objects."""
        self.assertEqual(parse_number(42), 42)
        self.assertEqual(parse_number(0), 0)
    
    def test_parse_invalid(self):
        """Test parsing invalid input."""
        with self.assertRaises(ValueError):
            parse_number("invalid")
        with self.assertRaises(ValueError):
            parse_number("0xGGG")


class TestArithmeticOperations(unittest.TestCase):
    """Tests for arithmetic operations."""
    
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(100, 200), 300)
    
    def test_add_hex(self):
        """Test addition with hexadecimal numbers."""
        self.assertEqual(add("0x10", "0x20"), 48)
        self.assertEqual(add("0xFF", 1), 256)
    
    def test_add_mixed_bases(self):
        """Test addition with mixed number bases."""
        self.assertEqual(add("0b1010", 5), 15)
        self.assertEqual(add("0o10", "0x10"), 24)
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(sub(10, 3), 7)
        self.assertEqual(sub(0, 0), 0)
        self.assertEqual(sub(100, 200), -100)
    
    def test_sub_hex(self):
        """Test subtraction with hexadecimal numbers."""
        self.assertEqual(sub("0x20", "0x10"), 16)
        self.assertEqual(sub("0xFF", "0xFF"), 0)
    
    def test_sub_mixed_bases(self):
        """Test subtraction with mixed number bases."""
        self.assertEqual(sub("0b1010", 5), 5)
        self.assertEqual(sub("0o10", 4), 4)


class TestBitwiseOperations(unittest.TestCase):
    """Tests for bitwise operations."""
    
    def test_and(self):
        """Test bitwise AND."""
        self.assertEqual(and_(12, 10), 8)  # 0b1100 & 0b1010 = 0b1000
        self.assertEqual(and_("0xFF", "0x0F"), 15)
        self.assertEqual(and_("0b1111", "0b1010"), 10)
    
    def test_or(self):
        """Test bitwise OR."""
        self.assertEqual(or_(12, 10), 14)  # 0b1100 | 0b1010 = 0b1110
        self.assertEqual(or_("0xF0", "0x0F"), 255)
        self.assertEqual(or_("0b1000", "0b0100"), 12)
    
    def test_xor(self):
        """Test bitwise XOR."""
        self.assertEqual(xor(12, 10), 6)  # 0b1100 ^ 0b1010 = 0b0110
        self.assertEqual(xor("0xFF", "0xFF"), 0)
        self.assertEqual(xor("0b1111", "0b1010"), 5)
    
    def test_not(self):
        """Test bitwise NOT."""
        # Default 32-bit NOT
        self.assertEqual(not_(0), 0xFFFFFFFF)
        self.assertEqual(not_("0xFF"), 0xFFFFFF00)
        self.assertEqual(not_("0b1010", bits=8), 0xF5)  # 0b11110101
    
    def test_not_different_widths(self):
        """Test NOT with different bit widths."""
        self.assertEqual(not_(0, bits=8), 0xFF)
        self.assertEqual(not_(0, bits=16), 0xFFFF)
        self.assertEqual(not_(255, bits=8), 0)
    
    def test_shl(self):
        """Test left shift."""
        self.assertEqual(shl(1, 3), 8)
        self.assertEqual(shl("0b1010", 2), 40)  # 0b101000
        self.assertEqual(shl("0xFF", 8), 0xFF00)
    
    def test_shr(self):
        """Test right shift."""
        self.assertEqual(shr(8, 3), 1)
        self.assertEqual(shr("0b101000", 2), 10)  # 0b1010
        self.assertEqual(shr("0xFF00", 8), 0xFF)


class TestFormatResult(unittest.TestCase):
    """Tests for result formatting."""
    
    def test_format_decimal(self):
        """Test decimal formatting."""
        self.assertEqual(format_result(42, 'dec'), "42")
        self.assertEqual(format_result(0, 'dec'), "0")
    
    def test_format_hexadecimal(self):
        """Test hexadecimal formatting."""
        self.assertEqual(format_result(255, 'hex'), "0xff")
        self.assertEqual(format_result(16, 'hex'), "0x10")
    
    def test_format_binary(self):
        """Test binary formatting."""
        self.assertEqual(format_result(10, 'bin'), "0b1010")
        self.assertEqual(format_result(0, 'bin'), "0b0")
    
    def test_format_octal(self):
        """Test octal formatting."""
        self.assertEqual(format_result(8, 'oct'), "0o10")
        self.assertEqual(format_result(63, 'oct'), "0o77")


class TestComplexOperations(unittest.TestCase):
    """Tests for complex operation combinations."""
    
    def test_chained_operations(self):
        """Test chaining multiple operations."""
        # (0x10 + 0x20) & 0xFF
        result = and_(add("0x10", "0x20"), "0xFF")
        self.assertEqual(result, 48)
        
        # (0b1010 << 2) | 0b0011
        result = or_(shl("0b1010", 2), "0b0011")
        self.assertEqual(result, 43)  # 0b101011
    
    def test_negative_results(self):
        """Test operations that produce negative results."""
        self.assertEqual(sub(5, 10), -5)
        # Note: Bitwise operations on negative numbers follow Python's semantics
    
    def test_large_numbers(self):
        """Test operations on large numbers."""
        self.assertEqual(add("0xFFFFFFFF", 1), 0x100000000)
        self.assertEqual(shl(1, 63), 0x8000000000000000)


if __name__ == '__main__':
    unittest.main()
