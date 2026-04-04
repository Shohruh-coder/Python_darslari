class Shaxs:
    """Shaxslar haqida ma'lumot"""

    def __init__(self, ism, familiya, passport, tyil):
        self.ism = ism
        self.familiya = familiya
        self.passport = passport
        self.tyil = tyil

    def get_info(self):
        """Shaxs haqida ma'lumot"""
        info = f"{self.ism} {self.familiya}. "
        info += f"Passport:{self.passport}, {self.tyil}-yilda tug`ilgan"
        return info

    def get_age(self, yil):
        """Shaxsning yoshini qaytaruvchi metod"""
        return yil - self.tyil

inson = Shaxs("Hasan","Alimov","FB001122",1995)
# print(f"{inson.get_info()}. {inson.get_age(2021)} yoshda.")

class Talaba(Shaxs):
    """Talaba klassi"""
    def __init__(self, ism, familiya, passport, tyil):
        """Talabaning xususiyatlari"""

        super().__init__(ism, familiya, passport, tyil)
        self.fanlar = []

    def fanga_yozil(self, fan):
        if fan not in self.fanlar:
            self.fanlar.append(fan)
            fan.talabalar.append(self)
            fan.talabalar_soni += 1
    def __repr__(self):
        return f"Talaba: {self.ism} {self.familiya}"


class Fan():
    """Fan nomli klass"""

    def __init__(self, nomi):
        self.nomi = nomi
        self.talabalar_soni = 0
        self.talabalar = []

    def get_info(self):
        return f"Fan nomi: {self.nomi}, Talabalar: {self.talabalar_soni}, Ismlari: {self.talabalar}"

talaba1 = Talaba("Valijon","Aliyev","FA112299",2000)
talaba2 = Talaba("Alijon","Valiyev","AD112299",1999)

fan1 = Fan("Axborot texnologiyalar")
fan2 = Fan("Texnik tiz. AT")


print(talaba1.fanga_yozil(fan1))
print(talaba1)
















