import cv2 as cv

fbfg = cv.createBackgroundSubtractorMOG2(
    history=300,
    varThreshold=20,
    detectShadows=True
)

def detectar_movimento(frame):

    mask = fbfg.apply(frame)

    motion_value = mask.mean()

    movement = False

    if motion_value > 15:
        movement = True

    return mask, movement, motion_value