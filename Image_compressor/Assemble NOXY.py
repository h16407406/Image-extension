import pygame, base64, sys

pygame.init()

img = pygame.image.load('test_img.jpg')
width = img.get_width()
height = img.get_height()
screen = pygame.display.set_mode((width, height))

PIXEL_SIZE = 1
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

BASE64_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

def encode(pixel):
    r, g, b = pixel
    # Combine into bytes
    byte_data = bytes([r, g, b])
    # Standard base64, no padding
    encoded = base64.b64encode(byte_data).decode('ascii')
    if len(encoded) != 4:
        print(encoded)
    return encoded[:4]

def to_base62(n):
    if n == 0:
        return ALPHABET[0]
    parts = []
    base = len(ALPHABET)
    while n:
        n, r = divmod(n, base)
        parts.append(ALPHABET[r])
    return "".join(reversed(parts))

def sample_pixels():
    w, h, step = width, height, 1
    pixels = []
    for x in range(0, w, step):
        for y in range(0, h, step):
            r, g, b, *rest = img.get_at((x, y))
            color = (r, g, b)
            encoded_color = encode(color)
            pixels.append(encoded_color)
    return pixels

pixels = sample_pixels()

header_raw = (width, height, PIXEL_SIZE)
r,g,b = width, height, PIXEL_SIZE
value = (r << 20) | (g << 8) | b
header = to_base62(value)

with open("no_xy.txt", "w") as f:
    f.write(f"{header}\n")
    # First pixel
    last = pixels[0]
    count = 1
    f.write(last)

    for p in pixels[1:]:
        if p == last:
            count += 1
        else:
            if count > 1:
                to_base62(count)
                f.write(f"-{count},")
            f.write(p)
            last = p
            count = 1

    if count > 1:
        f.write(f"-{count}")

pygame.quit()
sys.exit()
