import cv2
import numpy as np
import os
from PIL import Image

folder_path = "out"

 # list of GIFs, each GIF = list of frames (as arrays)


VIDEO_PATH = "/home/shoarya/Downloads/512.gif"
OUTPUT_DIR = "output"
WIDTH = 64
HEIGHT = 64

os.makedirs(OUTPUT_DIR, exist_ok=True)

cap = cv2.VideoCapture(VIDEO_PATH)
frame_no = 0
gif_frames = []

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(gray, (WIDTH, HEIGHT), interpolation=cv2.INTER_AREA)

    _, bw = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)

    out_path = f"{OUTPUT_DIR}/frame_{frame_no:04d}.png"
    cv2.imwrite(out_path, bw)

    pil_frame = Image.fromarray(bw).convert("1")   # 1-bit PIL format
    gif_frames.append(pil_frame)

    frame_no += 1

cap.release()

# SAVE AS GIF
gif_frames[0].save(
    "output_bw.gif",
    save_all=True,
    append_images=gif_frames[1:],
    duration=50,   # milliseconds per frame (change speed)
    loop=0
)

print("DONE — PNG frames + 1-bit GIF created.")
