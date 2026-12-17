# Vazifalar daftari

Python va SQLite bilan yozilgan menyuli konsol dasturi. Fanlar bo‘yicha vazifalarni saqlaydi.

## Dastur nima qiladi
- Vazifa qo‘shadi (fan, vazifa, muddat).
- Barcha vazifalar ro‘yxatini ko‘rsatadi.
- Vazifani bajarildi deb belgilaydi.
- Vazifani o‘chiradi.
- Ma’lumotlar `vazifalar.db` bazasidagi `vazifalar` jadvalida saqlanadi (DB Browser for SQLite’da ko‘rish mumkin).
- Noto‘g‘ri kiritish (harf, bo‘sh Enter, noto‘g‘ri sana, yo‘q id) dasturni to‘xtatmaydi, xabar chiqadi.

## Qanday ishga tushiriladi
1. Python 3 o‘rnatilgan bo‘lishi kerak (qo‘shimcha kutubxona kerak emas).
2. Papkada terminal oching va yozing:

   python main.py

3. `vazifalar.db` fayli birinchi ishga tushirishda o‘zi yaratiladi.

## Men nimani o‘rgandim
(Bu yerga o‘zingiz yozing.)## Men nimani o‘rgandim
- SQLite’da jadval yaratishni va `INSERT`, `SELECT`, `UPDATE`, `DELETE` buyruqlarini ishlatishni o‘rgandim. `UPDATE` va `DELETE` da `WHERE` bo‘lmasa, hamma qatorlar o‘zgarib yoki o‘chib ketishini bildim.
- Foydalanuvchi harf yoki bo‘sh Enter kiritganda dastur yiqilmasligi uchun `try/except` va kiritilgan qiymatni tekshirishni o‘rgandim.
- `.db` fayl ma’lumotlar uchun, `.py` fayl kod uchun ekanini tushundim. DB Browser’da ma’lumotni `sqlite_sequence` emas, `vazifalar` jadvalidan ko‘rish kerakligini bildim.
- VS Code’dagi `Problems` oynasi xatoning qaysi qatorda ekanini ko‘rsatishini va kodni git orqali GitHub’ga yuborishni o‘rgandim.