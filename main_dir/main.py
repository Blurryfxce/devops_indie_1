def printer(string):
    print(string)
    return string


def stringInfo(string):
    _capsCount: int = 0
    _lowerCount: int = 0

    for ch in string:
        if ch.isupper():
            _capsCount += 1
        else:
            _lowerCount += 1

    if _capsCount > 0 and _lowerCount == 0:
        print("All caps")
    elif _capsCount == 0 and _lowerCount > 0:
        print("All lower")
    elif _capsCount > 0 and _lowerCount > 0:
        print("Mixed")
    else:
        print("No letters")


message = printer(input("Введіть стрінгу: "))
stringInfo(message)


def stringToCapsList(string: str) -> list:
    caps_list = []
    for c in string:
        caps_list.append(c.capitalize())

    return caps_list


print(stringToCapsList('smogtether'))

parityCounter: int = 0


def odd_even_queue():
    global parityCounter
    if parityCounter == 0:
        return
    if parityCounter % 2 == 0:
        print("Парне")
    else:
        print("Непарне")
    parityCounter += 1


for i in range(10):
    odd_even_queue()
