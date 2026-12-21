import sys
import numpy as np
from PIL import Image, ImageOps, ImageEnhance
from rich.console import Console
from rich.text import Text

scales = ["$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
           "@#W$9876543210?!abc;:+=-,._ ", 
           '@%#*+=-:. ',
           "█▓▒░ "]

console = Console()


path = sys.argv[1]
rgb_on = sys.argv[2] == "1"

im = Image.open(path).convert("RGB" if rgb_on else "L")
if input("Invert image colors? (y/n): ").strip().lower() == "y":
    im = ImageOps.invert(im)

w, h = im.size

n_col = int(input("How many columns\n"))
if not 1 <= n_col <= w:
    raise ValueError(f"Columns must be between 1 and the image width ({w})")
n_row = int(n_col * (h / w) * 0.5)
if n_row == 0:
    n_row = 1

print("Available scales:")
for i in range(len(scales)):
    print(f"{i + 1}. [{scales[i]}]")

scale_choice = int(input("Choose a scale: "))
scale = scales[scale_choice - 1][::-1]
factor = float(input("Contrast increase factor\n"))
enhancer = ImageEnhance.Contrast(im)
im = enhancer.enhance(factor)

#im.show()


wI = w/n_col
hI = h /n_row


matrix = []
for j in range(n_row):
    text = Text()

    y1 = int(j * hI)
    y2 = int((j + 1) * hI)
    if j == n_row - 1:
        y2 = h

    for i in range(n_col):
        x1 = int(i*wI)
        x2 = int((i+1)*wI)
        if i == n_col-1:
            x2 = w

        box = (x1, y1, x2, y2)
        section = im.crop(box)
        arr = np.array(section)

        if rgb_on:
            avg_r, avg_g, avg_b = np.mean(arr, axis=(0, 1))
            avg = 0.299 * avg_r + 0.587 * avg_g + 0.114 * avg_b
            idx = int((avg / 255) * (len(scale) - 1))
            color = f"rgb({int(avg_r)},{int(avg_g)},{int(avg_b)})"
            text.append(scale[idx], style=color)
        else:
            avg = np.mean(arr)
            idx = int((avg / 255) * (len(scale) - 1))
            text.append(scale[idx])
            
    matrix.append(text)


for fila in matrix:
    console.print(fila)

if input("Save to file? (y/n): ") == 'y':
    name = input("name of the file: ")
    with open(name, 'w', encoding="utf-8") as f:
        console = Console(file=f)
        for fila in matrix:
            console.print(fila)

