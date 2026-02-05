import pygame, sys, base64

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

def decode_header(num):
    pixel_size = num & 0xFF
    height     = (num >> 8) & 0xFFF
    width      = (num >> 20) & 0xFFF
    return width, height, pixel_size

with open("no_xy.txt", "r") as f:
    raw = f.readline().strip()
    num = from_base62(raw)
    width, height, pixel_size = decode_header(num)

screen = pygame.display.set_mode((width, height))




BASE64_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

def decode_color(encoded):
    if len(encoded) != 4:
        print(encoded)
        return (225, 255, 255)
    byte_data = base64.b64decode(encoded + '==')
    return tuple(byte_data)

class Pixel:
    def __init__(self, color, x, y):
        self.color = color
        self.x = x
        self.y = y
        self.surf = pygame.Surface((pixel_size, pixel_size))
        self.surf.fill(color)


def smart_split(line):
    full_colors = []
    i = 0
    L = len(line)

    while i < L:
        # read the 4-char base64 token
        token = line[i:i+4]
        i += 4

        # check for run
        if i < L and line[i] == "-":
            i += 1
            start = i
            # read decimal digits until non-digit
            while i < L and line[i].isdigit():
                i += 1
            count = int(line[start:i])
            full_colors.extend([decode_color(token)] * count)
            # skip optional comma if present
            if i < L and line[i] == ",":
                i += 1
        else:
            # single pixel
            full_colors.append(decode_color(token))
            # skip optional comma if present
            if i < L and line[i] == ",":
                i += 1

    return full_colors




pixels = []
with open("no_xy.txt", "r") as f:
    data = f.readlines()[1].strip()
    raw_parts = smart_split(data)
    full_colors = []
    for part in raw_parts:
        if "-" in part:
            parts = part.split("-")
            repetitions = int(parts[1])
            color = parts[0]
            for repetition in range(repetitions):
                full_colors.append(color)
            #if len(parts[1]) != 3:
             #   print(part[1])
        else:
            full_colors.append(part)
            #if len(part) != 3:
             #   print(part)
o = 0
for color in full_colors:
    y = o % height
    x = o // height
    if len(color) != 3:
        #print("shit, bad color", len(color), color)
        if len(color) == 2:
            r,g = color
            pixels.append(Pixel((r,g,200), x, y))
        if len(color) == 1:
            pixels.append(Pixel((200,200,200), x, y))
    else:
        pixels.append(Pixel(color, x, y))
    o += 1

for pixel in pixels:
    screen.blit(pixel.surf, (pixel.x, pixel.y))


pygame.display.flip()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    pygame.display.update()
    clock = pygame.time.Clock()


