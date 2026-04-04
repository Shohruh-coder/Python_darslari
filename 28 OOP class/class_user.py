class User:
    def __init__(self, full_name, user_name, email, password):
        self.full_name = full_name
        self.user_name = user_name
        self.email = email
        self.password = password

    def get_info(self):
        return self.full_name, self.user_name, self.email, self.password

    def show_username(self):
        return self.user_name

    def show_email(self):
        return self.email

    def show_password(self):
        return self.password



user1 = User("Janboyev Shohruh","nature980901", "nature980901@gmail.com","nature_980901@!Aa")
#
# print(user1.get_info())
# print(user1.show_username())
# print(user1.show_email())
# print(user1.show_password())
#_______________________________
#qo'shimcha misollar

class Product:
    def  __init__(self, product_name, category, price, qoldiq):
        self.product_name = product_name
        self.category = category
        self.price = price
        self.qoldiq = qoldiq

    def chegirma_hisobla(self, foiz):
        chegirma = self.price - (self.price * (foiz/100))
        self.price = chegirma
        return f"{self.product_name}ga {foiz}% chegirma bilan {self.price} boldi"

    def get_status(self):
        if self.qoldiq == 0:
            return f"Tugadi"
        else:
            return f"Sotuvda {self.qoldiq} ta bor"

    def show_details(self):
        return f"Mahsulot nomi: {self.product_name}. Kategoriyasi: {self.category}. Narxi: {self.price}. Yana shu mahsulotdan bizda {self.qoldiq} ta bor"

product1 = Product("Telefon", "Iphone", 1500, 200)
product2 = Product("HP Victus", "Noutbook", 850, 40)
product3 = Product("Planshet", "iPad", 300, 200)

# # print(product1.chegirma_hisobla(15))
# print(product1.get_status())
# print(product1.show_details())
#______________________________________
class Cars:
    def __init__(self, brand, model, age, probeg, price):
        self.brand = brand
        self.model = model
        self.age = age
        self.probeg = probeg
        self.price = price

    def get_age(self, year):
        yoshi = year - self.age
        return f"Mashinaning ishlab chiqarilganiga {yoshi} yil bolgan"

    def update_km(self, yangi_km):
        if yangi_km < self.probeg:
            return "Yangi km eskisidan kichik bolmasin"
        else:
            self.probeg = yangi_km
            return f"Mashinaning yangi probegi {self.probeg}"

    def full_desciption(self):
        return f"Mashina brendi: {self.brand}, Modeli: {self.model}, Ishlab chiqaqilgan yili: {self.age}, Yurgan masofasi: {self.probeg}, Narxi: {self.price}"

car1 = Cars("Chevrolet", "Gentra", 2023, 30000, 14000)
car2 = Cars("Nexi 2", "Chevrolet", 2016, 150000, 6500)
car3 = Cars("Malibu2", "Chevrolet", 2021, 150000, 20000)

# print(car1.get_age(2026))
# print(car1.update_km(50000))
# print(car1.full_desciption())
#_____________________________________
class BankAccount:
    def __init__(self, username, user_ID, user_balance):
        self.username = username
        self.user_ID = user_ID
        self.user_balance = user_balance

    def deposit(self, amount):
        self.user_balance += amount
        return f"Siz hisobingizga {amount} qo'shdingiz hozirgi balansingiz {self.user_balance}"

    def withdraw(self, amount):
        if amount > self.user_balance:
            return f"Balansingizda {amount} yo'q"
        else:
            self.user_balance -= amount
            return f"Siz hisobingizdan {amount} yechdingiz hozirgi balansingiz {self.user_balance}"

    def check_balance(self):
        return f"Sizning hisobingizda hozirda {self.user_balance} bor"


Client1 = BankAccount("Shohruh", "980901A", 100000)
Client2 = BankAccount("Laylo", "20060530A", 15000)
Client3 = BankAccount("Orolboy", "20030531A", 25000)
#
# print(Client1.deposit(20000))
# print(Client1.withdraw(10000))
# print(Client1.check_balance())
#____________________________________________
class Course:
    def __init__(self, course_name, teacher_name, davomiylik, number_students):
        self.course_name = course_name
        self.teacher_name = teacher_name
        self.davomiylik = davomiylik
        self.number_students = number_students

    def enrol_students(self, num):
        self.number_students += num
        return f"Siz guruhga {num} ta talaba qo'shdingiz, Hozirda guruhda talabalar soni {self.number_students} ta"

    def is_intensive(self):
        if self.davomiylik < 4:
            return "Bu kurs Intensive"
        else:
            return "Bu kurs Standart"

    def get_sillabus(self):
        return f"Bu kurs nomi {self.course_name}, O'qituvchining ismi: {self.teacher_name}"

Course1 = Course("Dasturlash", "Janboyev Shohruh", 20, 25)
Course2 = Course("MT va Algo", "Mirjalol O'raboyev", 20, 25)
Course3 = Course("AT", "Diyor O'ng'arov", 20, 25)

# print(Course1.enrol_students(3))
# print(Course1.is_intensive())
# print(Course1.get_sillabus())
#_______________________________________
class Book:
    def __init__(self, name, author_name, janr, number_pages, boy_yoq):
        self.name = name
        self.author_name = author_name
        self.janr = janr
        self.number_pages = number_pages
        self.boy_yoq = boy_yoq

    def take_book(self):
        return False

    def return_book(self):
        return True

    def reading_time(self):
        self.number_pages = (self.number_pages * 2)/60
        return f"Bu kitobni o'qishga {self.number_pages:2f} soat ketadi"

Book1 = Book("Muqaddima","Ibn Xaldun", "Siyosiy", 250, 20)
Book2 = Book("O'tkan kunlar", "Abdulla Qodiriy", "Badiiy", 200, 30)
Book3 = Book("Sariq devni minib", "Xudoyberdi To'xtaboyev", "Sarguzasht", 220, 50)

# print(Book1.take_book())
# print(Book1.return_book())
# print(Book1.reading_time())

products = [product1, product2, product3]

# for product in products:
#     print(product.chegirma_hisobla(10))

print(Book1.author_name)


