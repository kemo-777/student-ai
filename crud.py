import sqlite3
import os

# تحديد مسار قاعدة البيانات تلقائياً جوه فولدر data بناءً على مكان الملف الحالي
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'data', 'student_data.db')

def init_db():
    """إنشاء الجداول في قاعدة البيانات لو مش موجودة"""
    # التأكد من إن فولدر data موجود، لو مش موجود هيتم إنشاؤه
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS QARecords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_question TEXT NOT NULL,
            ai_response TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def create_qa_record(question, response):
    """إضافة سؤال وإجابة جديدة (Create)"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO QARecords (student_question, ai_response) VALUES (?, ?)", 
        (question, response)
    )
    conn.commit()
    conn.close()
    print("✨ تم حفظ السؤال والإجابة في قاعدة البيانات بنجاح!")

def read_all_records():
    """جلب كل السجل المذكرات للأسئلة (Read)"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, student_question, ai_response, timestamp FROM QARecords ORDER BY timestamp DESC")
    records = cursor.fetchall()
    conn.close()
    return records

def delete_all_records():
    """مسح السجل بالكامل (Delete)"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM QARecords")
    conn.commit()
    conn.close()
    print("🗑️ تم مسح سجل المحادثات بالكامل!")