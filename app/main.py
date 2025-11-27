from fastapi import FastAPI
from pydantic import BaseModel
from app.chatbot import run_chatbot          #we used __init__.py so our app-folder can allow to import 

app = FastAPI()

class ChatbotRequest(BaseModel):
    message: str

@app.post("/chatbot")
def chatbot(request: ChatbotRequest):
    response = run_chatbot(request.message)
    return {"response": response}
