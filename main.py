"""
Convert a message to a barcode visible in the calendar app.
"""
from datetime import datetime, timedelta
import sys

start_code_b = "11010010000"
stop_code = "1100011101011"

# ASCII to barcode
codes = [
    "11011001100",
    "11001101100",
    "11001100110",
    "10010011000",
    "10010001100",
    "10001001100",
    "10011001000",
    "10011000100",
    "10001100100",
    "11001001000",
    "11001000100",
    "11000100100",
    "10110011100",
    "10011011100",
    "10011001110",
    "10111001100",
    "10011101100",
    "10011100110",
    "11001110010",
    "11001011100",
    "11001001110",
    "11011100100",
    "11001110100",
    "11101101110",
    "11101001100",
    "11100101100",
    "11100100110",
    "11101100100",
    "11100110100",
    "11100110010",
    "11011011000",
    "11011000110",
    "11000110110",
    "10100011000",
    "10001011000",
    "10001000110",
    "10110001000",
    "10001101000",
    "10001100010",
    "11010001000",
    "11000101000",
    "11000100010",
    "10110111000",
    "10110001110",
    "10001101110",
    "10111011000",
    "10111000110",
    "10001110110",
    "11101110110",
    "11010001110",
    "11000101110",
    "11011101000",
    "11011100010",
    "11011101110",
    "11101011000",
    "11101000110",
    "11100010110",
    "11101101000",
    "11101100010",
    "11100011010",
    "11101111010",
    "11001000010",
    "11110001010",
    "10100110000",
    "10100001100",
    "10010110000",
    "10010000110",
    "10000101100",
    "10000100110",
    "10110010000",
    "10110000100",
    "10011010000",
    "10011000010",
    "10000110100",
    "10000110010",
    "11000010010",
    "11001010000",
    "11110111010",
    "11000010100",
    "10001111010",
    "10100111100",
    "10010111100",
    "10010011110",
    "10111100100",
    "10011110100",
    "10011110010",
    "11110100100",
    "11110010100",
    "11110010010",
    "11011011110",
    "11011110110",
    "11110110110",
    "10101111000",
    "10100011110",
    "10001011110",
    "10111101000",
    "10111100010",
    "11110101000",
    "11110100010",
    "10111011110",
    "10111101110",
    "11101011110",
    "11110101110",
]


def chr_to_code(c):
    return codes[ord(c) - ord(" ")]


def code_to_width(code):
    width = 0
    last_bit = code[0]
    data = []
    for bit in code:
        if bit != last_bit:
            data.append((last_bit, width))
            last_bit = bit
            width = 0
        width += 1
    data.append((last_bit, width))
    return data


msg = sys.argv[1] if len(sys.argv) > 1 else "Hi"
day = int(sys.argv[2]) if len(sys.argv) > 2 else 0

checksum = 104
checksum_position = 1
time = datetime.now().replace(hour=1, minute=0, second=0, microsecond=0)

time += timedelta(days=day)


def checksum_add(value):
    global checksum
    global checksum_position
    checksum = (checksum + value * checksum_position) % 103
    checksum_position += 1


def code_to_ics(name, code):
    global time
    print(code, file=sys.stderr)
    for bit, width in code_to_width(code):
        time_start = time
        time += timedelta(minutes=15 * width)
        time_end = time
        print(bit, width, file=sys.stderr)
        if bit == "1":
            print("BEGIN:VEVENT")
            print(f"SUMMARY:")
            print(f"DTSTART:{time_start.strftime('%Y%m%dT%H%M%S')}")
            print(f"DTEND:{time_end.strftime('%Y%m%dT%H%M%S')}")
            print("END:VEVENT")


# Save to .ics file
print("BEGIN:VCALENDAR\nVERSION:2.0\nPRODID:-//TextToCode//EN")
code_to_ics("start", start_code_b)
for c in msg:
    checksum_add(ord(c) - ord(" "))
    code_to_ics(c, chr_to_code(c))
code_to_ics("checksum", codes[checksum])
code_to_ics("stop", stop_code)
print("END:VCALENDAR")
