from string_manager import *
from generators import *


# Робота з рядками
message = printer(input("Введіть стрінгу: "))
stringInfo(message)
print(stringToCapsList('smogtether'))

# Робота з генератором слів
for i in range(10):
    odd_even_queue()
