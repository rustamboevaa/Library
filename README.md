# Kitob Olami — Django + Django REST Framework

O'zbek tilidagi oddiy onlayn kitob do'koni. Loyihada kitoblar katalogi, qidiruv,
kategoriya bo'yicha saralash, kitob tafsilotlari, sessiyali savatcha, buyurtma
berish, admin panel va REST API mavjud. To'lov qismi demo: haqiqiy to'lov
provayderiga ulanmagan.

## 1. O'rnatish

Python 3.10+ tavsiya qilinadi.

```bash
# Windows PowerShell
python -m venv venv
venv\Scripts\activate

# macOS / Linux
# python3 -m venv venv
# source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Sayt: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/
API: http://127.0.0.1:8000/api/books/

## 2. Namunaviy kitoblar

```bash
python manage.py seed_books
```

## 3. Asosiy imkoniyatlar

- Kitoblarni ko'rish va qidirish
- Kategoriya bo'yicha filtrlash
- Kitob sahifasi
- Savatchaga qo'shish, miqdorni o'zgartirish va o'chirish
- Buyurtma rasmiylashtirish
- Admin panel orqali kitob, kategoriya va buyurtmalarni boshqarish
- Django REST Framework orqali kitoblar API'si

## 4. API manzillari

- `GET /api/books/` — kitoblar ro'yxati
- `GET /api/books/1/` — bitta kitob
- `GET /api/categories/` — kategoriyalar
- `GET /api/orders/` — buyurtmalar (hozircha ochiq demo endpoint)

Ishga tushirishdan oldin `DEBUG`, `SECRET_KEY`, `ALLOWED_HOSTS` va ma'lumotlar
bazasini production muhitiga moslang. Hozirgi loyiha o'quv/demo maqsadida.
