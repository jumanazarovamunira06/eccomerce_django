# eccomerce_django
django 1 lesson

## Ishga tushirish

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # admin panel uchun
python manage.py runserver
```

## Imkoniyatlar

- **Mahsulotlar** — `/products/`: ro'yxat, qidiruv, sahifalash, batafsil sahifa
- **Savat** — `/cart/`: sessiyada saqlanadi, sonini o'zgartirish va o'chirish mumkin
- **Buyurtma** — `/checkout/` (login talab qilinadi), `/orders/` — mening buyurtmalarim
- **Foydalanuvchilar** — `/users/register/`, `/users/login/`, `/users/profile/`
- **Admin** — `/admin/`: mahsulotlar va buyurtmalar (status bilan) boshqaruvi
