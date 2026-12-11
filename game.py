import random

# Компьютер загадывает число
chislo = random.randint(1, 100)

print("Игра «Угадай число»")
print("Я загадал число от 1 до 100.")

while True:
    otvet = int(input("Введите число: "))

    if otvet < chislo:
        print("Загаданное число больше.")
    elif otvet > chislo:
        print("Загаданное число меньше.")
    else:
        print("Поздравляю! Вы угадали число!")
        break