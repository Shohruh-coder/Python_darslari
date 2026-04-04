"""
Darsimizda asosiy ko'riladigan narsalar:
1. while o'zi nima va nimaga kerak.
2. while tanasini tushunib olish shart qachon va qanday beriladi
3. while ichida shartlar ishlatish if, else, elif
4. break, continue operatorlarini ishlatish
4. xatolar, cheksiz sikl yaratib qo'ymaslik
5. misollar orqali ko'rish
"""
#________________________________________
# son = 0
# while son<=5:
#     print(son)
#     son+=1
# son 5 dan kichik bolganga qadar ishlaydigan dastur
#________________________________________
# print("Kiritilgan sonni kvadratini hisoblaydigan dastur!!")
# savol = """Istalgan sonni kiriting
# dasturni to'xtatish uchun "exit" deb yozing: """
#
# qiymat = ""
# while qiymat != "exit":
#     qiymat = input(savol)
#     if qiymat != "exit":
#         print(float(qiymat)**2)
# print("Dastur tugadi!")
#_________________________________
# svetafor_ranglari = ["qizil", "yashil", "sariq"]
# while True:
#     rang = input("Svetafor rangini kiriting:")
#     if rang in svetafor_ranglari:
#         print("Rahmat to'g'ri keladi!")
#         break
#     else:
#         print("Bu xato rang")
#_________________________________________________


# import random
# tasodifiy_son = random.randint(1,10)
# while True:
#     son = int(input("Tasodifiy sonni kiriting: "))
#     if son == tasodifiy_son:
#         print("Tabriklaymiz siz sonni topdingiz!!!")
#         break
#     else:
#         print("Noto'g'ri qayta urinib ko'ring")


#misolga talabalar shart qo'shishsin sirli sondan kichikligini
# kattaligini, katta +, kichik bolsa - yozsin
#________________________________________________

# ismlar = []  #amaliy_mat
# while True:
#     ism = input("Do'stlaringiz ismlarini kiriting: ")  # Kursdoshlaringiz ismini kiriting
#     if ism == "stop":
#         print(f"Do'stlaringiz  {ismlar}, soni {len(ismlar)}")  #Guruhdoshlaringiz
#         break
#     else:
#         ismlar.append(ism.upper()) # guruhga talabalarni joylasin # amaliy_mat.append
#
#___________________________________________

# USD = 12209 #RUB
# while True:
#     som = input("Somni kiriting: ").lower()
#     if som == "exit":
#         break
#     else:
#         natija = float(som)
#         print(f"{natija/USD:.2f}")


# #________________________________
"""
Foydalanuvchidan yaxshi ko'rgan kitoblarini kiritishni so'rang. 
Foydalanuvchi stop so'zini yozishi bilan dasturni to'xtating
"""
# while True:
#     kitob = input("Sevimli kitoblaringizni kiriting: ")
#     if kitob == "stop":
#         break
#______________________________________

# savol = "Yoshingizni kiriting: "
#
# while True:
#     qiymat = input(savol)
#     if qiymat == 'exit' or qiymat == 'quit':
#         break
#     yosh = int(qiymat)
#
#     if yosh < 7:
#         narh = 2000
#     elif 7 <= yosh < 18:
#         narh = 3000
#     elif 18 <= yosh < 65:
#         narh = 10000
#     else:
#         narh = 0
#
#     if narh == 0:
#         print("Sizga chipta bepul")
#     else:
#         print(f"Chipta {narh} so'm")
#____________________________
# son = 0
# while son<5:
#     son += 1
#     natija = str(son)*son
#     print(natija)
#___________________________
# son=0
# balandlik=11
# while son<balandlik:
#     son+=1
#     print(f"{(" ")*(balandlik-son)}{"*"*(2*son-1)}")
#____________________



# 1-qism: Tepaga qarab kengayuvchi sonli piramida
# while son < n:
#     son += 1
#     boshliqlar = n - son
#     # Yulduzcha o'rniga sonni matnga aylantirib ko'paytiramiz
#     print(f"{' ' * boshliqlar}{("*") * (2 * son - 1)}")
#
# # 2-qism: Pastga qarab torayuvchi sonli piramida
# while son > 1:
#     son -= 1
#     boshliqlar = n - son
#     print(f"{' ' * boshliqlar}{"*" * (2 * son - 1)}")
#_____________________
# son = int(input("Son: "))
# summa = 0
#
# while son > 0:
#    oxirgi_raqam = son%10
#    summa += oxirgi_raqam
#    son = son//10
# print(f"raqamlar yig'indisi {summa}")


while True:
    yosh = (input("Yoshingiz kiriting: "))
    if yosh == "exit" and "quit" :
        break
    age = int(yosh)
    if age < 7:
        print("Chiprangizni narxi 2000")
    elif age >7 and age <18:
        print("Chiptangizni narxi 3000")
    elif age > 18 and age < 65:
        print("Chiptangizni narxi 10000")
    elif age > 65:
        print("Sizga chipta tekin")
    else:
        print("Dastur to'xtadi")
# input ichiga ham matn ham raqam kiritish dasturi



















