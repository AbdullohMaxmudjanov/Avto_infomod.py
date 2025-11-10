# # 1-funksiya
# def qoshish(a, b):
#     return a + b
# # 2-funksiya
# def kopaytirish(a, b):
#     return a * b
# # 3-funksiya
# def bulish(a, b):
#     return a / b
# # 4-funksiya
# def ayirish(a, b):
#     return a - b

import random

# Topishmoqlarni saqlash uchun lug‘at
topishmoqlar = {
    "O'zi uzun, uchi qizil, yoqilmasa, chizilmas." : "qalam",
    "Oyoq yo'q, yuradi, qanot yo'q, uchadi." : "shamol",
    "Uy ichida gullaydi, bog' ichida gullamaydi." : "chiroq"
}

def topishmoq_qushish(savol, javob):
    """Yangi topishmoq qo‘shish funksiyasi."""
    topishmoqlar[savol] = javob.lower()
    print("Yangi topishmoq qo‘shildi!")

def tasodifiy_topishmoq():
    """Tasodifiy topishmoq chiqarish."""
    return random.choice(list(topishmoqlar.keys()))

def javob_tekshirish(savol, foydalanuvchi_javobi):
    """Foydalanuvchi javobini tekshirish."""
    return foydalanuvchi_javobi.lower() == topishmoqlar.get(savol, "")

def barcha_topishmoqlar():
    """Barcha topishmoqlarni chiqarish."""
    for savol in topishmoqlar:
        print(f"{savol}")

def asosiy_dastur():
    """Foydalanuvchi bilan muloqot."""
    print("Topishmoq o‘ynaymiz! Qiziqarli savollarga javob bering!")
    savol = tasodifiy_topishmoq()
    print(f"Savol: {savol}")
    foydalanuvchi_javobi = input("Javobingiz: ")
    
    if javob_tekshirish(savol, foydalanuvchi_javobi):
        print("To‘g‘ri javob!")
    else:
        print(f"Noto‘g‘ri. To‘g‘ri javob: {topishmoqlar[savol]}")

# Dastur ishga tushishi
if __name__ == "__main__":
    asosiy_dastur()
