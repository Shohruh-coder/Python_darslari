# import time
# import winsound  # Windows uchun
#
# soniya = int(input("Necha sekunddan keyin portlash bo'lsin? : "))
#
# while soniya > 0:
#     print(f"Qolgan vaqt: {soniya}")
#     winsound.Beep(1200, 150)  # har soniyada qisqa beep
#     time.sleep(1)
#     soniya -= 1
#
# # Portlash ovozi
# winsound.Beep(700, 700)
# winsound.Beep(1400, 400)
# # Boom audio faylini chalish (wav bo‘lishi kerak)
# winsound.PlaySound("boom.mp3", winsound.SND_FILENAME)
# print("BOOM! 💥")
#_________________________________
# jami_summa = 0
# mahsulot = ""
#
# print("Xaridlar savatchasiga xush kelibsiz! To'xtash uchun 'stop' deb yozing.")
#
# while True:
#     narx = input("Mahsulot narxini kiriting (yoki 'stop'): ")
#
#     if narx.lower() == 'stop':
#         break
#
#     jami_summa += int(narx)
#
# print(f"Xaridingiz uchun rahmat! Jami summa: {jami_summa} so'm.")
#___________________________________________
# pin_kod = "2026"
# imkoniyat = 3
#
# while imkoniyat > 0:
#     kiritilgan_pin = input(f"PIN-kodni kiriting (Imkoniyat: {imkoniyat}): ")
#
#     if kiritilgan_pin == pin_kod:
#         print("Xush kelibsiz! Marhamat, mablag'ni yechib oling.")
#         break  # To'g'ri topilsa, tsiklni darhol to'xtatamiz
#     else:
#         imkoniyat -= 1
#         print("PIN-kod xato!")
#
# if imkoniyat == 0:
#     print("Karta bloklandi. Bankka murojaat qiling.")
#________________________________
# import random
#
# sirli_son = random.randint(1, 100)
# taxmin = 0
#
# print("1 dan 100 gacha bo'lgan sonni toping!")
#
# while taxmin != sirli_son:
#     taxmin = int(input("Taxminingizni kiriting: "))
#
#     if taxmin < sirli_son:
#         print("Kattaroq son ayting...")
#     elif taxmin > sirli_son:
#         print("Kichikroq son ayting...")
#
# print(f"Tabriklaymiz! Siz {sirli_son} sonini topdingiz!")























