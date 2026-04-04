#1-misol Foydalanuvchi ismi va yoshini
# so'rab, uning tug'ilgan yilini hisoblaydigan funksiya yozing.

def t_yil(name, age):
    ty = 2026-age
    return f"{name} ning tug'ilgan yili {ty}"

# print(t_yil("Shohruh", 28))
# print(t_yil("O'rolboy", 23))
# print(t_yil("Laylo", 20))
#_________________________________________

#2-misol Foydalanuvchidan son olib, uning kvadrati va
# kubini konsolga chiqaruvchi funksiya yozing

# def kv_kub(son):
#     natija = son**2
#     natija1 = son**3
#     return f"sonning kvadrat {natija}, sonning kubi {natija1}"
#
# print(kv_kub(12))
#___________________________________________
#3-misol Foydalanuvchidan son olib,
# son juft yoki toqligini konsolga chiqaruvchi funksiya yozing.

# def odd_even(num):
#     if num % 2 == 0:
#         return f"{num} Bu son juft son"
#     else:
#         return f"{num} Bu son toq son".
#
# print(odd_even(321))
#___________________________________________
#4-misol Foydalanuvchidan ikkita son olib, ulardan kattasini konsolga chiqaruvchi funksiya
# yozing. Agar sonlar teng bo'lsa "Sonlar teng" degan xabarni chiqaring.

# def max_num(a,b):
#     if a > b:
#         return f"{a} soni katta"
#     elif a == b:
#         return f"ikkala son teng"
#     else:
#         return f"{b} soni katta"
# print(max_num(12,10))
#______________________________________
# 5-misol Foydalanuvchidan x va y sonlarini olib x darajasida y ni
# konsolga chiqaruvchi funksiya yozing

def stepen(x,y):
    return x**y

# print(stepen(2,5))
#__________________________________________

#6-misol Yuqoridagi funksiyada y uchun 2 standart qiymatini bering.
# def stepen(x, y=2):
#     return x**y
#
# print(stepen(9))
#____________________________________________________
#7-misol Foydalanuvchidan son qabul qilib, sonni 2 dan 10 gacha bo'lgan sonlarga qoldiqsiz
# bo'linishini tekshiruvchi funksiya yozing. Natijalarni konsolga chiqaring.

def bolinish_alomatlari(son):

    # 1 dan 11 gacha (10 ham kiradi) aylanamiz
    for i in range(1, 11):
        if not son % i:
            print(f"{son} soni {i} ga qoldiqsiz bo'linadi")
#
# bolinish_alomatlari(60)
#_____________________________________
#if else ga oid misollar
def harorat_nazoratchisi(harorat):
    if harorat > 25:
        print("Konditsionerni yoq!")
    elif harorat < 18:
        print("Isitgichni yoq!")
    else:
        print("Harorat ideal")

# harorat_nazoratchisi(30)
# harorat_nazoratchisi(5)
# harorat_nazoratchisi(22)

def kredit_tekshir(oylik, yosh):
    if oylik >= 5000000 and yosh >= 18:
        print("Malumotlaringiz tasdiqlandi! Siz kredit olishingiz mumkin!")
    else:
        print("Kechirasiz siz kredit ola olmaysiz")
# kredit_tekshir(5500000, 19)
# kredit_tekshir(4500000, 17)

def otdi_otmadi(ball):
    if ball == 5:
        print("Tabriklaymiz sizning darajangiz A")
    elif ball == 4:
        print("Tabriklaymiz sizning darajangiz B")
    elif ball == 3:
        print("Tabriklaymiz sizning darajangiz C")
    elif ball == 2:
        print("Kechirasiz siz o'ta olmadingiz")
    else:
        print("noto'g'ri raqam")

# otdi_otmadi(5)
# otdi_otmadi(4)
# otdi_otmadi(3)
# otdi_otmadi(2)
# otdi_otmadi(6)

def parol_detect(parol):
    if len(parol) >= 8:
        print("Kuchli")
    else:
        print("Juda qisqa")

# parol_detect("parol125fs")
# parol_detect("asd2")

def bonus(sum):
    if sum >= 500000:
        chegirma = sum - (sum * 0.05)
        print(f"Sizga 10% lik chegirma bilan {chegirma}")
    else:
        print("Sizga chegirma yo'q")

# bonus(550000)
# bonus(250000)



def hisobla(dushanba, seshanba, chorshanba, payshanba, juma, shanba, yakshanba):
    harajatlar = [dushanba, seshanba, chorshanba, payshanba, juma, shanba, yakshanba]
    summa = 0
    for harajat in harajatlar:
        summa = summa + harajat
    print(f"Sizning haftalik harajatlaringiz {summa}" )

#hisobla(25,35,45,78,79,65,75)
def ism_kirit(ism1, ism2, ism3, ism4):
    ismlar = [ism1, ism2, ism3, ism4]

    for ism in ismlar:
        print(ism.title())
#ism_kirit("laylo", "ali", "vali", "begzod")

def meva_qidir(meva1):

    mevalar = ["olma", "behi", "uzum", "nok", "anor"]
    nat = ""
    for meva in mevalar:
        if meva == meva1:
            nat = "Bu meva omborda bor"
            break
        else:
            nat = "Bu meva yo'q"
    print(nat)

# meva_qidir("anjir")
# meva_qidir("olma")
def son_sarala(son1, son2, son3, son4):
    sonlar = [son1, son2, son3, son4]
    juft_sonlar = []
    for son in sonlar:
        if son % 2 == 0:
            juft_sonlar.append(son)
        else:
            print(f"Bu son juft emas {son}")
    print(juft_sonlar)

#son_sarala(4,5,6,7)

def premya(oylik1, oylik2, oylik3, oylik4):
    oyliklar = [oylik1, oylik2, oylik3, oylik4]
    for oylik in oyliklar:
        bonus = oylik + (oylik * 0.15)
        print(f"Sizning bonusingiz 15% bilan {bonus}")

#premya(1500000,250000,3500000,4000000)

def necha_yilda_ikki_baravar(pul, foiz):
    yil = 0
    limit = pul * 2  # Maqsadimiz — pulni 2 baravar qilish

    while pul < limit:
        pul += pul * (foiz / 100)  # Pulga foizini qo'shamiz
        yil += 1  # Har safar yilni sanaymiz

    return yil


# Tekshirib ko'ramiz:
# print(necha_yilda_ikki_baravar(1000, 10))  # Natija: 8

def full_energy(zaryad):
    while zaryad<100:
        zaryad = zaryad + 1
        print(f"{zaryad}% Quvvatlanmoqda...")
    return "Smartfon to'liq quvvatlandi (100%)"

# print(full_energy(95))



def avto_info(kompaniya,model,**malumotlar):
    """Avto haqidagi ma'lumotlarni lug'at ko'rinishida qaytaruvchi funksiya"""
    malumotlar['kompaniya']=kompaniya
    malumotlar['model']=model
    return malumotlar

# avto1 = avto_info("KIA", "KIA K5", rang='qora', yil=2025)
# avto2 = avto_info()
# avto3 =
# print(avto1)





def aylana(radius):
    Pi = 3.14
    D = 2*radius
    L = 2*Pi*radius
    S = Pi*radius*radius
    return D,L,S   #lug'at ko'rinishida ishlaymiz

# print(aylana(5))






def orta_arifmetik(*ballar):
    """Talabalar ballarini hisoblovchi funksiya"""
    yigindi = 0
    for ball in ballar:
        yigindi = (yigindi + ball)

#     return f"Kopburchak tomonlari yig'indisi {yigindi/len(ballar)}"
#
# print(orta_arifmetik(10,20,30,40))






















