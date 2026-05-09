def fail_safe(state):

    if state != "NORMAL":

        mode = "SEGURO"

    else:

        mode = "NORMAL"

    return mode