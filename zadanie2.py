# Функция форматирования ФИО
def format_name(last, first, middle=None):
    if middle is not None:
        return last + " " + first[0] + "." + middle[0] + "."
    else:
        return last + " " + first

# Ввод количества записей
m = int(input("Введите количество записей: "))

rezultaty = []

# Ввод и обработка ФИО
for i in range(m):
    fio = input("Введите ФИО: ").split()
    rezultaty.append(format_name(*fio))

# Вывод результатов
print("Результат форматирования:")

for rezultat in rezultaty:
    print(rezultat)