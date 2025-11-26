#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuration for Game Time Arena Telegram Bot
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Bot Configuration
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN")
ADMIN_IDS = list(map(int, os.getenv("ADMIN_IDS", "").split(","))) if os.getenv("ADMIN_IDS") else []

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///gametimearena.db")

# Clubs Data
CLUBS = {
    "nukus_1": {
        "name": "Pro Gaming Club Nukus",
        "city": "Nukus",
        "rating": 4.8,
        "price": 50000,
        "games": ["DOTA 2", "CS2", "VALORANT"],
        "description": "Zamonaviy kompyuterlar va yuqori tezlik internet",
        "address": "Nukus, Orol ko'chasi 42",
        "phone": "+998-61-228-01-00",
        "hours": "08:00 - 23:00"
    },
    "nukus_2": {
        "name": "Arena X Gaming",
        "city": "Nukus",
        "rating": 4.5,
        "price": 45000,
        "games": ["CS2", "PUBG"],
        "description": "Qulay atmosfera va professional support",
        "address": "Nukus, Qoraqum ko'chasi 21",
        "phone": "+998-61-228-02-00",
        "hours": "10:00 - 22:00"
    },
    "xojeli_1": {
        "name": "Elite Gaming Hub",
        "city": "Xo'jeli",
        "rating": 4.9,
        "price": 55000,
        "games": ["DOTA 2", "CS2", "VALORANT"],
        "description": "Eng yaxshi xizmat va yangi kompyuterlar",
        "address": "Xo'jeli, Mustaqillik ko'chasi 34",
        "phone": "+998-61-228-03-00",
        "hours": "08:00 - 00:00"
    },
    "tortkol_1": {
        "name": "Victory Gaming Center",
        "city": "To'rtko'l",
        "rating": 4.7,
        "price": 50000,
        "games": ["VALORANT", "PUBG"],
        "description": "Professional tournament o'yinlari va treninglar",
        "address": "To'rtko'l, Yangiobod ko'chasi 64",
        "phone": "+998-61-228-04-00",
        "hours": "09:00 - 23:00"
    },
    "bozatov_1": {
        "name": "Champion Gaming Zone",
        "city": "Bo'zatov",
        "rating": 4.6,
        "price": 48000,
        "games": ["DOTA 2", "CS2"],
        "description": "Qo'shimcha xizmatlar va oziq-ovqat",
        "address": "Bo'zatov, O'zbekiston ko'chasi 3",
        "phone": "+998-61-228-05-00",
        "hours": "08:00 - 22:00"
    },
}

# Texts in different languages
MESSAGES = {
    "uz": {
        "welcome": "🎮 Xush kelibsiz Game Time Arena Telegram Bot-ga!",
        "select_club": "🎮 Klub tanlang:",
        "booking_success": "✅ Bron muvaffaqiyatli yaratildi!",
        "payment_required": "💳 To'lov talab qilindi",
    },
    "ru": {
        "welcome": "🎮 Добро пожаловать в Telegram-бот Game Time Arena!",
        "select_club": "🎮 Выберите клуб:",
        "booking_success": "✅ Бронирование успешно создано!",
        "payment_required": "💳 Требуется оплата",
    },
    "en": {
        "welcome": "🎮 Welcome to Game Time Arena Telegram Bot!",
        "select_club": "🎮 Select a club:",
        "booking_success": "✅ Booking created successfully!",
        "payment_required": "💳 Payment required",
    }
}

# Time slots
TIME_SLOTS = [
    "08:00-10:00",
    "10:00-12:00",
    "12:00-14:00",
    "14:00-16:00",
    "16:00-18:00",
    "18:00-20:00",
    "20:00-22:00",
    "22:00-00:00",
]

# Booking statuses
BOOKING_STATUSES = {
    "pending": "⏳ Tasdiqlanish Kutilmoqda",
    "confirmed": "✅ Tasdiqlandi",
    "completed": "✔️ Bajarildi",
    "cancelled": "❌ Bekor Qilindi",
}

# Payment statuses
PAYMENT_STATUSES = {
    "unpaid": "❌ To'lanmagan",
    "pending": "⏳ Jarayonda",
    "paid": "✅ To'landi",
    "refunded": "↩️ Qaytarildi",
}
