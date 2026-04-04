import random
def user_name():
    #ismni qabul qilib olish
    ism = input("Ismingizni kiriting: ").lower()

    #ismni teskari qilish
    teskari = ism[::-1]

    #tasodifiy son
    tasodifiy_son = random.randint(1,9)

    natija = f"Natija: {teskari}{tasodifiy_son}"
    return natija


#print(user_name())

#_________________________
# 2-topshiriq

def convert_add(*sonlar):
    return f"Sonlar yig'indisi {sum(int(i) for i in sonlar)}"

# natijani tekshirish
print(convert_add("1", "2", "3", "4"))