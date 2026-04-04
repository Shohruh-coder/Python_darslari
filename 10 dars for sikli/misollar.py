# pochtalar = ["user1@gmail.com", "user2yahoo.com", "user3@outlook.com"]
#
# for mail in pochtalar:
#     if "@" not in mail:
#         print(f'Notogri email {mail}')
# ___________________________________________________________
# 2 misol
#parol kuchini Tekshirish:

# ishonchli_parol = ["password123", "Qwerty!", "admin", "StrongPass1!", "nature_980901@!Aa"]
# raqam = [1,2,3,4,5,6,7,8,9]
# maxsus_belgi = "!,@,#,$,%,&"
# for parol in ishonchli_parol:
#     if len(parol) < 8:
#         print(f'{parol} Qisqa parol ')
#     elif parol in raqam and parol in maxsus_belgi:
#         print(f'{parol} Kuchsiz parol')
#     else:
#         print(f'{parol} Kuchli parol')
#_________________________________________________________
# #3 Ob havo
#
#
# harorat = [20, 22, 19, 24, 25, 23, 21]
#
# for gradus in harorat:
#     if gradus > 22:
#         print("Iliq kun")
#     else:
#         print("Salqin kun")
#__________________________________________
#4  Restoran buyurtmalari
#
#
# taomlar = ["osh", "shashlik", "manti", "lag'mon"]
# buyurtma = input("Nima buyurtma berasiz? ").lower()
# for taom in taomlar:
#     if taom == buyurtma:
#         print("Buyurtmangiz qabul qilindi")
#         break
# else:
#     print("Kechirasiz, bunday taom yo'q")
#_________________________________________________________
#5 anketa tahlili
#
# yosh = [16, 21, 17, 30, 25]
#
# for chegara in yosh:
#     if chegara <= 18:
#          print("Yosh chegarasi yetmagan")
#     else:
#      print("Hush kelibsiz")
#________________________________________________________
# #6
#
# xabarlar = ["Yangi habarlar", "Batareya past", "Yangilanish mavjud"]
# for habar in xabarlar:
#     if habar == "Batareya past":
#         print("Telefoningizni quvvatlang")
#     elif habar == "Yangilanish mavjud":
#         print("Wifi ni yoqing")
#     elif habar == "Yangi habarlar":
#         print("Telefoningizga habar keldi")
# else:
#     print("Hammasi joyida!!!")
#______________________________________________________________________________________
# #7 Fayllarni guruhlash
# fayllar = ["kitob.jpg", "kok_jiguli.mp3", "tabiat.jpg", "malohat.mp3", "iphone16.jpg"]
# music = []
# image = []
# for fail in fayllar:
#     if fail.endswith(".mp3") >= 0:
#         music.append(fail)
#     elif fail.endswith(".jpg") >= 0:
#         image.append(fail)
# print(image)
# print(music)
#
# 1. Sonlar yig'indisi ($1$ dan $n$ gacha)
# Eng oddiy va ko'p ishlatiladigan usul.
# Python
# n = int(input("n ni kiriting: "))
# summa = 0
# for i in range(1, n + 1):
#     summa += i  # Har bir sonni yig'indiga qo'shib boramiz
# print(f"1 dan {n} gacha yig'indi: {summa}")
# 2. Kvadratlar jadvali
# Sonlarni darajaga ko'tarishni o'rganish uchun.
# Python
# print("Son | Kvadrat")
# for i in range(1, 11):
#     kvadrat = i ** 2
#     print(f"{i:2}  | {kvadrat:3}")
# 3. Faktorialni hisoblash ($n!$)
# Ko'paytuvchi o'zgaruvchini (bu yerda f) har doim 1 dan boshlash kerak.
# Python
# n = int(input("Faktorial uchun son kiriting: "))
# f = 1
# for i in range(1, n + 1):
#     f *= i  # f = f * i
# print(f"{n}! = {f}")
# 4. Karra jadvali
# Foydalanuvchi kiritgan son uchun 1 dan 10 gacha ko'paytmani chiqaradi.
# Python
# k = int(input("Qaysi sonning karra jadvali kerak? "))
# for i in range(1, 11):
#     print(f"{k} x {i} = {k * i}")
# 5. Darajaga ko'tarish (Sikl yordamida)
# ** operatorisiz, sonni $n$ marta ko'paytirish orqali darajani hisoblash.
# Python
# a = 2 # asos
# n = 5 # daraja
# natija = 1
# for i in range(n):
#     natija *= a
# print(f"{a} ning {n}-darajasi: {natija}")
# 6. Toq sonlar yig'indisi
# range funksiyasining qadam (step) xususiyatidan foydalanamiz.
# Python
# summa = 0
# for i in range(1, 101, 2): # 1 dan boshlab 2 qadam bilan (1, 3, 5...)
#     summa += i
# print(f"1 dan 100 gacha toq sonlar yig'indisi: {summa}")
# 7. Arifmetik progressiya
# Berilgan hadlar sonigacha barcha hadlarni chiqarish.
# Python
# a1 = 2  # birinchi had
# d = 3   # ayirma
# n = 10  # hadlar soni
# for i in range(n):
#     an = a1 + i * d
#     print(f"{i+1}-had: {an}")
# 8. Bo'luvchilarni topish
# Sonning qaysi sonlarga qoldiqsiz bo'linishini if yordamida tekshiramiz.
# Python
# x = int(input("Son kiriting: "))
# print(f"{x} ning bo'luvchilari: ", end="")
# count = 0
# for i in range(1, x + 1):
#     if x % i == 0:
#         print(i, end=" ")
#         count += 1
# print(f"\nJami bo'luvchilar soni: {count}")
# 9. Murakkab foiz (Bank foydasi)
# Har bir yil oxirida foyda asosiy summaga qo'shilib boradi.
# Python
# p = 1000  # boshlang'ich pul (so'm)
# r = 0.15  # yillik 15% foyda
# t = 3     # 3 yil
# for yil in range(1, t + 1):
#     p += p * r  # Pulga foyda foizini qo'shish
#     print(f"{yil}-yil oxirida: {round(p, 2)} so'm")
# 10. Geometrik progressiya yig'indisi
# Python
# b1 = 2 # birinchi had
# q = 3  # maxraj
# n = 5  # hadlar soni
# s_n = 0
# current_b = b1
# for i in range(n):
#     s_n += current_b
#     current_b *= q # Keyingi hadni tayyorlash
# print(f"Dastlabki {n} ta had yig'indisi: {s_n}")
#
