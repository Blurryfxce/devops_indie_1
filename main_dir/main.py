def printer(string):
    print(string)
    return string


def string_info(string):
    _capsCount: int = 0
    _lowerCount: int = 0

    for ch in string:
        if ch.isupper():
            _capsCount += 1
        else:
            _lowerCount += 1

    if _capsCount > 0 and _lowerCount == 0: print("All caps")
    elif _capsCount == 0 and _lowerCount > 0: print("All lower")
    elif _capsCount > 0 and _lowerCount > 0: print("Mixed")
    else: print("No letters")


message = printer(input("Введіть стрінгу: "))
string_info(message)
