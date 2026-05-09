import cv2 as cv

def desenhar_overlay(
    frame,
    fps,
    shine,
    state,
    mode,
    movement,
    motion_value,
    cor
):
    texto1 = f"FPS: {fps:.2f}"

    texto2 = f"Brilho: {shine:.2f}"

    texto3 = f"Estado: {state}"

    texto4 = f"Modo: {mode}"

    cv.putText(
        frame,
        texto1,
        (20,40),
        cv.FONT_HERSHEY_COMPLEX,
        1,
        cor,
        2
    )

    cv.putText(
        frame,
        texto2,
        (20,80),
        cv.FONT_HERSHEY_COMPLEX,
        1,
        cor,
        2
    )

    cv.putText(
        frame,
        texto3,
        (20,120),
        cv.FONT_HERSHEY_COMPLEX,
        1,
        cor,
        2
    )

    cv.putText(
        frame,
        texto4,
        (20,160),
        cv.FONT_HERSHEY_COMPLEX,
        1,
        cor,
        2
    )