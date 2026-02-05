import sys
import pygame

pygame.init()

ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
def from_base62(s):
    num = 0
    base = len(ALPHABET)
    for c in s:
        if c not in ALPHABET:
            raise ValueError(f"Invalid character: {c}")
        num = num * base + ALPHABET.index(c)
    return num


def int_to_rgb_bytes(n):
    return n.to_bytes(3, 'big')

def bytes_to_rgb(data):
    return data[0], data[1], data[2]

def decode_color(encoded):
    num = from_base62(encoded)
    data = int_to_rgb_bytes(num)
    r, g, b = bytes_to_rgb(data)
    return (r, g, b)

def decode_header(num):
    pixel_size = num & 0xFF          # lowest 8 bits
    height     = (num >> 8) & 0xFFF  # next 12 bits
    width      = (num >> 20) & 0xFFF # top 12 bits
    return width, height, pixel_size

with open("Finished_V1(not_noxy).txt", "r") as f:
    raw = f.readline().strip()
    num = from_base62(raw)
    width, height, pixel_size = decode_header(num)


screen = pygame.display.set_mode((width, height))

class Pixel:
    def __init__(self, color, x = None, y = None, encoded_color = None):
        self.color = color
        self.x = x
        self.y = y
        self.surf = pygame.Surface((pixel_size, pixel_size))
        self.surf.fill(color)
        #self.rect = self.surf.get_rect(topleft=(x, y))

pixels = []

with open("Finished_V1(not_noxy).txt", "r") as f:
    lines = f.readlines()[1:]
    for line in lines:
        color_raw, all_cords = line.split(":")
        color = decode_color(color_raw)
        cord_parts = all_cords.strip().split("-")
        for pair in cord_parts:
            if not pair or "," not in pair:
                continue
            x_str, y_str = pair.split(",", 1)
            if not x_str or not y_str:
                continue
            x = from_base62(x_str)
            y = from_base62(y_str)
            pixels.append(Pixel(color, x, y))

for pixel in pixels:
    screen.blit(pixel.surf, (pixel.x, pixel.y))

pygame.display.flip()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    pygame.display.update()
    clock = pygame.time.Clock()

