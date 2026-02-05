import sys
import pygame

pygame.init()

img = pygame.image.load('test_img2.jpg')
width = img.get_width()
height = img.get_height()
screen = pygame.display.set_mode((width, height))

PIXEL_SIZE = 1
class Pixel:
    def __init__(self, color, x = None, y = None, encoded_color = None):
        self.color = (color[0], color[1], color[2])
        self.x = x
        self.y = y
        self.encoded_color = encoded_color

ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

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
            pixels.append(Pixel(color, x=x, y=y))
    return pixels

pixels = sample_pixels()
#pixels_src_sorted = sorted(pixels, key=lambda p: (p.grayscale[0], p.x, p.y), reverse=True)

def encode(pixel):
    r,g,b = pixel.color[0], pixel.color[1], pixel.color[2]
    value = (r << 16) | (g << 8) | b
    encoded_color = to_base62(value)
    return encoded_color

colors = {}

for pixel in pixels:
    pixel.encoded_color = encode(pixel)
    pos = (pixel.x, pixel.y)

    if pixel.encoded_color not in colors:
        colors[pixel.encoded_color] = [pos]   # new list
    else:
        colors[pixel.encoded_color].append(pos)

header_raw = (width, height, PIXEL_SIZE)
r,g,b = width, height, PIXEL_SIZE
value = (r << 20) | (g << 8) | b
header = to_base62(value)
with open("Finished_V1(not_noxy).txt", "w") as f:
    f.write(f"{header}\n")
    for key, coords in colors.items():
        f.write(f"{key}:")
        i = 1
        for x, y in coords:
            f.write(f"{to_base62(x)},{to_base62(y)}")
            if not i >= len(coords):
                f.write("-")
            i += 1
        f.write("\n")


pygame.quit()
sys.exit()
