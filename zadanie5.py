# Ввод количества элементов
n = int(input("Введите количество элементов: "))

# Ввод списка чисел
spisok = list(map(int, input("Введите числа: ").split()))

if n == 0:
    maksimum = 0
else:
    dlina = 1
    maksimum = 1

    # Поиск неубывающего фрагмента
    for i in range(1, n):
        if spisok[i] >= spisok[i - 1]:
            dlina += 1
        else:
            dlina = 1

        if dlina > maksimum:
            maksimum = dlina

# Вывод результата
print("Максимальная длина:", maksimum)