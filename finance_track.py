#вводим исходные данные

totalsumm = float(input('Введите общую сумму денег: '))
while totalsumm < 0:
    print('Сумма должна быть больше 0')
    totalsumm = float(input('Введите общую сумму денег: ')) 
totalorders = int(input('Введите общее количество заказов: '))
while totalorders < 0:
    print('Количество заказов должно быть больше 0')
    totalorders = int(input('Введите общее количество заказов: '))
taxe = int(input('Введите процент налога, который необходимо рассчитать(0,если не нужно)'))
while taxe < 0:
    print('Процент налога должен быть больше 0')
    taxe = int(input('Введите процент налога, который необходимо рассчитать(0,если не нужно)'))
#тут указываем те суммы которые нужно отложить

taxe_rate = (totalsumm / 100) * taxe
if taxe == 0:
    print('Налог не требуется (ставка 0%)')

savings_names = []
savings_goals = []   
savings_amounts = [] 
count = int(input('Сколько копилок создаем? '))
while count <= 0:
    count = int(input('Введите положительное число: '))

for _ in range(count):
    savings_names.append(input('Введите название копилки:'))
    savings_goals.append(float(input('Введите ту сумму которую хотите накопить:')))
    savings_amounts.append(float(input('Введите сумму пополнения:')))


for i in range(count):
    percent = savings_amounts[i] / savings_goals[i] * 100
    filled = int(percent // 5)
    print('\nВаши копилки:')
    print(f'{savings_names[i]}: {savings_amounts[i]} / {savings_goals[i]} ({percent:.1f}%) {("#" * filled + "." * (20 - filled))}')

narashodi = float(input('Введите сумму для возможных трат: '))
while narashodi < 0:
    print('Сумма должна быть больше 0')
    narashodi = float(input('Введите сумму для возможных трат: '))

#дальше расчитываем то что мне нужно
order1 = totalsumm / totalorders
ostatoksumm = totalsumm - sum(savings_amounts) - narashodi - taxe_rate

#оставшую сумму я планирую распределять пополам на 2 счета

kolvoschetov = int(input('Введите количество оставшихся счетов на которые планируете откладывать: '))
while kolvoschetov <= 0:
    print('Количество счетов должно быть больше 0')
    kolvoschetov = int(input('Введите количество оставшихся счетов на которые планируете откладывать: '))
nakopleniya = ostatoksumm / kolvoschetov
print('Сумма для уплаты налога в вашем случае составит:', taxe_rate)
print('Сумма для накопления на каждом счете составит:', nakopleniya)
print('Средняя цена заказа:', order1)
