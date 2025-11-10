import random
topishmoqlar = {
    "U doimo oldinga yuradi, ammo hech qachon orqaga qaytmaydi.": "vaqt",
    "Oyog`i yo'q , yuradi, qanoti yo'q, uchadi.": "shamol",
    "Tirik, lekin hech qachon nafas olmaydi.": "daraxt",
    "Ko'z bilan ko'rinmaydi, ammo har doim yoningda bo'ladi.": "havo",
    "U har doim yuqoriga qaraydi, lekin hech qachon yuqoriga chiqa olmaydi.": "yulduz",
    "Uch yuzli, ammo to'rt burchakli. Nima bu?": "kubik",
    "Hech qachon yurmaydi, lekin hamma joyda bor.": "soat",
    "Bitta qasir o'nikta vazir ikta askar bitta podshoh": "soat"
}

# 1-funksiya
def topishmoqlar_qushish(savol, javob):
    """Yangi topishmoq qoshish funksiyasi."""
    topishmoqlar[savol] = javob.lower()
    print("Yangi topishmoq qo'shildi!")

# 2-funksiya
def tasodifiy_topishmoq():
    """Tasodifiy topishmoq chiqarish."""
    return random.choice(list(topishmoqlar.keys()))

# 3-funksiya
def javob_tekshirish(savol, foydalanuvchi_javobi):
    """Foydalanuvchi javobini tekshirish."""
    return foydalanuvchi_javobi.lower() == topishmoqlar.get(savol, "").lower()

# 4-funksiya
def asosiy_dastur():
    """Foydalanuvchi bilan muloqot."""
    print("Topishmoq oynaymiz! Qiziqarli savollarga javob bering!")
    
    while True:
        savol = tasodifiy_topishmoq()
        print(f"Savol: {savol}")
        foydalanuvchi_javobi = input("Javobingizni kiriting: ")
        
        if foydalanuvchi_javobi.lower() == 'exit':
            print("Topishmoq o'yini yakunlandi.")
            break
        
        elif javob_tekshirish(savol, foydalanuvchi_javobi):
            print("Javobingiz to'g'ri!✅ ")
        else:
            print(f"Javobingiz noto'g'ri!❌ To'g'ri javob: {topishmoqlar[savol]}")

if __name__ == "__main__":
    asosiy_dastur()

