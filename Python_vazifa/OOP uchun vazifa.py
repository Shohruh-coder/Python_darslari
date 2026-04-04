# 1-topshiriq
class Person:
    def __init__(self, first_name, last_name, age, email, day, month, year):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.day = day
        self.month = month
        self.year = year

    @property
    def birth_day(self):
        return self.day, self.month, self.year

    def get_info(self):
        return f"Ismi: {self.first_name}, Familiyasi: {self.last_name}, Yoshi: {self.age}, Tug'ilgan sanasi: {self.day}, Tug'ilgan oyi: {self.month}, Tug'ilgan yili:{self.year}"

    def reduce_to_single_digit(self, n):
        while n > 9:
            n = sum(int(d) for d in str(n))
        return n

    def get_life_path_number(self):
        d_sum = self.reduce_to_single_digit(self.day)
        m_sum = self.reduce_to_single_digit(self.month)
        y_sum = self.reduce_to_single_digit(self.year)
        total_sum = d_sum + m_sum + y_sum
        return self.reduce_to_single_digit(total_sum)

    def get_info_by_number(self, number):



person1 = Person("Shohruh", "Janboyev", 28, "pochta@gmail.com", 1, 9, 1998)
person2 = Person("Ali", "Valiyev", 29, "pochta@gmail.com", 29, 9, 1998)
# print(person1.get_info())
# print(person1.get_life_path_number())
# print(person2.get_life_path_number())

# ______________________________________________
# 2-topshiriq


