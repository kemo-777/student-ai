from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import numpy as np

class StudentAI:
    def __init__(self):
        # 1. الداتا المنهجية اللي هندرب عليها الذكاء الاصطناعي بيدك
        self.training_sentences = [
            "مرحبا", "أهلاً", "السلام عليكم", "ازيك يا بوت",
            "ما هي عاصمة مصر", "فين عاصمة مصر", "إيه هي عاصمة جمهورية مصر العربية",
            "كيف تذاكر بذكاء", "نصيحة للمذاكرة", "طريقة لتنظيم الوقت والمذاكرة",
            "من هو مؤسس علم الجبر", "مين اللي عمل الجبر", "مؤسس علم الجبر والخوارزميات"
        ]
        
        # 2. تصنيف النوايا (الـ Labels) المقابلة للجمل
        self.training_labels = [
            "ترحيب", "ترحيب", "ترحيب", "ترحيب",
            "عاصمة_مصر", "عاصمة_مصر", "عاصمة_مصر",
            "نصيحة_مذاكرة", "نصيحة_مذاكرة", "نصيحة_مذاكرة",
            "مؤسس_الجبر", "مؤسس_الجبر", "مؤسس_الجبر"
        ]
        
        # 3. قاموس الإجابات المنهجية الثابتة
        self.responses = {
            "ترحيب": "أهلاً بك يا بطل! أنا مساعدك التعليمي الذكي، اسألني في المنهج.",
            "عاصمة_مصر": "عاصمة جمهورية مصر العربية هي مدينة القاهرة.",
            "نصيحة_مذاكرة": "أفضل طريقة للمذاكرة هي تقنية البومودورو (25 دقيقة مذاكرة و5 دقائق راحة لتجديد النشاط).",
            "مؤسس_الجبر": "مؤسس علم الجبر هو العالم المسلم محمد بن موسى الخوارزمي."
        }
        
        # 4. بناء أدوات تحويل النصوص لأرقام والموديل الرياضي
        self.vectorizer = TfidfVectorizer()
        self.model = MultinomialNB()
        self.train()

    def train(self):
        """تدريب الموديل الرياضي على البيانات بيدك"""
        X_train = self.vectorizer.fit_transform(self.training_sentences)
        y_train = np.array(self.training_labels)
        self.model.fit(X_train, y_train)

    def predict_response(self, user_input):
        """توقع الإجابة على سؤال الطالب الجديد"""
        # تحويل سؤال الطالب الجديد لأرقام
        user_vector = self.vectorizer.transform([user_input])
        # توقع النية
        predicted_label = self.model.predict(user_vector)[0]
        # إرجاع الرد المناسب من القاموس
        return self.responses[predicted_label]