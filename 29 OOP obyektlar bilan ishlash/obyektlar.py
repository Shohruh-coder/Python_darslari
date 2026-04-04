class Talaba:
    def __init__(self, ism, familiya, tyil):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil
        self.bosqich = 1

    def get_name(self):
        """Talabaning ismini qaytaradi"""
        return self.ism

    def get_familiya(self):
        """Talabaning Familiyasini qaytaradi"""
        return self.familiya

    def get_tyil(self):
        """Talabaning tug'ilgan yilini qaytaradi"""
        return self.tyil

    def get_bosqich(self):
        """Talabaning nechinchi bosqichda o'qishini qaytaradi"""
        return self.bosqich

    def get_info(self):
        """Barcha malumotlarni ekranga chiqaradi"""
        return f"{self.ism} {self.familiya} {self.bosqich} bosqich talabasi"

    def set_bosqich(self, yangi_bosqich):
        """Talabaning bosqishini yangilaydi"""
        self.bosqich = yangi_bosqich

    def get_full_name(self):
        return f"{self.ism} {self.familiya}"


talaba1 = Talaba("Alijon", "Valiyev", 1998)

# print(talaba1.set_bosqich(4))
# print(talaba1.get_info())

class Fan():
    """Fan nomli klass"""

    def __init__(self, nomi):
        self.nomi = nomi
        self.talabalar_soni = 0
        self.talabalar = []

    def add_student(self, talaba):
        """Fanga talabalar qo'shish"""
        self.talabalar.append(talaba)
        self.talabalar_soni += 1

    def get_name(self):
        """Fan nomi"""
        return self.nomi

    def get_students(self):
        """Fanga yozilgan talabalar haqida ma'lumot"""
        return [x.get_info() for x in self.talabalar]

    def get_students_num(self):
        """Fanga yozilgan talabalar soni"""
        return self.talabalar_soni

def see_methods(klass):
    return [method for method in dir(klass) if method.startswith("__") is False]

matem = Fan("Oliy matematika")
talaba2 = Talaba("Hasan", "Husanov", 2000)

# print(talaba1.ism)
# print(matem.add_student(talaba1))
# print(matem.talabalar_soni)
# talaba2 = Talaba("Hasan", "Husanov", 2000)
# print(matem.add_student(talaba2))
# print(matem.talabalar_soni)
# print(matem.talabalar[0].get_info())

AT = Fan("Dasturlash")
talaba3 = Talaba("Alijon", "Valiyev", 2000)
talaba4 = Talaba("Akrom", "Boriyev", 2001)
AT.add_student(talaba1)
AT.add_student(talaba2)
AT.add_student(talaba3)
AT.add_student(talaba4)
# print(AT.get_students())
# print(AT.talabalar_soni)
#
# print(see_methods(Fan))


#_____________________________________________________
class Avto:
    def __init__(self, model, rusumi, rang, karopka, narx):
        self.model = model
        self.rusumi = rusumi
        self.rang = rang
        self.karopka = karopka
        self.narx = narx
        self.kilometr = 0

    def get_model(self):
        return self.model

    def get_rusumi(self):
        return self.rusumi

    def get_rang(self):
        return self.rang

    def get_karopka(self):
        return self.karopka

    def get_narx(self):
        return self.narx

    def get_info(self):
        return f"{self.model}, {self.rusumi}, {self.rang}, {self.karopka}, {self.narx}"

    def update_km(self, km):
        self.kilometr = km

    def get_full(self):
        return self.model, self.rusumi

class Avtosalon:
    def __init__(self, salon_nomi, manzili, sotuvdagi_avtomobillar, qoshimcha_xizmatlar):
        self.salon_nomi = salon_nomi
        self.manzili = manzili
        self.sotuvdagi_avtomobillar = sotuvdagi_avtomobillar
        self.qoshimcha_xizmatlar = qoshimcha_xizmatlar
        self.avtomobillar = []
        self.avtomobillar_soni = 0

    def add_car(self, avto):
        self.avtomobillar.append(avto)
        self.avtomobillar_soni += 1


    def get_info(self):
        return f"{self.salon_nomi}, {self.manzili}, {self.sotuvdagi_avtomobillar}, {self.qoshimcha_xizmatlar}"

    def get_avto(self):
        return [car.get_full() for car in self.avtomobillar]

avto1 = Avto("Chevrolet", "Damas 2", "oq", "Mexanika", 96000000)
avto2 = Avto("Chery", "Chery 7 PRO", "Qora", "Avtomat", 300000000)

salon1 = Avtosalon("GM Auto", "Sirdaryo", 200, "Servis xizmatlari")
salon2 = Avtosalon("ADM Aster", "Jizzax", 200, "Servis xizmatlari")
print(avto1.get_info())
print(avto1.update_km(15000))
print(avto1.kilometr)

salon1.add_car(avto1)
salon1.add_car(avto2)

print(salon1.get_avto())
print("/_______________________________________/")
print(dir(Avto))
print(dir(Avtosalon))
print('/__________________________________________/')
print(see_methods(Avto))
print(see_methods(Avtosalon))
print('/__________________________________________/')
print(salon1.__dict__)
print(salon2.__dict__)
print('/__________________________________________/')
print(avto2.__dict__.values())
print(avto1.__dict__.keys())