"""String and number processing functions for OSU CS362 Group Project.

This module performs three distinct functions as required by the Oregon State
University CS362 Group Project assignment for the Summer 2026 quarter. The
project was an exercise of the Continuous Integration workflow implemented in
a team environment utilizing various testing techniques and a formal Code
Review process.
"""


def _convert_hex(num_str):
    """Convert a hexadecimal string to a base 10 integer.

    Helper function for conv_num().

    Args:
        num_str (str): String to convert

    Returns:
        result (int): Converted base 10 integer
    """
    if num_str[0:2].upper() == "0X":
        hex_str = num_str[2:]
    else:
        hex_str = num_str[3:]

    if not hex_str:
        return None

    result = 0

    for char in hex_str.upper():
        if "0" <= char <= "9":
            digit = ord(char) - ord("0")
        elif "A" <= char <= "F":
            digit = ord(char) - ord("A") + 10
        else:
            return None

        # Shift accumulated one hex place, then add this digit
        result = result * 16 + digit

    return result


def _convert_decimal(num_str):
    """Convert a string to an integer or floating-point number.

    Helper function for conv_num().

    Args:
        num_str (str): String to convert

    Returns:
        result (int): Converted base 10 integer
    """
    result = 0
    decimal_found = False
    decimal_places = 1
    digit_found = False

    for char in num_str:
        if char == "-":
            continue

        if char == ".":
            if decimal_found:
                return None

            decimal_found = True
            continue

        if not ("0" <= char <= "9"):
            return None

        digit = ord(char) - ord("0")
        digit_found = True

        if decimal_found:
            # Each fractional digit is worth its value over the next power of ten
            decimal_places *= 10
            result += digit / decimal_places
        else:
            result = result * 10 + digit

    if not digit_found:
        return None

    if num_str[0] == "-":
        result *= -1

    return result


def conv_num(num_str):
    """Convert a string into a base 10 number.

    Take a hexadecimal, integer, or floating-point number represented in a
    string and convert into a base 10 number. For floating-point numbers passed
    as an arguments, floating-point numbers will be returned. For hexadecimal
    and integer values passed as arguments, integers will be returned.

    Args:
        num_str (str):

    Returns:
        int: Converted base 10 integer or floating-point number.
    """
    if not isinstance(num_str, str) or not num_str:
        return None

    # A minus sign is only valid as the very first character
    if num_str.count("-") > 1:
        return None

    if "-" in num_str[1:]:
        return None

    if num_str[0:2].upper() == "0X":
        if "." in num_str:
            return None
        return _convert_hex(num_str)

    if num_str[0:3].upper() == "-0X":
        if "." in num_str:
            return None

        result = _convert_hex(num_str)

        if result is None:
            return None

        return result * -1

    return _convert_decimal(num_str)


def _leap_year_check(year):
    """Check if a given year is a leap year.

    Helper function for my_datetime(). Leap years fall under these conditions:
    1. Divisible by 4, but not 100.
    2. Divisible by 400.
    Source: https://www.timeanddate.com/date/leapyear.html

    Args:
        year (int): Year to check, cannot be zero

    Returns:
        status (int): Flag for leap year
        num_days (int): Number of days in year
    """
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        status = 1
        num_days = 366
    else:
        status = 0
        num_days = 365
    return status, num_days


def my_datetime(num_sec):
    """Return date of num_sec seconds after epoch January 1, 1970.

    Take an integer num_sec that represents the number of seconds
    since January 1, 1970 ("epoch"), convert it to a date, and return
    a string with format MM-DD-YYYY.

    Args:
        num_sec (int): Seconds past January 1, 1970

    Returns:
        new_datetime (str): MM-DD-YYYY formatted date after num_sec from epoch
    """
    sec_in_day = 86400
    curr_year = 1970
    curr_month = 0

    leap_year_flag = 0

    month_length = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    year_length = 365

    # Convert seconds to whole days
    day_counter = num_sec // sec_in_day

    # Count up through years
    while True:
        # Check if curr_year is leap year
        (leap_year_flag, year_length) = _leap_year_check(curr_year)

        if day_counter < year_length:
            break

        day_counter -= year_length
        curr_year += 1

    (leap_year_flag, year_length) = _leap_year_check(curr_year)

    # Add extra day to February in leap years
    if leap_year_flag:
        month_length[1] = 29

    # Count up through months
    for days_in_month in month_length:
        if day_counter < days_in_month:
            break

        day_counter -= days_in_month
        curr_month += 1

    # Get values for output string
    month_output = curr_month + 1
    day_output = day_counter + 1

    new_datetime = f"{month_output:02d}-{day_output:02d}-{curr_year}"

    return new_datetime


def _reverse_endian(input_string):
    """Convert between big and little endianness of hexidecimal number.

    Helper function for conv_endian(). This takes a hexidecimal number as a
    string and returns a string in the opposite endianness (i.e. big endian
    string becomes small endian string).

    Args:
        input_string (str): String of bytes in hexidecimal

    Returns:
        reverse_string (str): String of opposite endianness
    """
    reverse_string = ""

    string_array = []
    reverse_array = []

    delimiter = input_string.count(" ")
    indices = delimiter + 1

    for i in range(0, indices):
        string_array.append([])

    index_counter = 0

    # Iterate through string
    for character in input_string:
        if character == " ":
            # Move to next index
            index_counter += 1
        else:
            # Append character to current index
            string_array[index_counter].append(character)

    # Create reversed array
    reverse_array = string_array[::-1]

    # Iterate through reversed array
    for index in reverse_array:
        for character in index:
            reverse_string += character
        reverse_string += " "

    return reverse_string.strip()


def _integer_to_binary(num_int):
    """Convert an integer to binary.

    Helper function for conv_endian().

    Args:
        num_int(int): Integer number

    Returns:
        num_bin(int): Binary number
    """
    num_bin = 0
    counter = 0

    while num_int != 0:
        rem = num_int % 2
        num_int = num_int // 2

        # Store each bit as a base ten digit so 5 becomes 101
        num_bin += rem * (10 ** counter)
        counter += 1

    return num_bin


def _convert_nibble(nibble):
    """Convert four binary digits into one hexadecimal digit.

    Helper function for conv_endian().

    Args:
        nibble (str): Four character long string of binary numbers

    Returns:
        str: Hexadecimal number represented as single character string
    """
    value = 0

    for bit in nibble:
        if bit == "1":
            value = value * 2 + 1
        else:
            value *= 2

    if value < 10:
        return chr(ord("0") + value)

    return chr(ord("A") + value - 10)


def _binary_to_hex(num_bin):
    """Convert a binary number to hexadecimal number as a string.

    Helper function for conv_endian().

    Args:
        num_bin (int): Binary number

    Returns:
        byte_string (str): Hexadecimal number represented as a string
    """
    bin_string = str(num_bin).replace(" ", "")

    remainder = len(bin_string) % 4

    if remainder != 0:
        bin_string = "0" * (4 - remainder) + bin_string

    hex_list = []

    for i in range(0, len(bin_string), 4):
        nibble = bin_string[i:i + 4]
        hex_list.append(_convert_nibble(nibble))

    if len(hex_list) % 2 != 0:
        hex_list.insert(0, "0")

    byte_string = ""

    for i in range(0, len(hex_list), 2):
        byte_string += hex_list[i]
        byte_string += hex_list[i + 1]
        byte_string += " "

    return byte_string


def conv_endian(num, endian='big'):
    """Convert an integer to hexadecimal number of big or little endianness.

    This converts an integer num to a hexadecimal number of endian
    type determined by the flag endian, and returns the converted number
    as a string. Each byte of the returned string is separated by a space and
    is two characters in length.

    Args:
        num(int): Integer number to be converted

    Returns:
        hex_string(str): Hexadecimal number represented as a string
    """
    negative_flag = 0

    # Return None for all endian values other than "big" or "little"
    if endian != "big" and endian != "little":
        return None

    # Handle negative values
    if num < 0:
        negative_flag = 1

    num = abs(num)

    if endian == "big":
        hex_string = _binary_to_hex(_integer_to_binary(num))

    if endian == "little":
        temp_string = _binary_to_hex(_integer_to_binary(num))
        hex_string = _reverse_endian(temp_string)

    # Remove leading and trailing zeroes
    hex_string = hex_string.strip()

    if negative_flag == 1:
        hex_string = '-' + hex_string

    return hex_string
