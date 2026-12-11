import random

# Компьютер загадывает число
chislo = random.randint(1, 100)
popitki = 0

print("Игра «Угадай число»")
print("Я загадал число от 1 до 100.")

while True:
    try:
        otvet = int(input("Введите число: "))

        # Проверка диапазона
        if otvet < 1 or otvet > 100:
            print("Введите число от 1 до 100.")
            continue

        popitki += 1

        if otvet < chislo:
            print("Загаданное число больше.")
        elif otvet > chislo:
            print("Загаданное число меньше.")
        else:
            print("Поздравляю! Вы угадали число!")
            print("Количество попыток:", popitki)
            break

    except ValueError:
        print("Ошибка! Необходимо ввести целое число.")