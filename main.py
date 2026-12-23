import csv

class Hisobot:
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
        self.qiymatlar = []

    def csv_yaratish(self):
        with open(self.fayl_nomi, "w", newline="", encoding="utf-8") as f:
            yozuvchi = csv.writer(f)
            yozuvchi.writerow(["Ism", "Ball"])
            yozuvchi.writerow(["Ali", 85])
            yozuvchi.writerow(["Vali", 92])
            yozuvchi.writerow(["Guli", 78])
            yozuvchi.writerow(["Sardor", 64])
            yozuvchi.writerow(["Madina", 95])

    def malumot_oqish(self):
        self.qiymatlar = []
        with open(self.fayl_nomi, "r", encoding="utf-8") as f:
            oqiyuvchi = csv.reader(f)
            next(oqiyuvchi)
            for qator in oqiyuvchi:
                self.qiymatlar.append(float(qator[1]))

    def ortacha(self):
        return sum(self.qiymatlar) / len(self.qiymatlar)

    def eng_katta(self):
        return max(self.qiymatlar)

    def eng_kichik(self):
        return min(self.qiymatlar)

    def hisobot_chiqarish(self):
        print("----- CSV HISOBOT -----")
        print(f"Fayl: {self.fayl_nomi}")
        print(f"Qiymatlar soni: {len(self.qiymatlar)}")
        print(f"O'rtacha qiymat: {self.ortacha():.2f}")
        print(f"Eng katta qiymat: {self.eng_katta()}")
        print(f"Eng kichik qiymat: {self.eng_kichik()}")
        print("-----------------------")


hisobot = Hisobot("natijalar.csv")
hisobot.csv_yaratish()
hisobot.malumot_oqish()
hisobot.hisobot_chiqarish()
