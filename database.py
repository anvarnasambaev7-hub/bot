#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Database utilities for Game Time Arena Bot
"""

import sqlite3
import json
from datetime import datetime
from typing import Optional, Dict, List

class Database:
    """Database manager"""
    
    def __init__(self, db_path: str = "gametimearena.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self) -> None:
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                last_name TEXT,
                phone TEXT,
                email TEXT,
                joined_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_premium BOOLEAN DEFAULT 0,
                is_admin BOOLEAN DEFAULT 0,
                bio TEXT
            )
        ''')
        
        # Bookings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS bookings (
                booking_id TEXT PRIMARY KEY,
                user_id INTEGER,
                club_id TEXT,
                booking_date DATE,
                booking_time TEXT,
                hours INTEGER DEFAULT 2,
                total_price REAL,
                status TEXT DEFAULT 'pending',
                payment_status TEXT DEFAULT 'unpaid',
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        # Reviews table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS reviews (
                review_id TEXT PRIMARY KEY,
                user_id INTEGER,
                club_id TEXT,
                rating REAL,
                comment TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        # Payments table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS payments (
                payment_id TEXT PRIMARY KEY,
                booking_id TEXT,
                amount REAL,
                payment_method TEXT,
                status TEXT DEFAULT 'pending',
                transaction_id TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
            )
        ''')
        
        # Notifications table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notifications (
                notification_id TEXT PRIMARY KEY,
                user_id INTEGER,
                message TEXT,
                notification_type TEXT,
                is_read BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_user(self, user_id: int, username: str, first_name: str, last_name: str = None) -> bool:
        """Add new user"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO users (user_id, username, first_name, last_name)
                VALUES (?, ?, ?, ?)
            ''', (user_id, username, first_name, last_name))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding user: {e}")
            return False
        finally:
            conn.close()
    
    def add_booking(self, booking_id: str, user_id: int, club_id: str, 
                   booking_date: str, booking_time: str, total_price: float) -> bool:
        """Add new booking"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO bookings (booking_id, user_id, club_id, booking_date, 
                                     booking_time, total_price)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (booking_id, user_id, club_id, booking_date, booking_time, total_price))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding booking: {e}")
            return False
        finally:
            conn.close()
    
    def update_booking_status(self, booking_id: str, status: str) -> bool:
        """Update booking status"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('UPDATE bookings SET status = ? WHERE booking_id = ?', 
                         (status, booking_id))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating booking: {e}")
            return False
        finally:
            conn.close()
    
    def get_user_bookings(self, user_id: int) -> List[Dict]:
        """Get user's bookings"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM bookings WHERE user_id = ?', (user_id,))
            columns = [description[0] for description in cursor.description]
            bookings = [dict(zip(columns, row)) for row in cursor.fetchall()]
            return bookings
        except Exception as e:
            print(f"Error fetching bookings: {e}")
            return []
        finally:
            conn.close()
    
    def add_review(self, review_id: str, user_id: int, club_id: str, 
                  rating: float, comment: str) -> bool:
        """Add review"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO reviews (review_id, user_id, club_id, rating, comment)
                VALUES (?, ?, ?, ?, ?)
            ''', (review_id, user_id, club_id, rating, comment))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding review: {e}")
            return False
        finally:
            conn.close()
    
    def get_club_reviews(self, club_id: str) -> List[Dict]:
        """Get club reviews"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM reviews WHERE club_id = ?', (club_id,))
            columns = [description[0] for description in cursor.description]
            reviews = [dict(zip(columns, row)) for row in cursor.fetchall()]
            return reviews
        except Exception as e:
            print(f"Error fetching reviews: {e}")
            return []
        finally:
            conn.close()
    
    def add_notification(self, notification_id: str, user_id: int, 
                        message: str, notification_type: str) -> bool:
        """Add notification"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO notifications (notification_id, user_id, message, notification_type)
                VALUES (?, ?, ?, ?)
            ''', (notification_id, user_id, message, notification_type))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding notification: {e}")
            return False
        finally:
            conn.close()
    
    def get_unread_notifications(self, user_id: int) -> List[Dict]:
        """Get unread notifications"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM notifications WHERE user_id = ? AND is_read = 0', 
                          (user_id,))
            columns = [description[0] for description in cursor.description]
            notifications = [dict(zip(columns, row)) for row in cursor.fetchall()]
            return notifications
        except Exception as e:
            print(f"Error fetching notifications: {e}")
            return []
        finally:
            conn.close()

# Initialize database
db = Database()
