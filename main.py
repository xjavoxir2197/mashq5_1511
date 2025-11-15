class Mahsulot:
    def yetkazib_berish_narxi(self, shahar):
        pass

    def chegirma_qollash(self, foydalanuvchi):
        pass

    def kafolat_muddati(self):
        return None


class Elektronika(Mahsulot):
    def yetkazib_berish_narxi(self, shahar):
        return 20000

    def chegirma_qollash(self, foydalanuvchi):
        return 0.1  # 10%

    def kafolat_muddati(self):
        return "12 oy"


class Kiyim(Mahsulot):
    def yetkazib_berish_narxi(self, shahar):
        return 10000

    def chegirma_qollash(self, foydalanuvchi):
        return 0.05


class Kitob(Mahsulot):
    def yetkazib_berish_narxi(self, shahar):
        return 5000

    def chegirma_qollash(self, foydalanuvchi):
        return 0.02


# SAVAT
savat = [
    Elektronika(),
    Kiyim(),
    Kitob()
]

yetkazish = sum([m.yetkazib_berish_narxi("Toshkent") for m in savat])
chegirma = sum([m.chegirma_qollash("user") for m in savat])

print("Yetkazish:", yetkazish)
print("Chegirma:", chegirma)

