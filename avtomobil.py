class Avtomobil:
    def __init__(self, marka, model, yil, rang):
        self.marka = marka
        self.model = model
        self.yil = yil
        self.rang = rang
        self.tezlik = 0

    def malumot(self):
        print(f"{self.marka} {self.model}, {self.yil}-yil, rangi: {self.rang}")

    def tezlashish(self, qiymat):
        self.tezlik += qiymat
        print(f"{self.model} tezligi: {self.tezlik} km/soat")

    def tormoz(self, qiymat):
        self.tezlik = max(0, self.tezlik - qiymat)
        print(f"{self.model} sekinlashdi: {self.tezlik} km/soat")


# Obyektlar yaratish
mashina1 = Avtomobil("Chevrolet", "Cobalt", 2022, "oq")
mashina2 = Avtomobil("BYD", "Song Plus", 2024, "qora")

# Obyektlarni ishlatish
mashina1.malumot()
mashina1.tezlashish(60)
mashina1.tormoz(20)

print()

mashina2.malumot()
mashina2.tezlashish(90)
mashina2.tormoz(100)
