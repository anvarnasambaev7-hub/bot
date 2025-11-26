#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Admin Panel for Game Time Arena Bot
"""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ParseMode
from telegram.ext import ContextTypes
from datetime import datetime
from typing import Dict, List

class AdminPanel:
    """Admin panel management"""
    
    @staticmethod
    async def show_admin_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show admin menu"""
        user_id = update.effective_user.id
        
        # Check if user is admin (in real app, check against admin list)
        text = """
⚙️ *ADMIN PANEL*

Admin imkoniyatlari:

1. 📊 Statistika
2. 👥 Foydalanuvchilar
3. 🏢 Klublar
4. 📅 Bronga Qilishlar
5. 💰 To'lovlar
6. 📬 Xabarnomalar
7. ⚙️ Sozlamalar
"""
        
        keyboard = [
            [InlineKeyboardButton("📊 Statistika", callback_data='admin_stats')],
            [InlineKeyboardButton("👥 Foydalanuvchilar", callback_data='admin_users')],
            [InlineKeyboardButton("🏢 Klublar", callback_data='admin_clubs')],
            [InlineKeyboardButton("📅 Bron Qilishlar", callback_data='admin_bookings')],
            [InlineKeyboardButton("💰 To'lovlar", callback_data='admin_payments')],
            [InlineKeyboardButton("📬 Xabarnomalar", callback_data='admin_notifications')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='back_home')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup, 
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_statistics(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show platform statistics"""
        # In real app, fetch from database
        stats = {
            "total_users": 1250,
            "active_users": 456,
            "total_bookings": 2890,
            "completed_bookings": 2500,
            "total_revenue": 145300000,  # so'm
            "clubs_count": 42,
            "average_rating": 4.6
        }
        
        text = f"""
📊 *PLATFORM STATISTIKASI*

👥 *Foydalanuvchilar:*
   • Jami: {stats['total_users']}
   • Faol: {stats['active_users']} (bu oyda)

📅 *Bron Qilishlar:*
   • Jami: {stats['total_bookings']}
   • Bajarildi: {stats['completed_bookings']}
   • Kutilmoqda: {stats['total_bookings'] - stats['completed_bookings']}

💰 *Moliya:*
   • Jami Daromad: {stats['total_revenue']:,} so'm
   • O'rtacha Bron: {stats['total_revenue'] // stats['total_bookings']:,} so'm

🏢 *Klublar:*
   • Jami Klublar: {stats['clubs_count']}
   • O'rtacha Riting: {stats['average_rating']}/5.0

📈 *O'sish:*
   • O'z haftaliga: +12%
   • O'z oyiga: +35%
"""
        
        keyboard = [
            [InlineKeyboardButton("📊 Batafsil", callback_data='admin_detailed_stats')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_users_management(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show users management"""
        text = """
👥 *FOYDALANUVCHILAR BOSHQARUVI*

📊 Foydalanuvchilar Roʻyxati:

1. Active Users: 456
2. Premium Users: 89
3. Blocked Users: 12
4. New Users (bu kuni): 23
"""
        
        keyboard = [
            [InlineKeyboardButton("📋 Ro'yxat Ko'rish", callback_data='admin_users_list')],
            [InlineKeyboardButton("🔍 Qidiruv", callback_data='admin_search_user')],
            [InlineKeyboardButton("🚫 Bloklangan Foydalanuvchilar", callback_data='admin_blocked_users')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_clubs_management(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show clubs management"""
        text = """
🏢 *KLUBLAR BOSHQARUVI*

Aktiv Klublar: 42

🎮 Eng Mashhur Klublar:
1. Pro Gaming Club Nukus - ⭐⭐⭐⭐⭐ (4.8)
2. Elite Gaming Hub - ⭐⭐⭐⭐⭐ (4.9)
3. Victory Gaming Center - ⭐⭐⭐⭐ (4.7)

💰 Eng Qimmat Klublar:
1. Elite Gaming Hub - 55,000 so'm/soat
2. Pro Gaming Club Nukus - 50,000 so'm/soat
3. Victory Gaming Center - 50,000 so'm/soat
"""
        
        keyboard = [
            [InlineKeyboardButton("➕ Yangi Klub Qo'shish", callback_data='admin_add_club')],
            [InlineKeyboardButton("✏️ Klub O'zgartirish", callback_data='admin_edit_club')],
            [InlineKeyboardButton("🗑️ Klub O'chirish", callback_data='admin_delete_club')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_bookings_management(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show bookings management"""
        text = """
📅 *BRON QILISHLAR BOSHQARUVI*

Bu kuni Bron Qilishlar: 45

📊 Holatlar:
✅ Tasdiqlandi: 32
⏳ Kutilmoqda: 8
❌ Bekor Qilindi: 5

🏆 Eng Mashhur Klublar (Bu kuni):
1. Pro Gaming Club Nukus - 12 bron
2. Elite Gaming Hub - 10 bron
3. Victory Gaming Center - 8 bron
"""
        
        keyboard = [
            [InlineKeyboardButton("📋 Barcha Bron Qilishlar", callback_data='admin_all_bookings')],
            [InlineKeyboardButton("⏳ Kutilmoqda Olanlar", callback_data='admin_pending_bookings')],
            [InlineKeyboardButton("✅ Tasdiqlanganlar", callback_data='admin_confirmed_bookings')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_payments_management(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show payments management"""
        text = """
💰 *TO'LOV BOSHQARUVI*

Bu kuni To'lovlar: 35

📊 To'lov Holati:
✅ To'landi: 32
⏳ Jarayonda: 2
❌ Bajarilmadi: 1

💵 Bu Kuni Daromadi: 1,450,000 so'm

🏆 Eng Ko'p To'lov:
1. Card to'lov - 2,100,000 so'm
2. Payme - 950,000 so'm
3. Click - 780,000 so'm
"""
        
        keyboard = [
            [InlineKeyboardButton("📋 Barcha To'lovlar", callback_data='admin_all_payments')],
            [InlineKeyboardButton("✅ Muvaffaqiyatli", callback_data='admin_success_payments')],
            [InlineKeyboardButton("❌ Bajarilmagan", callback_data='admin_failed_payments')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_notifications_management(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show notifications management"""
        text = """
📬 *XABARNOMALAR BOSHQARUVI*

Yuborilgan Xabarnomalar (Bu kuni): 156

📊 Xabarnoma Turlari:
📅 Bron Tasdiqlash: 45
💳 To'lov Uchun: 38
🔔 Eslatma: 52
🎁 Aktsiya: 21

📈 O'qilgan: 120 (77%)
📭 O'qilmagan: 36 (23%)

🎯 Keyingi Yuborish Vaqti: 18:00
"""
        
        keyboard = [
            [InlineKeyboardButton("📤 Yangi Xabar Yuborish", callback_data='admin_send_notification')],
            [InlineKeyboardButton("📋 Yuborilgan Xabarlar", callback_data='admin_sent_notifications')],
            [InlineKeyboardButton("⏱️ Jadvalga Quyish", callback_data='admin_schedule_notification')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
    
    @staticmethod
    async def show_settings(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Show admin settings"""
        text = """
⚙️ *ADMIN SOZLAMALARI*

🔐 Xavfsizlik:
• Admin Parolini O'zgartirish
• Login Tarixini Ko'rish
• Session Boshqaruvi

📱 Platform:
• Texniki Xizmat
• API Holati
• Database Kuzatuvi
• Disk Joy: 85%

🌍 Til va Mintaqa:
• Faol Tillar: UZ, RU, EN, QR
• Vaqt Zonasi: UTC+5

📊 Backup:
• Oxirgi Backup: 2025-11-25 23:00
• Avtomatik Backup: ✅ Faol
"""
        
        keyboard = [
            [InlineKeyboardButton("🔐 Xavfsizlik", callback_data='admin_security')],
            [InlineKeyboardButton("💾 Backup", callback_data='admin_backup')],
            [InlineKeyboardButton("🌍 Mintaqa", callback_data='admin_region')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.edit_message_text(text, reply_markup=reply_markup,
                                                      parse_mode=ParseMode.MARKDOWN)
