
def guest(ismi, familiyasi, t_yili, t_joyi, email=None, telefon=None):
     while True:
         mehmon = {
            'ismi': ismi,
            'familiyasi': familiyasi,
            't_yili': t_yili,
            't_joyi': t_joyi,
            'email': email,
            'telefon': telefon
            }
         return mehmon
mehmonlar = []

# while True:
#     print('Mehmon malumotlarini kiriting!')
#     ismi = input('Ismi: ')
#     familiyasi = input('Familiyasi: ')
#     t_yili = input('Tugilgan yili: ')
#     t_joyi = input('Tugilgan joyi: ')
#     email = input('Email: ')
#     telefon = input('Telefon: ')

    # mehmonlar.append(guest(ismi, familiyasi, t_yili, t_joyi, email, telefon))
    #
    # yana = input('Yana mehmon qoshasizmi (ha/yoq): ')
    # if yana.lower() != 'ha':
    #     break
# print("\nKiritilgan mehmonlar:")
# for mehmon in mehmonlar:
#     print(mehmon['ismi'], mehmon['familiyasi'])

# __________________________________

def sum_abc(a,b,c):
    return max(a,b,c)

# print(sum_abc(78,98,78))
# ___________________________________
# L=2piR, D=2R, S=piR^2
def aylana(radius):
    Pi = 3.14
    natija = {
        "Radius": radius,
        "Diametr": 2*radius,
        "Perimetr": 2*Pi*radius,
        "Yuzi": Pi*(radius**2),
    }
    return natija

# r = float(input("Aylana radiusini kiriting: "))
# malumotlar = aylana(r)
# print(malumotlar)

#__________________________
#bironta songa bo'linmasin o'zi shundog'am 1 ga va o'ziga bo'linadi
def tub_son_top(a,b):
    tub_sonlar = []

    for son in range(a,b+1):
        if son < 2:
            continue

        holat = True

        for i in range(2, son):
            if son % i == 0:
                holat = False
                break

        if holat:
            tub_sonlar.append(son)

    return tub_sonlar


# print(tub_son_top(10,20))


def fibonachi(son):
    a,b = 0,1
    for _ in range(son):
        print(a, end=" ")
        a,b = b,a+b

fibonachi(10)







