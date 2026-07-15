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

kopilka1 = float(input('Введите сумму для накопления: '))
while kopilka1 < 0:
    print('Сумма должна быть больше 0')
    kopilka1 = float(input('Введите сумму для накопления: '))
kopilka2 = float(input('Введите сумму для накопления: '))
while kopilka2 < 0:
    print('Сумма должна быть больше 0')
    kopilka2 = float(input('Введите сумму для накопления: '))
kopilka3 = float(input('Введите сумму для накопления: '))
while kopilka3 < 0:
    print('Сумма должна быть больше 0')
    kopilka3 = float(input('Введите сумму для накопления: '))
narashodi = float(input('Введите сумму для возможных трат: '))
while narashodi < 0:
    print('Сумма должна быть больше 0')
    narashodi = float(input('Введите сумму для возможных трат: '))

#дальше расчитываем то что мне нужно
order1 = totalsumm / totalorders
ostatoksumm = totalsumm - kopilka1 - kopilka2 - kopilka3 - narashodi - taxe_rate

#оставшую сумму я планирую распределять пополам на 2 счета

kolvoschetov = int(input('Введите количество оставшихся счетов на которые планируете откладывать: '))
while kolvoschetov < 0:
    print('Количество счетов должно быть больше 0')
    kolvoschetov = int(input('Введите количество оставшихся счетов на которые планируете откладывать: '))
nakopleniya = ostatoksumm / kolvoschetov
print('Сумма для уплаты налога в вашем случае составит:', taxe_rate)
print('Сумма для накопления на каждом счете составит:', nakopleniya)
print('Средняя цена заказа:', order1)
