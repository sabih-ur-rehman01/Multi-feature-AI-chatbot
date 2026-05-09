# Multi-feature-AI-chatbot
A multi-feature AI chatbot using Streamlit, LangChain, and Groq LLM with voice interaction, translation, role-based assistance, Q&amp;A system, and chat history support.
# Multi-Feature AI Chatbot

A powerful AI chatbot application built using **Python**, **Streamlit**, **LangChain**, and **Groq LLM**.

This application combines multiple intelligent features into one platform including:

- 💬 AI Chatbot
- 🌍 Language Translator
- 🎤 Voice Input
- 🔊 Text-to-Speech
- 🧠 Role-Based AI Assistant
- 📚 Q&A System
- 📝 Chat History

---

# Features

## Chatbot Mode
- AI conversation system
- Role-based responses
- Chat memory support
- Voice-enabled interaction

## Translator Mode
- Translate text into multiple languages
- Audio playback of translated text

## Q&A System
- Ask direct questions
- AI-generated answers with speech output

## Voice Features
- Speech-to-Text input
- Text-to-Speech responses

## Smart Role Detection
Supports multiple AI personalities:

- 👨‍⚕️ Medical Assistant
- 👨‍🏫 Teacher
- 👨‍💻 Coding Assistant
- ⚖️ Legal Assistant

---

# Technologies Used

- Python
- Streamlit
- LangChain
- Groq API
- SpeechRecognition
- gTTS
- deep-translator
- dotenv

---

# ⚙️ Installation

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

##  Create .env File

```env
GROQ_API_KEY=your_api_key_here
```

---

##  Run Application

```bash
streamlit run app.py
```

---

# Supported Languages

- English
- Urdu
- French
- German
- Spanish
- Chinese
- Arabic
- Hindi
- Turkish
- Russian
- Japanese
- Korean

---

# How It Works

1. User selects chatbot mode
2. User types or speaks input
3. AI detects role automatically
4. Groq LLM generates response
5. Response is translated if needed
6. Audio response is generated
7. Chat history is saved

---

# 📜 License

This project is licensed under the MIT License.
