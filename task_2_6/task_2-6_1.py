ph = float(input("Введите значение pH: "))

if ph < 7:
    print(f"pH = {ph} — кислая среда")
elif ph == 7:
    print(f"pH = {ph} — нейтральная среда")
else:
    print(f"pH = {ph} — щелочная среда")