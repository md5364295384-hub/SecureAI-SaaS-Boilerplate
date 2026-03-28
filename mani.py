from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from textblob import TextBlob
import auth

app = FastAPI()

# نموذج بيانات المستخدم
class User(BaseModel):
    username: str
    password: str

# مسار تسجيل مستخدم جديد
@app.post("/register")
def register(user: User):
    if auth.register_user(user.username, user.password):
        return {"message": f"User {user.username} registered successfully!"}
    raise HTTPException(status_code=400, detail="Username already exists")

# مسار تسجيل الدخول
@app.post("/login")
def login(user: User):
    if auth.verify_user(user.username, user.password):
        return {"status": "success", "message": "Welcome to SecureAI!"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# مسار تحليل النصوص بالذكاء الاصطناعي
@app.get("/analyze/{text}")
def analyze_text(text: str):
    # استخدام محرك TextBlob لتحليل المشاعر (Sentiment Analysis)
    blob = TextBlob(text)
    sentiment_score = blob.sentiment.polarity 
    
    # تحديد النتيجة بناءً على الرقم المستخرج
    if sentiment_score > 0.1:
        sentiment = "Positive"
    elif sentiment_score < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
        
    return {
        "text": text,
        "sentiment": sentiment,
        "precise_score": round(sentiment_score, 2),
        "engine": "SecureAI-V1",
        "status": "Verified"
    }
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
