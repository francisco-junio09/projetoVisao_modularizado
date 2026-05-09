import cv2 as cv

def analisar_brilho(frame):

    hsv = cv.cvtColor(
        frame,
        cv.COLOR_BGR2HSV
    )

    blur = cv.GaussianBlur(
        hsv,
        (5,5),
        0
    )

    h, s, v = cv.split(blur)

    shine = v.mean()

    return shine