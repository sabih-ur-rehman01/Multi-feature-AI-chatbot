import streamlit as st
import os
from dotenv import load_dotenv
import uuid
import speech_recognition as sr
from gtts import gTTS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain_groq import ChatGroq
from deep_translator import GoogleTranslator

load_dotenv()
st.set_page_config(page_title="Custom_BOT", page_icon="🤖", layout="wide")
st.title("Custom_BOT")

Groq_api_key = os.getenv("GROQ_API_KEY")

if not Groq_api_key:
    st.error("GROQ_API_KEY missing")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "recent_chats" not in st.session_state:
    st.session_state.recent_chats = []

if "chat_id" not in st.session_state:
    st.session_state.chat_id = 0

if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory()

llm = ChatGroq(
    groq_api_key=Groq_api_key,
    model="openai/gpt-oss-120b"
)

if "chatbot" not in st.session_state:
    st.session_state.chatbot = ConversationChain(
        llm=llm,
        memory=st.session_state.memory
    )

chatbot = st.session_state.chatbot


def save_current_chat():
    if st.session_state.messages:
        chat_name = f"{len(st.session_state.recent_chats) + 1}. {(role_option)} "
        chat_uid = str(uuid.uuid4())

        st.session_state.recent_chats.append({
            "id": chat_uid,
            "name": chat_name,
            "messages": st.session_state.messages.copy()
        })

def text_to_speech(text, lang_code, chat_uid, msg_index):
    folder = f"audio/chat_{chat_uid}"
    os.makedirs(folder, exist_ok=True)
    file_path = f"{folder}/msg_{msg_index}.mp3"

    tts = gTTS(text=text, lang=lang_code)
    tts.save(file_path)
    return file_path

def text_to_speech2(text, lang_code):
    tts = gTTS(text=text, lang=lang_code)
    file_path = "output.mp3"
    tts.save(file_path)
    return file_path

def Chat_History():
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            if "audio" in msg:
                st.audio(msg["audio"])

recognizer = sr.Recognizer()

def voice_to_text():
    with sr.Microphone() as source:
        st.info("Listening...")
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)
    except:
        st.error("Voice not recognized")
        return ""

languages = {
        "English": "en",
        "Urdu": "ur",
        "French": "fr",
        "German": "de",
        "Spanish": "es",
        "Chinese": "zh-CN",
        "Arabic": "ar",
        "Hindi": "hi",
        "Turkish": "tr",
        "Russian": "ru",
        "Japanese": "ja",
        "Korean": "ko"
    }   
with st.sidebar.expander("⚙️ Settings"):

    selected_lang = st.selectbox(
        "Select Output Language",
        list(languages.keys())
    )

    feature = st.selectbox(
        "Choose Mode",
        ["Chatbot", "Translator", "Q&A System"]
    )
    role_option = st.selectbox(
    "Role",
    ["Auto","Medical","Teacher","Coding","Lawyer"]
    )
def clear_all():
    st.session_state.messages = []
    st.session_state.recent_chats = []
    st.session_state.chat_id = 0
    st.rerun()

def new_chat():
    save_current_chat()
    st.session_state.messages = []
    st.session_state.chat_id += 1
    st.rerun()

col1, col2 = st.sidebar.columns(2)

with col1:
    if st.button("Clear All"):
        st.warning("Are you sure?")
        col5, col6 = st.sidebar.columns(2)
        with col5:
            st.button("NO")
        with col6:
            if st.button("OK"):
                clear_all()

with col2:
    if st.button("New Chat"):
        new_chat()

st.sidebar.markdown("Recents")
for chat in st.session_state.recent_chats:
    if st.sidebar.button(chat["name"]):
        st.session_state.messages = chat["messages"]
        st.rerun()


def get_prompt(role):
    prompts = {
        "Medical": "You are a professional doctor. Give safe, general medical advice. Do not give dangerous prescriptions.",
        "Teacher": "You are a helpful teacher. Explain everything in simple, clear steps.",
        "Coding": "You are a senior software engineer. Give correct code with explanation.",
        "Lawyer": "You are a legal assistant. Provide general legal guidance, not official legal advice."
    }
    return prompts.get(role, "You are a helpful assistant.")

def Auto_detect_role(text):
    text = text.lower()

    if any(i in text for i in ["fever", "pain", "doctor", "medicine", "symptom",
    "headache", "cough", "cold", "infection", "treatment",
    "disease", "hospital", "injury", "vomiting", "nausea",
    "blood pressure", "diabetes", "health", "sick", "virus"]):
       return "Medical"

    if any(i in text for i in ["teach", "explain", "define", "what is", "why",
    "how", "lesson", "study", "meaning", "example",
    "homework", "student", "concept", "theory", "summarize",
    "describe", "education", "learn", "topic", "clarify"]):
       return "Teacher"

    if any(i in text for i in ["code", "python", "error", "bug", "program",
    "function", "variable", "debug", "script", "compile",
    "api", "database", "backend", "frontend", "loop",
    "array", "algorithm", "framework", "git", "exception"]):
       return "Coding"

    if any(i in text for i in ["law", "legal", "court", "rights", "case",
    "lawyer", "judge", "contract", "police", "crime",
    "bail", "arrest", "fine", "regulation", "act",
    "constitution", "justice", "lawsuit", "defense", "prosecution"]):
       return "Lawyer"



def run_chatbot():
    st.subheader("Chatbot Mode")
    st.markdown(f"{role_option}")
    Chat_History()
    col3, col4 = st.columns([9, 1])

    with col3:
        user_input = st.chat_input("Ask anything here..")

    with col4:
        mic_clicked = st.button("🎤")

    voice_input = voice_to_text() if mic_clicked else None
    final_input = user_input or voice_input

    if final_input:

        if role_option == "Auto":
            role = Auto_detect_role(final_input)
        else:
            role = role_option

        system_prompt = get_prompt(role)

        st.session_state.messages.append({"role": "user", "content": final_input})
        st.chat_message("user").write(final_input)

        prompt = ChatPromptTemplate.from_template("""
You are an professional AI assistant.

Role Instruction:
{system}

User Question:
{input}
""")

        chain = prompt | llm | StrOutputParser()
        response = chain.invoke({
            "system": system_prompt,
            "input": final_input
        })

        translated = GoogleTranslator(
            source="auto",
            target=languages[selected_lang]
        ).translate(response)

        msg_index = len(st.session_state.messages)

        audio_path = text_to_speech(
            translated,
            languages[selected_lang],
            st.session_state.chat_id,
            msg_index
        )

        st.chat_message("assistant").write(f"[{role}] {translated}")
        if audio_path:
                if st.button("🔊"):
                    st.audio(audio_path)

        st.session_state.messages.append({
            "role": "assistant",
            "content": translated,
            "audio": audio_path
        })

def run_translator():
    st.subheader("Translator")
    text = st.text_input("Ask anything here...")

    if st.button("Translate"):
        translated = GoogleTranslator(
            source="auto",
            target=languages[selected_lang]
        ).translate(text)

        st.success(translated)

        audio_file = text_to_speech2(translated, languages[selected_lang])
        audio_bytes = open(audio_file, 'rb').read()
        st.audio(audio_bytes, format='audio/mp3')  
       

def run_qa():
    st.subheader("Q&A")

    q = st.text_input("Ask question")

    if st.button("Get Answer"):
        response = llm.invoke(q).content
        st.write(response)
        audio_file = text_to_speech2(response, languages[selected_lang])
        audio_bytes = open(audio_file, 'rb').read()
        st.audio(audio_bytes, format='audio/mp3')  

if feature == "Chatbot":
    run_chatbot()
elif feature == "Translator":
    run_translator()
elif feature == "Q&A System":
    run_qa()

st.sidebar.markdown("---")
st.sidebar.write("Made with ❤️ using Streamlit")