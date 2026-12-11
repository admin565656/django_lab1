# Ввод первого списка
n = int(input("Введите количество элементов первого списка: "))
spisok1 = list(map(int, input("Введите первый список: ").split()))

# Ввод второго списка
m = int(input("Введите количество элементов второго списка: "))
spisok2 = list(map(int, input("Введите второй список: ").split()))

rezultat = []

# Объединение списков без повторений
for element in spisok1 + spisok2:
    if element not in rezultat:
        rezultat.append(element)

# Вывод результата
print("Результат:", *rezultat)