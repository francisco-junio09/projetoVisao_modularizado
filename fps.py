import time

def calcular_fps(tempo_anterior):

    tempo_atual = time.time()

    diff = tempo_atual - tempo_anterior

    if diff > 0:
        fps = 1 / diff
    else:
        fps = 0

    return fps, tempo_atual