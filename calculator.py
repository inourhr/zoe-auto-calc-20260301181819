"""Programmer calculator supporting multiple number bases and bitwise operations."""


def parse_number(value):
    """
    Parse a number in hex (0x), binary (0b), octal (0o), or decimal format.
    
    Args:
        value: String or int representation of a number
        
    Returns:
        Integer value
        
    Raises:
        ValueError: If the value cannot be parsed
    """
    if isinstance(value, int):
        return value
    
    value = str(value).strip()
    
    try:
        # Python's int() handles 0x, 0b, 0o prefixes automatically with base=0
        return int(value, 0)
    except ValueError:
        raise ValueError(f"Cannot parse '{value}' as a number")


def add(a, b):
    """Add two numbers."""
    return parse_number(a) + parse_number(b)


def sub(a, b):
    """Subtract b from a."""
    return parse_number(a) - parse_number(b)


def and_(a, b):
    """Bitwise AND of two numbers."""
    return parse_number(a) & parse_number(b)


def or_(a, b):
    """Bitwise OR of two numbers."""
    return parse_number(a) | parse_number(b)


def xor(a, b):
    """Bitwise XOR of two numbers."""
    return parse_number(a) ^ parse_number(b)


def not_(a, bits=32):
    """
    Bitwise NOT of a number.
    
    Args:
        a: Number to invert
        bits: Bit width for the operation (default: 32)
        
    Returns:
        Inverted value within the specified bit width
    """
    value = parse_number(a)
    # Create a mask for the specified bit width and invert within that range
    mask = (1 << bits) - 1
    return (~value) & mask


def shl(a, shift):
    """Left shift a by shift bits."""
    return parse_number(a) << parse_number(shift)


def shr(a, shift):
    """Right shift a by shift bits."""
    return parse_number(a) >> parse_number(shift)


def format_result(value, base='dec'):
    """
    Format a result in the specified base.
    
    Args:
        value: Integer value to format
        base: Output format - 'hex', 'bin', 'oct', or 'dec'
        
    Returns:
        Formatted string
    """
    if base == 'hex':
        return hex(value)
    elif base == 'bin':
        return bin(value)
    elif base == 'oct':
        return oct(value)
    else:
        return str(value)
