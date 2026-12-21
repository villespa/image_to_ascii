import sys
import numpy as np
from PIL import Image
import os
from rich.console import Console
import cv2

scales = ["$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
           "@#W$9876543210?!abc;:+=-,._ ", 
           '@%#*+=-:. ',
           "█▓▒░ "]

console = Console()

print("Available scales:")
for i in range(len(scales)):
    print(f"{i + 1}. [{scales[i]}]")
scale_choice = int(input("Choose a scale: "))
scale = scales[scale_choice - 1][::-1]

cap = cv2.VideoCapture(0)

sys.stdout.write("\033[?25l\033[2J")
while True:
    column, lines = os.get_terminal_size()

    
    # Check if the webcam was opened successfully
    if not cap.isOpened():
        print("Error: Could not access the webcam.")
    
    # Read the first frame to confirm capturing
    ret, frame = cap.read()
    
    if not ret:
        print("Error: Could not capture a frame.")
        break

    

    im = Image.fromarray(frame[:, :, ::-1])
    w, h = im.size

    n_col = column
    n_row = int(n_col * (h / w) * 0.5)


    wI = w/n_col
    hI = h /n_row

    small = np.array(im.resize((n_col, n_row), Image.Resampling.BOX))
    matrix = []
    for j in range(n_row):
        text = ""
        for i in range(n_col):
            r, g, b = small[j, i]
            avg = 0.299 * r + 0.587 * g + 0.114 * b
            idx = int(avg / 255 * (len(scale) - 1))
            text += f"\033[38;2;{r};{g};{b}m{scale[idx]}"
        matrix.append(text + "\033[0m")
    
    print("\033[?2026h\033[H" + "\n".join(matrix) + "\033[?2026l", end="", flush=True)


cap.release()