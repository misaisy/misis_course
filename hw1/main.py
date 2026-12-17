# === ВАРИАНТ ===
# ДЗ1 · вариант для: misaisy
# Календарь вашей планеты. Годы считаются с нулевого.
#
# Високосность: год високосный, если делится на LEAP_A, кроме тех,
# что делятся на LEAP_B, но делящиеся на LEAP_C — снова високосные.
LEAP_A = 5
LEAP_B = 110
LEAP_C = 550

# Месяцы по порядку: (название, дней в обычный год, дней в високосный год).
# Пользователь вводит номер месяца, первый месяц — номер 1.
MONTHS = [
    ("Томуль", 22, 22),
    ("Нукопаль", 25, 25),
    ("Дазун", 35, 35),
    ("Вемарь", 35, 35),
    ("Ликузиль", 35, 37),
    ("жалогий", 31, 31),
    ("Кеполь", 25, 25),
    ("  Зололень", 22, 22),
    ("СРЕДНЕДИГИСОРЬ", 26, 26),
    ("Селотень", 35, 35),
    ("Карудена", 20, 20),
    ("Шапирь", 29, 29),
]

# Дни недели по порядку. Сколько названий — столько дней в неделе.
WEEKDAYS = [
    "Мупарник",
    "Содедник",
    "Мунинка",
    "Бажед",
    "Рорадник",
    "Лигинка",
    "Регица",
]

# Каким днём недели было 1-е число первого месяца года 0:
# индекс в списке WEEKDAYS (считая с нуля).
FIRST_WEEKDAY = 0

# Проверьте себя:
#   год 4950 — високосный, в нём 342 дня;
#   год 1210 — не високосный, в нём 340 дней;
#   1-е число месяца №11 в 2031 году — Содедник.
# === КОНЕЦ ВАРИАНТА ===

# Пользователь вводит год
year = int(input("Введите год: "))

# Проверка на високосность
if not (year % LEAP_C):
    leap_year = True
elif not (year % LEAP_B):
    leap_year = False
elif not (year % LEAP_A):
    leap_year = True
else:
    leap_year = False

# Количество дней в году
days_count = 0
if leap_year:
    for i in MONTHS:
        days_count += i[2]
    print(f"Год {year} - високосный, в нём {days_count} дня\n")
else:
    for i in MONTHS:
        days_count += i[1]
    print(f"Год {year} - не високосный, в нём {days_count} дней\n")

# Пользователь вводит месяц
month = int(input("Введите номер месяца: "))
while not (1 <= month <= len(MONTHS)):
    month = int(input(f"Такого месяца нет, выберите месяц с 1 по {len(MONTHS)}: "))

# Количество дней в прошедших годах
days = 0
for i in range(year):
    if not (i % LEAP_C):
        for i in MONTHS:
            days += i[2]
    elif not (i % LEAP_B):
        for i in MONTHS:
            days += i[1]
    elif not (i % LEAP_A):
        for i in MONTHS:
            days += i[2]
    else:
        for i in MONTHS:
            days += i[1]

# Добавляем количество дней в прошедших месяцах этого года
for i in range(month - 1):
    if leap_year:
        days += MONTHS[i][2]
    else:
        days += MONTHS[i][1]

# Какой день недели по счету
week_day = days % len(WEEKDAYS)

print(
    f"1-е число месяца №{month} в {year} году - {WEEKDAYS[week_day + FIRST_WEEKDAY]}.\n"
)

print(f"{MONTHS[month - 1][0].strip().lower().title():>18}\t{year}")
for i in range(len(WEEKDAYS)):
    print(f"{(WEEKDAYS[i][0] + WEEKDAYS[i][2]):>4}", end=" ")
print()
if leap_year:
    counter = 0
    month_days = MONTHS[month - 1][2]
    while counter < (week_day + FIRST_WEEKDAY):
        print(f"{' ':>4}", end=" ")
        counter += 1
    for i in range(1, month_days + 1):
        print(f"{i:>4}", end=" ")
        counter += 1
        if not (counter % 7):
            print("\n")
else:
    counter = 0
    month_days = MONTHS[month - 1][2]
    while counter < (week_day + FIRST_WEEKDAY):
        print(f"{' ':>4}", end=" ")
        counter += 1
    for i in range(1, month_days + 1):
        print(f"{i:>4}", end=" ")
        counter += 1
        if not (counter % 7):
            print("\n")
print()
