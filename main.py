import cv2 as cv
import time
import logging

# =========================
# MODULOS
# =========================

from captura import iniciar_camera
from fps import calcular_fps
from movimento import detectar_movimento
from sensor import analisar_brilho
from decisao import analisar_estado
from fail import fail_safe
from overlay import desenhar_overlay

logging.basicConfig(level=logging.INFO)


video = iniciar_camera()

tempo_anterior = time.time()



while True:

    try:

       

        ret, frame = video.read()

        if not ret:

            raise RuntimeError(
                "Falha da camera"
            )

       
        frame = cv.resize(
            frame,
            (980, 690)
        )

       

        fps, tempo_anterior = calcular_fps(
            tempo_anterior
        )

       

        mask, movement, motion_value = detectar_movimento(
            frame
        )

       
        shine = analisar_brilho(frame)

       

        state = analisar_estado(
            shine,
            movement
        )

       

        mode = fail_safe(state)

       

        cor = (0,255,0)

        if mode == "SEGURO":

            cor = (0,0,255)

      

        desenhar_overlay(
            frame,
            fps,
            shine,
            state,
            mode,
            movement,
            motion_value,
            cor
        )


        cv.imshow(
            "Sistema Autonomo",
            frame
        )

        cv.imshow(
            "Mask Movimento",
            mask
        )

   

    except Exception as e:

        logging.exception(e)

        print("ERRO DETECTADO:")
        print(e)

 

    if cv.waitKey(1) == 27:

        break


video.release()

cv.destroyAllWindows()