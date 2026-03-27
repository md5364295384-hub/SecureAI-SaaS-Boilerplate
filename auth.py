import hashlib
import os

def get_password_hash(password):
    """تشفير كلمة المرور باستخدام SHA-256 (معيار عالمي)"""
    # نستخدم Salt لزيادة الأمان ومنع الهجمات
    salt = "US_MARKET_PROTECTION" 
    db_password = password + salt
    h = hashlib.sha256(db_password.encode())
    return h.hexdigest()

def verify_password(plain_password, hashed_password):
    """التحقق من كلمة المرور"""
    return get_password_hash(plain_password) == hashed_password

print("✅ Security Module Ready (Stable Mode)!")

