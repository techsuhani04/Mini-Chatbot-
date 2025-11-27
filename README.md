
# 🧠 Mini Chatbot using FastAPI, Groq API & LangChain PromptTemplate

This project implements a simple chatbot that takes a user message, formats it using a prompt template, and sends it to Groq's LLaMA3-8B model to generate a meaningful response.

---

## ✅ Features

- ⚡ FastAPI-based backend with `/chatbot` route
- 🔐 Secure Groq API integration via `.env`
- 🧠 Uses **LangChain PromptTemplate** for dynamic input substitution
- 📄 Prompt is loaded from an external file (`chatbot_prompt.txt`)
- 🧪 Fully testable using **Swagger UI**

---

## 🗂️ Project Structure

```
langchain_fastapi_app/
│
├── .env                      # Contains your GROQ_API_KEY(not committed)
├── requirements.txt          # Project dependencies
│
├── app/
│   ├── __init__.py
│   ├── main.py               # FastAPI app and API route
│   ├── config.py             # Handles environment loading
│   ├── chatbot.py            # Logic using LangChain PromptTemplate
│   ├── prompts/
│   │   └── chatbot_prompt.txt  # Text file with prompt and {user_message} placeholder
│   └── data/                 # Placeholder for future doc-QA use
```

---

## ⚙️ How It Works

1. User sends a POST request to `/chatbot` with a `message` field.
2. The system loads a text template from `prompts/chatbot_prompt.txt`.
3. The `{user_message}` placeholder in the template is filled using LangChain's `PromptTemplate`.
4. The completed prompt is passed to Groq’s LLaMA3-8B model.
5. The model response is returned as a plain text message.

---

## 🔄 Testing in Swagger UI

FastAPI provides Swagger UI for easy API testing.

### ▶️ Steps:

1. **Start the server:**
   ```bash
   uvicorn app.main:app --reload
   ```

2. **Visit Swagger UI:**
   ```
   http://127.0.0.1:8000/docs
   ```

3. **Test `/chatbot` route** with a sample input.

---

### 📤 Sample Request (in Swagger UI):
```json
{
  "message": "Explain quantum computing in simple terms."
}
```

### 📥 Sample Response:
```json
{
  "response": "Quantum computing uses the principles of quantum mechanics..."
}
```

---

## 💡 Note

The frontend (Streamlit) will be added soon.  
Until then, use **Swagger UI** for interaction and testing.

---
## Future Version
- Add document-based Q&A (LangChain chains)
- Save and retrieve chat history (context-aware)
- Deploy on HuggingFace/Render

> 📅 Last Updated: July 10, 2025