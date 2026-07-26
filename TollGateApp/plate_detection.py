import re

import cv2
import numpy as np
import pytesseract

# Update this path if Tesseract is installed somewhere else.
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD


def number_plate_detection(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Horizontal Sobel edge detection
    edges = cv2.Sobel(
        blurred,
        cv2.CV_8U,
        1,
        0,
        ksize=3,
    )

    _, threshold = cv2.threshold(
        edges,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU,
    )

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (17, 3),
    )

    morph = cv2.morphologyEx(
        threshold,
        cv2.MORPH_CLOSE,
        kernel,
    )

    contours, _ = cv2.findContours(
        morph,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )

    # Largest plausible plate candidates first.
    candidates = []
    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)

        if h == 0:
            continue

        ratio = w / h
        area = w * h

        if 2.5 <= ratio <= 6.5 and area >= 500:
            candidates.append((area, x, y, w, h))

    candidates.sort(reverse=True)

    for _, x, y, w, h in candidates:
        plate = image[y:y + h, x:x + w]

        plate_gray = cv2.cvtColor(
            plate,
            cv2.COLOR_BGR2GRAY,
        )

        plate_gray = cv2.resize(
            plate_gray,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC,
        )

        _, plate_binary = cv2.threshold(
            plate_gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU,
        )

        text = pytesseract.image_to_string(
            plate_binary,
            config="--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
        )

        text = re.sub(r"[^A-Za-z0-9]", "", text).upper()

        if text:
            return text

    return None
