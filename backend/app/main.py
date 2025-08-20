from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.utils import get_llm_response

app = FastAPI()

# CORS əlavə et ki, frontend rahat qoşula bilsin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "RAG Chatbot Backend is running 🚀"}

@app.post("/chat")
async def chat(request: Request):
    try:
        data = await request.json()
        user_message = data.get("text", "")
        if not user_message:
            return {"reply": "Mesaj boşdur ❌"}
        llm_reply = get_llm_response(user_message)
        return {"reply": llm_reply}
    except Exception as e:
        return {"reply": f"Xəta: {str(e)}"}
