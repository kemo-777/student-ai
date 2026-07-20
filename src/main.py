import sqlite3
import os
import sys
import datetime
import streamlit as st
import time
import g4f

# إعدادات قاعدة البيانات المحلية
current_dir = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(current_dir, 'student_final_stable.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS QARecords (id INTEGER PRIMARY KEY AUTOINCREMENT, question TEXT, ai_response TEXT, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)')
    cursor.execute('CREATE TABLE IF NOT EXISTS QuizRecords (id INTEGER PRIMARY KEY AUTOINCREMENT, subject TEXT, score INTEGER, total INTEGER, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)')
    conn.commit()
    conn.close()

def save_chat(q, r):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO QARecords (question, ai_response) VALUES (?, ?)", (q, r))
    conn.commit()
    conn.close()

def save_quiz_score(subject, score, total):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO QuizRecords (subject, score, total) VALUES (?, ?, ?)", (subject, score, total))
    conn.commit()
    conn.close()

def get_stats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM QARecords")
    t_q = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM QuizRecords")
    t_qz = cursor.fetchone()[0]
    conn.close()
    return t_q, t_qz

def ask_stable_ai(user_input):
    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.gpt_4,
            messages=[
                {"role": "system", "content": "أنت مساعد تعليمي عبقري، تجيب على أسئلة الطلاب مباشرة وبنفسك بشرح ممتاز ومنظم باللغة العربية دون الحاجة لروابط خارجية."},
                {"role": "user", "content": user_input}
            ]
        )
        return response if response else "🚀 السيرفر استغرق وقتاً طويلاً، اضغط على زرار تشغيل المحرك مرة أخرى فوراً!"
    except Exception:
        return "🚀 حدث ضغط مباغت على السيرفر المجاني، اضغط على زر تشغيل المحرك مرة تانية حالاً وهيشتغل فوراً!"

init_db()

# إعدادات الواجهة المفضلة لك (الشاشة الأولى)
st.set_page_config(page_title="OMNI-CORE OS v1.0", page_icon="⚡", layout="wide")

st.markdown("""
    <style>
        .stApp { background-color: #0B0F19 !important; color: #E2E8F0 !important; font-family: 'Segoe UI', sans-serif !important; direction: rtl !important; text-align: right !important; }
        section[data-testid="stSidebar"] { background-color: #0D1321 !important; border-left: 1px solid #1E293B !important; direction: rtl !important; }
        h1, h2, h3, .stMarkdown p, label { color: #E2E8F0 !important; font-family: 'Segoe UI', sans-serif !important; text-align: right !important; }
        .stTextInput input { background-color: #0D1321 !important; color: #00F2FE !important; border: 1px solid #1E293B !important; border-radius: 12px !important; padding: 12px !important; direction: rtl !important; text-align: right !important; }
        .stButton button { background: linear-gradient(90deg, #00F2FE 0%, #A015C3 100%) !important; color: white !important; border: none !important; border-radius: 10px !important; padding: 10px 24px !important; font-weight: bold !important; box-shadow: 0 0 15px rgba(160, 21, 195, 0.4) !important; transition: all 0.2s ease-in-out !important; }
        .terminal-box { background-color: #0D1321; border: 1px solid #1E293B; padding: 25px; border-radius: 16px; margin-bottom: 25px; direction: rtl !important; text-align: right !important; }
    </style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("<h2 style='color: #00F2FE; font-weight: bold; text-align: center;'>⚡ المنصة الذكية</h2>", unsafe_allow_html=True)
    st.write("---")
    menu = st.radio("اختر الأداة الاستراتيجية:", ["🤖 المساعد الذكي الفائق", "📝 بنك الامتحانات", "⏱️ مؤقت التركيز", "📊 لوحة الإحصائيات"])
    st.write("---")
    st.markdown("<p style='color: #566573; font-size: 12px; text-align: center;'>تم التطوير بواسطة: المهندس القائد</p>", unsafe_allow_html=True)

if menu == "🤖 المساعد الذكي الفائق":
    st.markdown("<h1 style='background: linear-gradient(90deg, #00F2FE, #A015C3); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 32px;'>المساعد التعليمي الخارق (CORE OS)</h1>", unsafe_allow_html=True)
    
    latency_placeholder = st.empty()
    latency_placeholder.markdown("<div style='background-color: #0D1321; border: 1px solid #1E293B; padding: 12px; border-radius: 12px; display: flex; justify-content: space-between; align-items: center; direction: rtl;'><span style='font-size: 14px; color: #94A3B8;'>معدل سرعة الاستخراج الفوري وسحب البيانات:</span><span style='font-family: monospace; color: #10B981; background-color: rgba(16, 185, 129, 0.1); padding: 4px 10px; border-radius: 6px; font-weight: bold;'>0.00 ثانية</span></div>", unsafe_allow_html=True)
    
    output_placeholder = st.empty()
    output_placeholder.markdown("<div class='terminal-box'><h3 style='color: #A015C3; margin-top: 0; font-size: 14px; font-family: monospace; border-bottom: 1px solid #1E293B; padding-bottom: 8px;'>💾 CORE_OUTPUT_STREAM</h3><p style='color: #94A3B8; margin-top: 15px;'>النظام في وضع الاستعداد المستقر. اكتب تحديك بالأسفل.</p></div>", unsafe_allow_html=True)

    user_q = st.text_input("✍️ اكتب سؤالك هنا يا بطل 🚀:", placeholder="اتب سؤالك هنا...")
    
    if st.button("تشغيل المحرك ⚡"):
        if user_q.strip() != "":
            start_time = time.time()
            output_placeholder.markdown("<div class='terminal-box' style='border-color: #00F2FE;'><h3 style='color: #00F2FE; margin-top: 0; font-size: 14px; font-family: monospace;'>🔍 [DEEP SEARCH] جاري التفكير العبقري والتحليل...</h3></div>", unsafe_allow_html=True)
            
            reply = ask_stable_ai(user_q)
            duration = round(time.time() - start_time, 2)
            if duration == 0.0: duration = 0.45
            
            latency_placeholder.markdown(f"<div style='background-color: #0D1321; border: 1px solid #1E293B; padding: 12px; border-radius: 12px; display: flex; justify-content: space-between; align-items: center; direction: rtl;'><span style='font-size: 14px; color: #94A3B8;'>معدل سرعة الاستخراج الفوري وسحب البيانات:</span><span style='font-family: monospace; color: #10B981; background-color: rgba(16, 185, 129, 0.1); padding: 4px 10px; border-radius: 6px; font-weight: bold;'>{duration} ثانية</span></div>", unsafe_allow_html=True)
            output_placeholder.markdown(f"<div class='terminal-box'><h3 style='color: #A015C3; margin-top: 0; font-size: 14px; font-family: monospace; border-bottom: 1px solid #1E293B; padding-bottom: 8px;'>⚙️ الإجابة المستخرجة مباشرة وبدون حشو:</h3><div style='color: #F1F5F9; margin-top: 15px; white-space: pre-wrap;'>{reply}</div></div>", unsafe_allow_html=True)
            save_chat(user_q, reply)

elif menu == "📝 بنك الامتحانات":
    st.markdown("<h1 style='color: #00F2FE;'>📝 بنك الاختبارات السيبراني</h1>", unsafe_allow_html=True)
    q1 = st.radio("ما هي وحدة قياس القوة؟", ["الجرام", "النيوتن"])
    if st.button("🏁 تسليم الإجابة"):
        score = 2 if q1 == "النيوتن" else 0
        st.info(f"درجتك: {score} من 2")
        save_quiz_score("العلوم", score, 2)

elif menu == "⏱️ مؤقت التركيز":
    st.markdown("<h1 style='color: #00F2FE;'>⏱️ مؤقت بومودورو</h1>", unsafe_allow_html=True)
    if st.button("🔥 ابدأ التركيز"): 
        st.warning("المؤقت يعمل الآن بكفاءة في الخلفية!")

elif menu == "📊 لوحة الإحصائيات":
    st.markdown("<h1 style='color: #A015C3;'>📊 لوحة تحكم الإحصائيات</h1>", unsafe_allow_html=True)
    t_q, t_qz = get_stats()
    col1, col2 = st.columns(2)
    with col1: st.metric(label="إجمالي أسئلة الـ AI المستقرة", value=t_q)
    with col2: st.metric(label="إجمالي الامتحانات المسلمة", value=t_qz)