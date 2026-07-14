#вводим исходные данные

totalsumm = float(input('Введите общую сумму денег: '))
totalorders = float(input('Введите общее количество заказов: '))
taxe = int(input('Введите процент налога, который необходимо рассчитать(0,если не нужно)'))
#тут указываем те суммы которые нужно отложить

taxe_rate = (totalsumm / 100) * taxe
if taxe == 0:
    print('Налог не требуется (ставка 0%)')

kopilka1 = float(input('Введите сумму для накопления: '))
kopilka2 = float(input('Введите сумму для накопления: '))
kopilka3 = float(input('Введите сумму для накопления: '))
narashodi = float(input('Введите сумму для возможных трат: '))

#дальше расчитываем то что мне нужно
order1 = totalsumm / totalorders
ostatoksumm = totalsumm - kopilka1 - kopilka2 - kopilka3 - narashodi - taxe_rate

#оставшую сумму я планирую распределять пополам на 2 счета

kolvoschetov = int(input('Введите количество оставшихся счетов на которые планируете откладывать: '))
nakopleniya = ostatoksumm / kolvoschetov
print('Сумма для уплаты налога в вашем случае составит:', taxe_rate)
print('Сумма для накопления на каждом счете составит:', nakopleniya)
print('Средняя цена заказа:', order1)
