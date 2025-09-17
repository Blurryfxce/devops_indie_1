parityCounter: int = 0


def odd_even_queue():
    global parityCounter
    if parityCounter == 0: return
    if parityCounter % 2 == 0: print("Парне")
    else: print("Непарне")
    parityCounter += 1