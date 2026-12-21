import sys
import numpy as np
import cv2

scales = ["$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
          "@#W$9876543210?!abc;:+=-,._ ",
          '@%#*+=-:. ',
          "█▓▒░ "]

for k in range(len(scales)):
    print(f"{k + 1}. [{scales[k]}]")
scale = scales[int(input("Choose a scale: ")) - 1][::-1]

N_COL = 100        # columnas de caracteres
CW, CH = 8, 16     # pixeles por caracter (ancho, alto)

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    sys.exit("Could not access the webcam")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w = frame.shape[:2]
    n_row = max(1, int(N_COL * (h / w) * 0.5))

    small = cv2.resize(frame, (N_COL, n_row), interpolation=cv2.INTER_AREA)
    lienzo = np.zeros((n_row * CH, N_COL * CW, 3), dtype=np.uint8)

    for j in range(n_row):
        for i in range(N_COL):
            b, g, r = small[j, i]                      # OpenCV usa BGR
            avg = 0.299 * r + 0.587 * g + 0.114 * b
            idx = int(avg / 255 * (len(scale) - 1))
            cv2.putText(lienzo, scale[idx], (i * CW, (j + 1) * CH - 3),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4,
                        (int(b), int(g), int(r)), 1)

    cv2.imshow("ASCII cam", lienzo)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()