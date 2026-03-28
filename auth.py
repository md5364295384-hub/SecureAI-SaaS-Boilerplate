import sqlite3
import hashlib

# إنشاء قاعدة البيانات والجدول إذا لم يكونوا موجودين
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT PRIMARY KEY, password TEXT)''')
    conn.commit()
    conn.close()

# تشفير كلمة المرور
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# تسجيل مستخدم جديد في القاعدة
def register_user(username, password):
    try:
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        hashed_pw = hash_password(password)
        c.execute("INSERT INTO users VALUES (?, ?)", (username, hashed_pw))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False  # المستخدم موجود مسبقاً

# التحقق من بيانات الدخول
def verify_user(username, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    hashed_pw = hash_password(password)
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hashed_pw))
    result = c.fetchone()
    conn.close()
    return result is not None

# تشغيل التهيئة عند استدعاء الملف
init_db()
