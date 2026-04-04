from datetime import datetime, date, timedelta

# Hozirgi vaqt
hozir = datetime.now()
# print(hozir)
print(f'Bugun: {hozir.strftime("%d-%m-%Y")}'   )
print(f'Soat: {hozir.strftime("%H:%M")}'       )
#
# # Yosh hisoblash
tug_yil = 2007
yosh = date.today().year - tug_yil
print(f'Yoshi: {yosh}')
#
# 30 kundan keyin
kelajak = date.today() + timedelta(days=30)
print(f'30 kundan keyin: {kelajak}')
