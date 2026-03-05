print(format(int("F8", 16), '08b'))

temp_key = "17b406ade69b8b628d9ab833d9dac700d01f08b8735be1342e35d48573814069"

"6964ceaf9d972fe556a5f3267bb8030cba68fb4c2f6db9b621d3fa293478255f"

def gf_mul(a, b):
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi_bit = a & 0x80
        a <<= 1
        if hi_bit:
            a ^= 0x11B
        a &= 0xFF
        b >>= 1
    return p


def generate_table(multiplier):
    table = {}
    for i in range(256):
        result = gf_mul(i, multiplier)
        table[f"{i:02X}"] = f"{result:02X}"
    return table


mul2  = generate_table(2)
mul3  = generate_table(3)
mul9  = generate_table(9)
mul11 = generate_table(11)
mul13 = generate_table(13)
mul14 = generate_table(14)

tables = {
    "02": mul2,
    "03": mul3,
    "09": mul9,
    "0B": mul11,
    "0D": mul13,
    "0E": mul14
}

print(mul14)