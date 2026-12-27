import random


class Cipher:
    def __init__(self, a, b):
        self.__a = a
        self.__b = b

    def __calculate(self):
        op = random.choice(["+", "-", "*"])
        if op == "+":
            return self.__a + self.__b
        if op == "-":
            return self.__a - self.__b
        return self.__a * self.__b

    def __str__(self):
        return str(self.__calculate())


# Проверка
x = Cipher(10, 5)
print(x)
