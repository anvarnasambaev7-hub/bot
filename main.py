#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Professional Telegram Bot - Game Time Arena
Gaming club booking system with real-time notifications
"""

import os
import json
import logging
from datetime import datetime
from dotenv import load_dotenv
from telegram import (
    Update, InlineKeyboardButton, InlineKeyboardMarkup, 
    KeyboardButton, ReplyKeyboardMarkup, ReplyKeyboardRemove,
    ParseMode, ChatAction
)
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ConversationHandler, filters, ContextTypes, JobQueue
)

# Load environment variables
load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Conversation states
(HOME, VIEW_CLUBS, BOOKING_PROCESS, PAYMENT, 
 USER_PROFILE, CLUB_DETAILS, REVIEWS, ADMIN_PANEL) = range(8)

# In-memory database (In production, use proper database)
users_db = {}
bookings_db = {}
clubs_data = {
    "nukus_1": {"name": "Pro Gaming Club Nukus", "city": "Nukus", "rating": 4.8, "price": "50,000", "games": ["DOTA 2", "CS2", "VALORANT"]},
    "nukus_2": {"name": "Arena X Gaming", "city": "Nukus", "rating": 4.5, "price": "45,000", "games": ["CS2", "PUBG"]},
    "xojeli_1": {"name": "Elite Gaming Hub", "city": "Xo'jeli", "rating": 4.9, "price": "55,000", "games": ["DOTA 2", "CS2", "VALORANT"]},
    "tortkol_1": {"name": "Victory Gaming Center", "city": "To'rtko'l", "rating": 4.7, "price": "50,000", "games": ["VALORANT", "PUBG"]},
    "bozatov_1": {"name": "Champion Gaming Zone", "city": "Bo'zatov", "rating": 4.6, "price": "48,000", "games": ["DOTA 2", "CS2"]},
}

class GameTimeBot:
    """Main Bot Class"""
    
    @staticmethod
    async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Start command handler"""
        user = update.effective_user
        user_id = user.id
        
        # Store user in database
        users_db[user_id] = {
            "first_name": user.first_name,
            "username": user.username,
            "user_id": user_id,
            "joined": datetime.now().isoformat()
        }
        
        welcome_text = f"""
🎮 *Xush kelibsiz Game Time Arena Telegram Bot-ga!*

Qoraqalpoq'istondagi eng yaxshi gaming klublarini topish va bron qilish uchun bu botdan foydalaning.

*Asosiy Imkoniyatlar:*
• 🏆 Gaming klublarini ko'rish
• 📅 Real vaqtda bron qilish
• 💰 Pul to'lash (integratsiya)
• ⭐ Ratinglar va sharhlar
• 👤 Profil boshqaruvi
• 🔔 Xabarnomalar

Pastdagi tugmalardan birini tanlang:
"""
        
        keyboard = [
            [InlineKeyboardButton("🎮 Klublarni Ko'rish", callback_data='view_clubs')],
            [InlineKeyboardButton("📅 Mening Bron Qilishlarim", callback_data='my_bookings')],
            [InlineKeyboardButton("👤 Profil", callback_data='profile')],
            [InlineKeyboardButton("ℹ️ Biz Haqimizda", callback_data='about')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return HOME
    
    @staticmethod
    async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Callback button handler"""
        query = update.callback_query
        await query.answer()
        
        if query.data == 'view_clubs':
            return await GameTimeBot.show_clubs(query, context)
        elif query.data == 'my_bookings':
            return await GameTimeBot.show_bookings(query, context)
        elif query.data == 'profile':
            return await GameTimeBot.show_profile(query, context)
        elif query.data == 'about':
            return await GameTimeBot.show_about(query, context)
        elif query.data.startswith('club_'):
            return await GameTimeBot.show_club_details(query, context)
        elif query.data.startswith('book_'):
            return await GameTimeBot.start_booking(query, context)
        elif query.data == 'back_home':
            return await GameTimeBot.back_to_home(query, context)
    
    @staticmethod
    async def show_clubs(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Show all clubs"""
        cities = {}
        for club_id, club_info in clubs_data.items():
            city = club_info["city"]
            if city not in cities:
                cities[city] = []
            cities[city].append((club_id, club_info))
        
        text = "🏆 *Qoraqalpoq'istondagi Gaming Klublar*\n\n"
        text += "Hudud tanlang:\n"
        
        keyboard = []
        for city in sorted(cities.keys()):
            keyboard.append([InlineKeyboardButton(f"📍 {city} ({len(cities[city])} klub)", 
                                                  callback_data=f'city_{city}')])
        
        keyboard.append([InlineKeyboardButton("🏠 Bosh Sahifa", callback_data='back_home')])
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return VIEW_CLUBS
    
    @staticmethod
    async def show_club_details(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Show detailed club information"""
        club_id = query.data.split('_', 1)[1]
        
        if club_id not in clubs_data:
            await query.edit_message_text("❌ Klub topilmadi!")
            return VIEW_CLUBS
        
        club = clubs_data[club_id]
        
        text = f"""
🎮 *{club['name']}*

📍 Shahar: {club['city']}
⭐ Rating: {club['rating']}/5.0
💰 Narx: {club['price']} so'm/soat
🎯 O'yinlar: {', '.join(club['games'])}

*Tavsif:*
Qoraqalpoq'istondagi eng yaxshi gaming klub. Zamonaviy kompyuterlar, 
yuqori tezlik internet, professional trainer, va qulay muhit.

*Qo'shimcha Xizmatlar:*
✓ Bepul Wi-Fi (1 Gbps)
✓ Ovqat va ichimliklar
✓ Nofroq vaqti
✓ Tournament qo'shilish
✓ 24/7 Security
"""
        
        keyboard = [
            [InlineKeyboardButton("📅 Bron Qilish", callback_data=f'book_{club_id}')],
            [InlineKeyboardButton("⭐ Sharhlarni Ko'rish", callback_data=f'reviews_{club_id}')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='view_clubs')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return CLUB_DETAILS
    
    @staticmethod
    async def start_booking(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Start booking process"""
        club_id = query.data.split('_', 1)[1]
        context.user_data['booking_club_id'] = club_id
        club = clubs_data[club_id]
        
        text = f"""
📅 *{club['name']}* uchun Bron

Iltimos, qaysi sana uchun bron qilmoqchisiz?
(Formatda: DD.MM.YYYY)

Misol: 25.11.2025
"""
        
        keyboard = [
            [InlineKeyboardButton("🔙 Orqaga", callback_data='back_home')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return BOOKING_PROCESS
    
    @staticmethod
    async def handle_booking_date(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Handle booking date input"""
        date_input = update.message.text.strip()
        
        try:
            booking_date = datetime.strptime(date_input, "%d.%m.%Y")
            context.user_data['booking_date'] = booking_date.isoformat()
            
            text = """
⏰ *Bron Vaqti*

Quyidagi vaqtlardan birini tanlang:

08:00 - 10:00
10:00 - 12:00
12:00 - 14:00
14:00 - 16:00
16:00 - 18:00
18:00 - 20:00
20:00 - 22:00
"""
            
            keyboard = [
                [InlineKeyboardButton("08:00-10:00", callback_data='time_08:00')],
                [InlineKeyboardButton("10:00-12:00", callback_data='time_10:00')],
                [InlineKeyboardButton("12:00-14:00", callback_data='time_12:00')],
                [InlineKeyboardButton("14:00-16:00", callback_data='time_14:00')],
                [InlineKeyboardButton("16:00-18:00", callback_data='time_16:00')],
                [InlineKeyboardButton("18:00-20:00", callback_data='time_18:00')],
                [InlineKeyboardButton("20:00-22:00", callback_data='time_20:00')],
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        except ValueError:
            await update.message.reply_text("❌ Noto'g'ri format! DD.MM.YYYY formatida kiriting.\n\nMisol: 25.11.2025")
        
        return BOOKING_PROCESS
    
    @staticmethod
    async def confirm_booking(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Confirm and save booking"""
        time_input = query.data.split('_', 1)[1]
        context.user_data['booking_time'] = time_input
        
        club_id = context.user_data.get('booking_club_id')
        booking_date = context.user_data.get('booking_date')
        booking_time = context.user_data.get('booking_time')
        
        if not all([club_id, booking_date, booking_time]):
            await query.answer("❌ Ma'lumot to'liqmas!", show_alert=True)
            return HOME
        
        club = clubs_data[club_id]
        booking_id = f"BRN_{query.from_user.id}_{len(bookings_db) + 1}"
        
        bookings_db[booking_id] = {
            "user_id": query.from_user.id,
            "club_id": club_id,
            "date": booking_date,
            "time": booking_time,
            "status": "pending",
            "created": datetime.now().isoformat()
        }
        
        text = f"""
✅ *Bron Muvaffaqiyatli Yaratildi!*

📋 Bron Raqami: `{booking_id}`
🎮 Klub: {club['name']}
📅 Sana: {booking_date}
⏰ Vaqt: {booking_time}
💰 Narx: {club['price']} so'm

*Status:* ⏳ Tasdiqlanish Kutilmoqda

*Keyingi Bosqichlar:*
1. Pul to'lash (Online integratsiya)
2. Tasdiqlash
3. Klub bilan bog'lanish
4. Bron qilish

🔗 [To'lovni Amalga Oshirish](https://example.com/pay/{booking_id})
"""
        
        keyboard = [
            [InlineKeyboardButton("💳 To'lash", callback_data=f'payment_{booking_id}')],
            [InlineKeyboardButton("🏠 Bosh Sahifa", callback_data='back_home')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return PAYMENT
    
    @staticmethod
    async def show_bookings(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Show user's bookings"""
        user_id = query.from_user.id
        user_bookings = [b for b in bookings_db.values() if b['user_id'] == user_id]
        
        if not user_bookings:
            text = "📭 *Sizning bronga qilishlaringiz yo'q*\n\n[Yangi bron qilish uchun klublarni ko'rish]()"
            keyboard = [[InlineKeyboardButton("🎮 Klublarni Ko'rish", callback_data='view_clubs')]]
        else:
            text = "📅 *Mening Bron Qilishlarim*\n\n"
            for idx, booking in enumerate(user_bookings, 1):
                club = clubs_data[booking['club_id']]
                status_emoji = "✅" if booking['status'] == "confirmed" else "⏳"
                text += f"{status_emoji} {idx}. {club['name']}\n"
                text += f"   📅 {booking['date']} | ⏰ {booking['time']}\n"
                text += f"   Status: {booking['status']}\n\n"
            
            keyboard = []
        
        keyboard.append([InlineKeyboardButton("🏠 Bosh Sahifa", callback_data='back_home')])
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return HOME
    
    @staticmethod
    async def show_profile(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Show user profile"""
        user_id = query.from_user.id
        user = users_db.get(user_id, {})
        user_bookings = [b for b in bookings_db.values() if b['user_id'] == user_id]
        
        text = f"""
👤 *Profil Ma'lumotlari*

🆔 Foydalanuvchi: @{user.get('username', 'Noma\'lum')}
📝 Ism: {user.get('first_name', 'Noma\'lum')}
📅 Qo'shilgan: {user.get('joined', 'Noma\'lum')}
📊 Jami Bron: {len(user_bookings)}

💬 Aloqa:
📞 +998 (XX) XXX-XX-XX
📧 user@example.com

⚙️ Sozlamalar
"""
        
        keyboard = [
            [InlineKeyboardButton("✏️ O'zgartirilish", callback_data='edit_profile')],
            [InlineKeyboardButton("🔔 Xabarnomalar", callback_data='notifications')],
            [InlineKeyboardButton("🏠 Bosh Sahifa", callback_data='back_home')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return USER_PROFILE
    
    @staticmethod
    async def show_about(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Show about information"""
        text = """
ℹ️ *Game Time Arena Haqida*

🎮 *Biz Nima?*
Game Time Arena - Qoraqalpoq'istondagi eng yaxshi gaming platform. 
Siz o'yin o'ynash uchun eng yaxshi klublarni topishingiz va bron qilishingiz mumkin.

🏆 *Xususiyatlari:*
✓ Zamonaviy gaming klublari
✓ Yuqori tezlik internet
✓ Professional trainer
✓ Tournament lar
✓ 24/7 Qo'llab-quvvatlash

📍 *Hududlar:*
• Nukus
• Xo'jeli
• Beruniy
• To'rtko'l
• Bo'zatov
• Va boshqalar...

📧 *Bog'lanish:*
📞 +998 (61) 228-01-00
📧 info@gametimearena.uz
🌐 www.gametimearena.uz

🤝 Biz Telegram: @GameTimeArena_uz
"""
        
        keyboard = [
            [InlineKeyboardButton("🎮 Klublarni Ko'rish", callback_data='view_clubs')],
            [InlineKeyboardButton("🏠 Bosh Sahifa", callback_data='back_home')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return HOME
    
    @staticmethod
    async def back_to_home(query, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Go back to home"""
        text = """
🎮 *Game Time Arena Telegram Bot*

Pastdagi tugmalardan birini tanlang:
"""
        
        keyboard = [
            [InlineKeyboardButton("🎮 Klublarni Ko'rish", callback_data='view_clubs')],
            [InlineKeyboardButton("📅 Mening Bron Qilishlarim", callback_data='my_bookings')],
            [InlineKeyboardButton("👤 Profil", callback_data='profile')],
            [InlineKeyboardButton("ℹ️ Biz Haqimizda", callback_data='about')],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode=ParseMode.MARKDOWN)
        return HOME

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel conversation"""
    await update.message.reply_text("❌ Amaliyot bekor qilindi.")
    return ConversationHandler.END

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Error handler"""
    logger.error(f"Update {update} caused error {context.error}")
    if update.message:
        await update.message.reply_text("❌ Xatolik yuz berdi. Qaytadan harakat qiling.")

def main() -> None:
    """Start the bot"""
    application = Application.builder().token(TOKEN).build()
    
    # Handlers
    application.add_handler(CommandHandler("start", GameTimeBot.start))
    application.add_handler(CommandHandler("cancel", cancel))
    application.add_handler(CallbackQueryHandler(GameTimeBot.button_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, GameTimeBot.handle_booking_date))
    
    # Error handler
    application.add_error_handler(error_handler)
    
    logger.info("Bot ishga tushdi...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
