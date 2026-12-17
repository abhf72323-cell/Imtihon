"""Vazifalar daftari: SQLite bazasi (vazifalar.db) bilan ishlaydigan menyuli dastur."""

import sqlite3
from datetime import datetime

# Baza va jadval nomlari shu yerda bir marta e'lon qilinadi
BAZA_NOMI = "vazifalar.db"
JADVAL_NOMI = "vazifalar"


def bazaga_ulanish():
    """Bazaga ulanadi va ulanish obyektini qaytaradi."""
    return sqlite3.connect(BAZA_NOMI)


def jadval_yaratish():
    """Jadval yo'q bo'lsa, uni yaratadi."""
    ulanish = bazaga_ulanish()
    try:
        with ulanish:
            ulanish.execute(
                f"""
                CREATE TABLE IF NOT EXISTS {JADVAL_NOMI} (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    fan TEXT NOT NULL,
                    vazifa TEXT NOT NULL,
                    muddat TEXT NOT NULL,
                    bajarildi INTEGER NOT NULL DEFAULT 0
                )
                """
            )
    finally:
        ulanish.close()


def matn_so_rash(savol):
    """Foydalanuvchidan bo'sh bo'lmagan matn so'raydi."""
    while True:
        javob = input(savol).strip()
        if javob:
            return javob
        print("Xato: bo'sh qoldirib bo'lmaydi.")


def muddat_so_rash():
    """Muddatni YYYY-MM-DD ko'rinishida so'raydi, to'g'riligini tekshiradi va bir xil formatga keltiradi."""
    while True:
        muddat = input("Muddat (YYYY-MM-DD, masalan 2026-12-20): ").strip()
        try:
            sana = datetime.strptime(muddat, "%Y-%m-%d")
            return sana.strftime("%Y-%m-%d")
        except ValueError:
            print("Xato: sana noto'g'ri. Format: YYYY-MM-DD.")


def id_so_rash(savol):
    """Foydalanuvchidan musbat butun son (id) so'raydi. Noto'g'ri bo'lsa None qaytaradi."""
    matn = input(savol).strip()
    if not matn:
        print("Xato: id kiritilmadi (bo'sh Enter).")
        return None
    try:
        id_ = int(matn)
    except ValueError:
        print("Xato: id raqam bo'lishi kerak, harf kiritmang.")
        return None
    # SQLite INTEGER chegarasidan oshgan sonlar dasturni yiqitmasligi uchun
    if id_ < 1 or id_ > 2**63 - 1:
        print("Xato: id 1 dan katta va juda katta bo'lmagan butun son bo'lishi kerak.")
        return None
    return id_


def vazifa_qoshish():
    """Yangi vazifa qo'shadi."""
    fan = matn_so_rash("Fan: ")
    vazifa = matn_so_rash("Vazifa: ")
    muddat = muddat_so_rash()

    ulanish = bazaga_ulanish()
    try:
        with ulanish:
            kursor = ulanish.execute(
                f"INSERT INTO {JADVAL_NOMI} (fan, vazifa, muddat, bajarildi) "
                "VALUES (?, ?, ?, 0)",
                (fan, vazifa, muddat),
            )
        print(f"Qo'shildi. Vazifa id raqami: {kursor.lastrowid}")
    finally:
        ulanish.close()


def royxat_korsatish():
    """Barcha vazifalarni jadval ko'rinishida chiqaradi."""
    ulanish = bazaga_ulanish()
    try:
        qatorlar = ulanish.execute(
            f"SELECT id, fan, vazifa, muddat, bajarildi FROM {JADVAL_NOMI} ORDER BY muddat, id"
        ).fetchall()
    finally:
        ulanish.close()

    if not qatorlar:
        print("Vazifalar ro'yxati bo'sh.")
        return

    print(f"\n{'ID':<4} {'Fan':<15} {'Vazifa':<30} {'Muddat':<12} Holati")
    print("-" * 72)
    for id_, fan, vazifa, muddat, bajarildi in qatorlar:
        holat = "bajarildi" if bajarildi else "bajarilmagan"
        print(f"{id_:<4} {fan:<15} {vazifa:<30} {muddat:<12} {holat}")


def bajarildi_belgilash():
    """Tanlangan vazifani bajarilgan deb belgilaydi (WHERE bilan)."""
    id_ = id_so_rash("Bajarilgan vazifa id raqami: ")
    if id_ is None:
        return

    ulanish = bazaga_ulanish()
    try:
        with ulanish:
            kursor = ulanish.execute(
                f"UPDATE {JADVAL_NOMI} SET bajarildi = 1 WHERE id = ?", (id_,)
            )
        if kursor.rowcount == 0:
            print(f"Xato: id={id_} bilan vazifa topilmadi.")
        else:
            print("Vazifa bajarildi deb belgilandi.")
    finally:
        ulanish.close()


def vazifa_ochirish():
    """Tanlangan vazifani bazadan o'chiradi (WHERE bilan)."""
    id_ = id_so_rash("O'chiriladigan vazifa id raqami: ")
    if id_ is None:
        return

    ulanish = bazaga_ulanish()
    try:
        with ulanish:
            kursor = ulanish.execute(
                f"DELETE FROM {JADVAL_NOMI} WHERE id = ?", (id_,)
            )
        if kursor.rowcount == 0:
            print(f"Xato: id={id_} bilan vazifa topilmadi.")
        else:
            print("Vazifa o'chirildi.")
    finally:
        ulanish.close()


def menyu_korsatish():
    """Menyu bandlarini ekranga chiqaradi."""
    print("\n=== VAZIFALAR DAFTARI ===")
    print("1. Vazifa qo'shish")
    print("2. Ro'yxatni ko'rish")
    print("3. Bajarildi deb belgilash")
    print("4. Vazifani o'chirish")
    print("5. Chiqish")


def main():
    """Asosiy sikl: menyu ko'rsatiladi va tanlangan band bajariladi."""
    jadval_yaratish()

    while True:
        menyu_korsatish()
        try:
            tanlov = input("Tanlang (1-5): ").strip()

            if tanlov == "1":
                vazifa_qoshish()
            elif tanlov == "2":
                royxat_korsatish()
            elif tanlov == "3":
                bajarildi_belgilash()
            elif tanlov == "4":
                vazifa_ochirish()
            elif tanlov == "5":
                print("Dastur tugadi.")
                break
            else:
                print("Xato: 1 dan 5 gacha raqam kiriting.")
        except sqlite3.Error as xato:
            # Baza xatosini yashirmaymiz, aniq ko'rsatamiz
            print(f"Baza xatosi: {xato}")
        except (KeyboardInterrupt, EOFError):
            # Ctrl+C yoki Ctrl+Z bosilganda chiroyli to'xtaydi
            print("\nDastur to'xtatildi.")
            break


if __name__ == "__main__":
    main()