# === ВАРИАНТ ===
# ДЗ2 · вариант для: misaisy
# Журнал трат из общего чата — как есть. Каждая трата делится поровну
# между её участниками. Компания («все») — все люди из ALIASES.
LOG = """
Лёша — 3013, аквапарк, все кроме Василия, Ирины, Алексея и Лены
лена: фрукты 2522 ₽, на Лёшу, Ирину и Мишу
Михаил заплатил 3 480.00 ₽ за ужин, на всех
Ирина заплатила 3990₽ за парковку, на всех
Елена: фрукты 2522р, на Иру, Лёшу и Мишу
елена: кофе 4320 ₽, на Мишу и иру
елена заплатила 4 550.00 ₽ за пиццу, на всех
misha — 1727.50₽, бильярд, все кроме Лены, Васи, Ирины и Алексея
Михаил: продукты на рынке 303₽, на михаила, Татьяну, Алексея, Василия
"""

# Как человека могут написать в журнале (ключ — в нижнем регистре)
# → кто это на самом деле.
ALIASES = {
    "алексей": "Алексей", "лёша": "Алексей", "леша": "Алексей",
    "алексея": "Алексей", "лёшу": "Алексей", "лешу": "Алексей",
    "лёши": "Алексей", "леши": "Алексей", "lyosha": "Алексей",
    "василий": "Василий", "вася": "Василий", "василия": "Василий",
    "васю": "Василий", "васи": "Василий", "vasya": "Василий",
    "елена": "Елена", "лена": "Елена", "елену": "Елена", "лену": "Елена",
    "елены": "Елена", "лены": "Елена", "lena": "Елена",
    "ирина": "Ирина", "ира": "Ирина", "ирину": "Ирина", "иру": "Ирина",
    "ирины": "Ирина", "иры": "Ирина", "ira": "Ирина",
    "михаил": "Михаил", "миша": "Михаил", "михаила": "Михаил",
    "мишу": "Михаил", "миши": "Михаил", "misha": "Михаил",
    "татьяна": "Татьяна", "таня": "Татьяна", "татьяну": "Татьяна",
    "таню": "Татьяна", "татьяны": "Татьяна", "тани": "Татьяна",
    "tanya": "Татьяна",
}
# === КОНЕЦ ВАРИАНТА ===

lines = LOG.strip().lower().split("\n")
everyone = set(ALIASES.values())
repeat = set()
operations = []

for line in lines:
    # Кто платил
    words = line.replace(",", " ").split()
    sponsor = ALIASES[words[0].strip(":")]

    # Сколько платил в копейках
    num = ""
    for i in range(len(line)):
        if "0" <= line[i] <= "9":
            num += line[i]
        elif ("0" <= line[i-1] <= "9") and ((line[i] == " ") or (line[i] == ".")) and ("0" <= line[i+1] <= "9"):
            num += line[i]
    num = num.replace(" ", "")

    if "." in num:
        elements = num.split(".")
        low_money = int(elements[0]) * 100 + int((elements[1] + "00")[:2])
    else:
        low_money = int(num) * 100

    # За кого платили
    if "кроме" in words:
        excluded = set()
        # Погуглил про .index
        for word in words[words.index("кроме") + 1:]:
            if word in ALIASES:
                excluded.add(ALIASES[word])
        people = everyone - excluded
    elif "всех" in words:
        people = set(everyone)
    else:
        people = set()
        for word in words[1:]:
            if word in ALIASES:
                people.add(ALIASES[word])

    # Обработка повторений
    key = (sponsor, low_money, tuple(sorted(people)))
    if key in repeat:
        print(f"Повторная строка: {line}")
        continue
    repeat.add(key)
    operations.append((sponsor, low_money, sorted(people)))


# Баланс каждого
balance = {}
for name in everyone:
    balance[name]=0

for i in range(len(operations)):
    sponsor, low_money, people = operations[i]
    n = len(people)
    transfer = low_money // n
    remainder = low_money % n
    balance[sponsor] += low_money
    # ИИ помог с распределением копеек
    for j in range(n):
        owe = transfer
        if (j + i) % n < remainder:
            owe += 1
        balance[people[j]] -= owe

for name in sorted(balance):
    value = balance[name]
    if value < 0:
        sign = "-"
    else:
        sign = "+"
    print(f"{name}: {sign}{abs(value) // 100}.{abs(value) & 100:02d} руб.")


# Кто ни разу не платил и кто участвовал во всех тратах
sponsors = set()
all_transfers = set(everyone)

for sponsor, low_money, people in operations:
    sponsors.add(sponsor)
    all_transfers = all_transfers & set(people)

print(f"Ни разу не платили: {sorted(everyone - sponsors)}")
print(f"Участвовали во всех тратах: {sorted(all_transfers)}")


# Список переводов
debtors = []
resipients = []
for name in balance:
    if balance[name] < 0:
        debtors.append([name, -balance[name]])
    elif balance[name] > 0:
        resipients.append([name, balance[name]])

transfers = []
while debtors and resipients:
    debtors.sort()
    resipients.sort()
    debtor = debtors[-1]
    resipient = resipients[-1]
    pay = min(debtor[1], resipient[1])
    transfers.append((debtor[0], resipient[0], pay))
    debtor[1] -= pay
    resipient[1] -= pay
    if debtor[1] == 0:
        debtors.pop()
    if resipient[1] == 0:
        resipients.pop()

transfers.sort()
for who, whom, pay in transfers:
    print(f"{who} -> {whom}: {pay // 100}.{pay % 100:02d} руб.")


# Проверка
total = 0
for name in balance:
    total += balance[name]
print(f"Сумма балансов: {total}")
print(f"Переводов: {len(transfers)}, из максимум {len(everyone) - 1}")
