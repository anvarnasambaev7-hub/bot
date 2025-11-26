#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Installation guide va troubleshooting
"""

"""
🎮 GAME TIME ARENA TELEGRAM BOT
Professional Gaming Platform Automation

═══════════════════════════════════════════════════════════════

📋 INSTALLATION GUIDE

STEP 1: Prerequisites
════════════════════
• Python 3.8 yoki yangroq
• pip (Python package manager)
• Telegram Account
• Bot Token (BotFather orqali)

STEP 2: Clone Repository
════════════════════════
cd d:\game-time-arena-backend\telegram bot

STEP 3: Virtual Environment O'rnatish (Windows)
════════════════════════════════════════════
python -m venv venv
venv\Scripts\activate

STEP 4: Dependencies O'rnatish
══════════════════════════════
pip install -r requirements.txt

STEP 5: Environment Variables Sozlash
══════════════════════════════════════
1. .env.example faylini .env ga ko'chirish
2. .env faylini o'z ma'lumotlaringiz bilan to'ldirish

.env faylida quyidagilar bo'lishi kerak:
┌─────────────────────────────────────────┐
│ TELEGRAM_BOT_TOKEN=YOUR_TOKEN_HERE     │
│ DATABASE_URL=sqlite:///gametimearena.db│
│ ADMIN_IDS=123456789,987654321          │
└─────────────────────────────────────────┘

STEP 6: Bot Tokenini Olish
══════════════════════════
1. Telegram-da @BotFather-ga xabar yuboring
2. /newbot buyrug'ini yuboring
3. Bot nomi va username kiritish
4. Token olib olish va .env ga qo'shish

STEP 7: Bot-ni Ishga Tushirish
═════════════════════════════
python main.py

Muvaffaqiyatli bo'lsa, konsolda ko'rinadi:
    Bot ishga tushdi...

═══════════════════════════════════════════════════════════════

🐛 TROUBLESHOOTING

Problem: "ModuleNotFoundError: No module named 'telegram'"
─────────────────────────────────────────────────────────
Yechim: pip install -r requirements.txt

Problem: "TELEGRAM_BOT_TOKEN not found"
───────────────────────────────────────
Yechim: .env faylini .env.example-dan ko'chirib token qo'shish

Problem: "Connection timeout"
─────────────────────────────
Yechim: Internet ulanishini tekshirish

Problem: "Database locked"
──────────────────────────
Yechim: Bot-ni qayta ishga tushirish

═══════════════════════════════════════════════════════════════

📁 FILE STRUCTURE

telegram bot/
├── main.py              ← Asosiy bot fayli (ishga tushish)
├── config.py            ← Konfiguratsiya va konstant qiymatlari
├── database.py          ← Database boshqaruvi (SQLite)
├── admin.py             ← Admin panel imkoniyatlari
├── utils.py             ← Yordamchi funksiyalar
├── requirements.txt     ← Python dependencies
├── .env                 ← Environment variables (faqat lokal)
├── .env.example         ← Environment variables shabloni
├── README.md            ← Asosiy dokumentatsiya
└── gametimearena.db     ← SQLite database (avtomatik yaratiladi)

═══════════════════════════════════════════════════════════════

🚀 ADVANCED CONFIGURATION

Custom Clubs Qo'shish:
──────────────────────
config.py faylida CLUBS dictionary-ni o'zgartirib yangi klublarni qo'shish:

CLUBS = {
    "club_id": {
        "name": "Club Name",
        "city": "City",
        "rating": 4.8,
        "price": 50000,
        "games": ["Game1", "Game2"],
        "description": "Description",
        "address": "Address",
        "phone": "Phone",
        "hours": "Hours"
    }
}

Database Backup:
────────────────
Windows PowerShell:
    Copy-Item gametimearena.db "backup_$(Get-Date -Format 'yyyyMMdd_HHmmss').db"

Linux/Mac:
    cp gametimearena.db "backup_$(date +%Y%m%d_%H%M%S).db"

Logging O'rnatish:
──────────────────
main.py-da quyidagi qatorni qo'shish:

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.DEBUG,  # DEBUG mode uchun
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)

═══════════════════════════════════════════════════════════════

📞 SUPPORT CHANNELS

• Telegram: @GameTimeArena_uz
• Email: support@gametimearena.uz
• Phone: +998-61-228-01-00
• GitHub Issues: github.com/yourusername/gametimearena-bot

═══════════════════════════════════════════════════════════════

✅ BOT FEATURES CHECKLIST

Core Features:
☑ Start command
☑ Club viewing
☑ Real-time booking
☑ Payment integration
☑ User profiles
☑ Reviews and ratings
☑ Notifications
☑ Admin panel

Advanced Features:
☑ Database management
☑ Statistics tracking
☑ Bulk messaging
☑ Scheduled notifications
☑ Multi-language support
☑ User validation
☑ Security checks
☑ Error handling

═══════════════════════════════════════════════════════════════

🔐 SECURITY BEST PRACTICES

1. .env faylini git-ga qo'shmang
2. Database backup-larini xavfsiz saqlang
3. Admin ID-larini xavfsiz saqlang
4. Regular security updates qiling
5. Logs-ni muntazam ko'rib chiqing
6. HTTPS-dan foydalaning

═══════════════════════════════════════════════════════════════

📊 PERFORMANCE OPTIMIZATION

1. Database indexing (large tables uchun)
2. Caching implementation
3. Async operations
4. Rate limiting
5. Connection pooling

═══════════════════════════════════════════════════════════════

Version: 1.0.0
Updated: November 2025
Status: ✅ Production Ready
"""
