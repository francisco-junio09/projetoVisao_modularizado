def analisar_estado(
    shine,
    movement
):

    if shine > 230:

        state = "SATURADO"

    elif shine < 30 and movement:

        state = "RISCO"

    else:

        state = "NORMAL"

    return state