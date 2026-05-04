import cv2
import numpy as np

def load_video(path):
    cap = cv2.VideoCapture(path)
    frames = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)

    cap.release()
    return frames


def rgb_to_yuv(frame):
    return cv2.cvtColor(frame, cv2.COLOR_BGR2YUV)


def yuv_to_rgb(frame):
    return cv2.cvtColor(frame, cv2.COLOR_YUV2BGR)