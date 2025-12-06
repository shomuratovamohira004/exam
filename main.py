from datetime import datetime


class Mahsulot:
    def __init__(self, id, nom, narx, soni):
        self.id = id
        self.nom = nom
        self.narx = narx
        self.soni = soni

    def info(self):
        return f"{self.id}.  {self.nom} | {self.narx} so'm | Miqdori: {self.soni}"


class Haridor:
    def __init__(self, username, parol, ism, balans):
        self.username = username
        self.parol = parol
        self.ism = ism
        self.balans = balans
        self.savatcha = []


class Dokon:
    def __init__(self):
        self.mahsulotlar = []
        self.haridorlar = []
        self.kassa = 0
        self.keyingi_id = 1
        self.admin_login = "admin"
        self.admin_parol = "123"

    def mahsulot_qoshish(self, nom, narx, soni):
        m = Mahsulot(self.keyingi_id, nom, narx, soni)
        self.mahsulotlar.append(m)
        self.keyingi_id += 1
        print("Mahsulot qo‘shildi:", m.info())

    def mahsulotlarni_korish(self):
        if not self.mahsulotlar:
            print("Hozircha mahsulot yo‘q.")
            return
        for m in self.mahsulotlar:
            print(m.info())

    def mahsulot_top(self, id):
        for m in self.mahsulotlar:
            if m.id == id:
                return m
        return None

    def haridor_qoshish(self, username, parol, ism, balans):
        if self.haridor_top(username):
            print("Bu username ishlatilgan!")
            return
        h = Haridor(username, parol, ism, balans)
        self.haridorlar.append(h)
        print("Ro‘yxatdan o‘tdingiz!")

    def haridor_top(self, username):
        for h in self.haridorlar:
            if h.username == username:
                return h
        return None

    def savatchaga_qosh(self, haridor, mahsulot_id, miqdor):
        m = self.mahsulot_top(mahsulot_id)
        if not m:
            print("Mahsulot topilmadi.")
            return
        if m.soni < miqdor:
            print(f"Mahsulot yetarli emas. Qolgan miqdori: {m.soni}")
            return

        haridor.savatcha.append((mahsulot_id, miqdor))
        print(f"{m.nom} x{miqdor} savatchaga qo‘shildi.")

    def savatchani_korish(self, haridor):
        if not haridor.savatcha:
            print("Savatcha bo‘sh.")
            return

        jami = 0
        print("\n--- SAVATCHA ---")
        for mid, miqdor in haridor.savatcha:
            m = self.mahsulot_top(mid)
            narx = m.narx * miqdor
            jami += narx
            print(f"{m.nom} x{miqdor} = {narx} so'm")
        print("Jami:", jami, "so'm")

    def savatchadan_ochir(self, haridor, mahsulot_id):
        for i, (mid, miqdor) in enumerate(haridor.savatcha):
            if mid == mahsulot_id:
                haridor.savatcha.pop(i)
                print("Savatchadan olib tashlandi.")
                return
        print("Bu mahsulot savatchada yo‘q.")

    def sotib_olish(self, haridor):
        if not haridor.savatcha:
            print("Savatcha bo‘sh.")
            return

        hisob = {}
        jami = 0

        for mid, miqdor in haridor.savatcha:
            hisob[mid] = hisob.get(mid, 0) + miqdor

        for mid, son in hisob.items():
            m = self.mahsulot_top(mid)
            if m.soni < son:
                print(f"Mahsulot yetarli emas: {m.nom}")
                return
            jami += m.narx * son

        if haridor.balans < jami:
            print("Balans yetarli emas.")
            return

        for mid, son in hisob.items():
            m = self.mahsulot_top(mid)
            m.soni -= son

        haridor.balans -= jami
        self.kassa += jami
        haridor.savatcha.clear()

        print("\n========== CHEK ==========")
        print("Sana:", datetime.now().strftime("%Y-%m-%d"))
        print("Haridor:", haridor.ism)

        for mid, son in hisob.items():
            m = self.mahsulot_top(mid)
            print(f"{m.nom} x{son} = {m.narx * son} so'm")

        print("To‘langan summa:", jami, "so'm")
        print("===========================\n")



def admin_panel(dokon):
    while True:
        print("""
--- ADMIN PANEL ---
1. Mahsulot qo‘shish
2. Mahsulotlarni ko‘rish
3. Do‘kon kassasi
0. Chiqish
        """)
        c = input("Tanlov: ")

        if c == "1":
            dokon.mahsulot_qoshish(
                input("Nomi: "),
                int(input("Narxi: ")),
                int(input("Miqdori: "))
            )

        elif c == "2":
            dokon.mahsulotlarni_korish()

        elif c == "3":
            print("Do‘kon kassasi:", dokon.kassa, "so'm")

        elif c == "0":
            break


def haridor_panel(dokon, haridor):
    while True:
        print(f"""
--- HARIDOR PANEL ({haridor.username}) ---
1. Mahsulotlar
2. Savatcha
3. Balans
0. Chiqish
        """)

        c = input("Tanlov: ")

        if c == "1":
            dokon.mahsulotlarni_korish()
            mid = int(input("Mahsulot ID: "))
            miqdor = int(input("Miqdori: "))
            dokon.savatchaga_qosh(haridor, mid, miqdor)

        elif c == "2":
            while True:
                print("""
--- SAVATCHA ---
1. Savatchani ko‘rish
2. Savatchadan olib tashlash
3. Savatchani sotib olish
0. Ortga
                """)
                x = input("Tanlov: ")

                if x == "1":
                    dokon.savatchani_korish(haridor)

                elif x == "2":
                    dokon.savatchani_korish(haridor)
                    if not haridor.savatcha:
                        continue
                    mid = int(input("Olib tashlanadigan mahsulot ID: "))
                    dokon.savatchadan_ochir(haridor, mid)

                elif x == "3":
                    dokon.sotib_olish(haridor)

                elif x == "0":
                    break

        elif c == "3":
            while True:
                print("""
--- BALANS ---
1. Balansni ko‘rish
2. Balansni to‘ldirish
0. Ortga
                """)
                b = input("Tanlov: ")

                if b == "1":
                    print("Balansingiz:", haridor.balans)

                elif b == "2":
                    haridor.balans += int(input("Qancha qo‘shasiz: "))
                    print("Yangi balans:", haridor.balans)

                elif b == "0":
                    break

        elif c == "0":
            break



def main():
    dokon = Dokon()

    while True:
        print("""
--- ONLAYN DO‘KON ---
1. Admin
2. Haridor kirish
3. Ro‘yxatdan o‘tish
0. Chiqish
        """)

        c = input("Tanlov: ")

        if c == "1":
            login = input("Login: ")
            parol = input("Parol: ")
            if login == dokon.admin_login and parol == dokon.admin_parol:
                admin_panel(dokon)
            else:
                print("Admin ma’lumotlari xato!")

        elif c == "2":
            u = input("Username: ")
            p = input("Parol: ")
            haridor = dokon.haridor_top(u)
            if haridor and haridor.parol == p:
                haridor_panel(dokon, haridor)
            else:
                print("Login yoki parol xato!")

        elif c == "3":
            dokon.haridor_qoshish(
                input("Username: "),
                input("Parol: "),
                input("Ism: "),
                int(input("Boshlang‘ich balans: "))
            )

        elif c == "0":
            print("Dastur tugadi.")
            break


main()
