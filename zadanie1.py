# Ввод количества элементов
n = int(input("Введите количество элементов: "))

# Ввод последовательности значений
znacheniya = input("Введите значения: ").split()

summa = 0

# Обработка элементов
for element in znacheniya:
    if element == "True":
        summa += 1
    elif element == "False":
        summa += 0
    else:
        summa += float(element)

# Вычисление среднего значения
srednee = summa / n

print("Сумма:", summa)
print("Среднее:", format(srednee, ".6f"))