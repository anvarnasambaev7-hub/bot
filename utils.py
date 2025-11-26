#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advanced utilities and helpers for Game Time Arena Bot
"""

import hashlib
import uuid
from datetime import datetime, timedelta
from typing import Optional, Dict, List

class BookingManager:
    """Manage bookings"""
    
    @staticmethod
    def generate_booking_id(user_id: int) -> str:
        """Generate unique booking ID"""
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        return f"BRN_{user_id}_{timestamp}_{unique_id}"
    
    @staticmethod
    def calculate_price(base_price: float, hours: int = 2, discount: float = 0) -> float:
        """Calculate total booking price"""
        total = base_price * hours
        if discount > 0:
            total = total * (1 - discount / 100)
        return round(total, 0)
    
    @staticmethod
    def get_available_slots(booked_slots: List[str]) -> List[str]:
        """Get available time slots"""
        all_slots = [
            "08:00-10:00", "10:00-12:00", "12:00-14:00", "14:00-16:00",
            "16:00-18:00", "18:00-20:00", "20:00-22:00", "22:00-00:00"
        ]
        return [slot for slot in all_slots if slot not in booked_slots]

class UserManager:
    """Manage users"""
    
    @staticmethod
    def hash_phone(phone: str) -> str:
        """Hash phone number for privacy"""
        return hashlib.sha256(phone.encode()).hexdigest()[:8]
    
    @staticmethod
    def validate_phone(phone: str) -> bool:
        """Validate phone number"""
        phone = phone.replace(" ", "").replace("-", "").replace("+", "")
        return len(phone) >= 10 and phone.isdigit()
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

class NotificationManager:
    """Manage notifications"""
    
    NOTIFICATION_TYPES = {
        "booking_confirmed": "✅ Bron tasdiqlandi",
        "booking_cancelled": "❌ Bron bekor qilindi",
        "payment_received": "💳 To'lov qabul qilindi",
        "payment_failed": "❌ To'lov bajarilmadi",
        "reminder": "🔔 Eslatma",
        "promotional": "🎁 Aktsiya",
    }
    
    @staticmethod
    def generate_notification_id() -> str:
        """Generate notification ID"""
        return f"NOTIF_{uuid.uuid4().hex[:8]}"
    
    @staticmethod
    def create_booking_notification(booking_id: str, club_name: str, 
                                   booking_date: str, booking_time: str) -> str:
        """Create booking confirmation notification"""
        return f"""
✅ *Bron Tasdiqlandi*

🎮 Klub: {club_name}
📅 Sana: {booking_date}
⏰ Vaqt: {booking_time}
📋 Bron ID: {booking_id}

Klubga 15 daqiqa oldin kelish tavsiya etiladi.
"""
    
    @staticmethod
    def create_payment_notification(booking_id: str, amount: float) -> str:
        """Create payment notification"""
        return f"""
💳 *To'lov Talab Qilindi*

📋 Bron: {booking_id}
💰 Summa: {amount:,.0f} so'm

[To'lovni Amalga Oshirish](https://pay.gametimearena.uz/{booking_id})
"""
    
    @staticmethod
    def create_reminder_notification(club_name: str, booking_time: str) -> str:
        """Create reminder notification"""
        return f"""
🔔 *Eslatma*

🎮 {club_name}
⏰ {booking_time} da siz kutilmoqdasiz!

Vaqtida kelishni unutmang!
"""

class StatisticsManager:
    """Manage statistics"""
    
    @staticmethod
    def calculate_average_rating(ratings: List[float]) -> float:
        """Calculate average rating"""
        if not ratings:
            return 0
        return round(sum(ratings) / len(ratings), 1)
    
    @staticmethod
    def get_booking_stats(bookings: List[Dict]) -> Dict:
        """Get booking statistics"""
        stats = {
            "total_bookings": len(bookings),
            "confirmed": len([b for b in bookings if b.get("status") == "confirmed"]),
            "pending": len([b for b in bookings if b.get("status") == "pending"]),
            "cancelled": len([b for b in bookings if b.get("status") == "cancelled"]),
            "completed": len([b for b in bookings if b.get("status") == "completed"]),
        }
        return stats
    
    @staticmethod
    def get_revenue_stats(bookings: List[Dict]) -> Dict:
        """Get revenue statistics"""
        total_revenue = sum([b.get("total_price", 0) for b in bookings 
                            if b.get("payment_status") == "paid"])
        pending_revenue = sum([b.get("total_price", 0) for b in bookings 
                              if b.get("payment_status") == "pending"])
        
        return {
            "total_revenue": total_revenue,
            "pending_revenue": pending_revenue,
            "average_booking_value": total_revenue / len(bookings) if bookings else 0
        }

class TextFormatter:
    """Format text for messages"""
    
    @staticmethod
    def format_price(price: float, currency: str = "so'm") -> str:
        """Format price"""
        return f"{price:,.0f} {currency}"
    
    @staticmethod
    def format_date(date_str: str) -> str:
        """Format date"""
        try:
            date = datetime.fromisoformat(date_str)
            return date.strftime("%d.%m.%Y")
        except:
            return date_str
    
    @staticmethod
    def format_time(time_str: str) -> str:
        """Format time"""
        return time_str if time_str else "Noma'lum"
    
    @staticmethod
    def create_club_card(club: Dict) -> str:
        """Create club information card"""
        text = f"""
🎮 *{club.get('name', 'Noma\'lum')}*

📍 {club.get('city', 'Noma\'lum')}
⭐ Rating: {club.get('rating', 0)}/5.0
💰 Narx: {TextFormatter.format_price(club.get('price', 0))}

*O'yinlar:*
{', '.join(club.get('games', []))}

📞 {club.get('phone', 'Noma\'lum')}
🕐 {club.get('hours', 'Noma\'lum')}
"""
        return text

class Validator:
    """Validate user inputs"""
    
    @staticmethod
    def validate_date(date_str: str) -> bool:
        """Validate date format (DD.MM.YYYY)"""
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_time_slot(time_slot: str) -> bool:
        """Validate time slot format (HH:MM-HH:MM)"""
        import re
        pattern = r'^\d{2}:\d{2}-\d{2}:\d{2}$'
        return re.match(pattern, time_slot) is not None
    
    @staticmethod
    def is_future_date(date_str: str) -> bool:
        """Check if date is in future"""
        try:
            date = datetime.strptime(date_str, "%d.%m.%Y")
            return date.date() > datetime.now().date()
        except ValueError:
            return False

# Export utilities
__all__ = [
    'BookingManager',
    'UserManager',
    'NotificationManager',
    'StatisticsManager',
    'TextFormatter',
    'Validator'
]
