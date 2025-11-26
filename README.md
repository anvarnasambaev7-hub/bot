# 🎮 Game Time Arena Telegram Bot

Professional Telegram bot Qoraqalpoq'istondagi gaming klublarini bron qilish uchun.

## 📋 Xususiyatlari

- ✅ **Klublarni Ko'rish** - Barcha gaming klublarni hududlar bo'yicha ko'rish
- 📅 **Real Vaqtda Bron Qilish** - Sana va vaqtni tanlash
- 💳 **Online To'lov** - Turli to'lov usullarini qo'llab-quvvatlash
- ⭐ **Ratinglar va Sharhlar** - Foydalanuvchi sharhlarini o'qish
- 👤 **Profil Boshqaruvi** - Shaxsiy ma'lumotlarni o'zgartirish
- 🔔 **Real Vaqt Xabarnomalar** - Bron statusini kuzatish
- 📊 **Admin Panel** - Klub va bron qilishlarni boshqarish
- 🌍 **Ko'p tillik Qo'llab-Quvvatlash** - Uzbek, Rus, English tillarida

## 🚀 O'rnatish

### 1. Repository-ni Clone Qiling
```bash
git clone https://github.com/yourusername/gametimearena-bot.git
cd gametimearena-bot/telegram\ bot
```

### 2. Virtual Environment Yaratish
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Dependencies O'rnatish
```bash
pip install -r requirements.txt
```

### 4. Environment Variables Sozlash
```bash
# .env.example-ni .env ga ko'chirish
cp .env.example .env

# .env faylini o'z ma'lumotlaringiz bilan to'ldirish
nano .env
```

`.env` faylida quyidagilarni qo'shish kerak:
```
TELEGRAM_BOT_TOKEN=YOUR_BOT_TOKEN_HERE
DATABASE_URL=sqlite:///gametimearena.db
ADMIN_IDS=123456789,987654321
```

### 5. Bot Tokenini Olish

1. Telegram-da `@BotFather`-ga xabar yuboring
2. `/newbot` buyrug'ini yuboring
3. Bot nomi va username kiritish
4. Token olib olish

## 🎯 Ishlash

### Bot-ni Ishga Tushirish
```bash
python main.py
```

Bot ishga tushganda konsol-da quyidagi xabar ko'rinadi:
```
Bot ishga tushdi...
```

### Development Mode (Debug)
```bash
DEBUG=True python main.py
```

## 📦 Fayl Tuzilmasi

```
telegram bot/
├── main.py              # Asosiy bot fayli
├── config.py            # Konfiguratsiya va konstantalar
├── database.py          # Database boshqaruvi
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables shabloni
├── .env                 # Asosiy environment variables (git-ga qo'shilmagan)
├── README.md            # Bu fayl
└── data/
    ├── clubs.json       # Klublar ma'lumotlari
    └── users.json       # Foydalanuvchi ma'lumotlari
```

## 🔧 Konfiguratsiya

### Klub Ma'lumotlarini O'zgartirish

`config.py` faylida `CLUBS` dictionary-ni o'zgartirib yangi klublarni qo'shishingiz mumkin:

```python
CLUBS = {
    "club_id": {
        "name": "Klub Nomi",
        "city": "Hudud",
        "rating": 4.8,
        "price": 50000,  # so'm/soat
        "games": ["DOTA 2", "CS2"],
        "description": "Tavsif",
        "address": "Manzil",
        "phone": "Telefon",
        "hours": "Ishlash vaqti"
    }
}
```

## 💻 Bot Buyruqlari

- `/start` - Bot-ni ishga tushirish
- `/cancel` - Amaliyotni bekor qilish
- `/help` - Yordam
- `/admin` - Admin Panel (faqat admin'lar uchun)

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    first_name TEXT,
    last_name TEXT,
    phone TEXT,
    email TEXT,
    joined_date TIMESTAMP,
    is_premium BOOLEAN,
    is_admin BOOLEAN
)
```

### Bookings Table
```sql
CREATE TABLE bookings (
    booking_id TEXT PRIMARY KEY,
    user_id INTEGER,
    club_id TEXT,
    booking_date DATE,
    booking_time TEXT,
    total_price REAL,
    status TEXT,
    payment_status TEXT
)
```

## 🔌 API Integration

### To'lov Sistemasi Integratsiyasi

Bot quyidagi to'lov tizimlari bilan ishlaydi:
- Paycom
- Click
- Apelsin
- Uzcard

### Notification Systemasi

Push notifications-ni yuborish:
```python
from telegram import Bot
bot = Bot(token=BOT_TOKEN)
await bot.send_message(chat_id=user_id, text="Xabar matni")
```

## 📊 Admin Panel Features

Admin-lar quyidagilarni qila oladi:
- 📈 Statistika ko'rish (bron qilishlar, foydalanuvchilar)
- 🏢 Klublarni boshqarish
- 👥 Foydalanuvchilarni boshqarish
- 💰 To'lovlarni kuzatish
- 📬 Xabarnoma yuborish

## 🚨 Xatolik Muomalasi

Bot avtomatik ravishda xatolikni qaytadi:
```
❌ Xatolik yuz berdi. Qaytadan harakat qiling.
```

Barcha xatoliklar log fayl-ga saqlanadi.

## 📞 Qo'llab-Quvvatlash

**Telegram**: @GameTimeArena_uz  
**Email**: support@gametimearena.uz  
**Phone**: +998-61-228-01-00

## 📝 License

MIT License - Batafsil ma'lumot uchun LICENSE faylini o'qing.

## 🤝 Hissa Qo'shish

Hissa qo'shishni xohlaysizmi? Quyidagi bosqichlarni kuzating:

1. Repository-ni fork qiling
2. Feature branch yaratish (`git checkout -b feature/AmazingFeature`)
3. O'zgartirishlarni commit qiling (`git commit -m 'Add some AmazingFeature'`)
4. Branch-ga push qiling (`git push origin feature/AmazingFeature`)
5. Pull Request ochish

## 👨‍💻 Muallif

**Game Time Arena Team**
- 🎮 Gaming Platform
- 📱 Telegram Bot
- 💻 Web Application

---

**Version**: 1.0.0  
**Last Updated**: November 2025  
**Status**: ✅ Production Ready
