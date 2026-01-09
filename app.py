import streamlit as st
import json
import random
import string
import os
import base64
import time
import numpy as np
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.metrics.pairwise import cosine_similarity
import PIL.Image

# Download data NLTK
nltk.download('punkt')
    
icon_path = r"assets\images\bot1.png"
page_icon_config = "💰"

if os.path.exists(icon_path):
    try:
        page_icon_config = PIL.Image.open(icon_path)
    except Exception as e:
        print(f"Gagal memuat gambar: {e}")

st.set_page_config(
    page_title="UAS Chatbot Pegadaian",
    page_icon=page_icon_config,
    layout="wide"
)

# --- FUNGSI LOAD CSS EKSTERNAL ---
def local_css(file_name):
    if os.path.exists(file_name):
        with open(file_name) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    else:
        st.warning(f"File {file_name} tidak ditemukan! Tampilan mungkin berantakan.")

# Panggil fungsi CSS di sini
local_css(r"assets\css\style.css")

@st.cache_resource
def load_model_nltk_cosine(): 
    filename = r'data\dataset_gadai.json'
    if not os.path.exists(filename):
        st.error(f"File '{filename}' tidak ditemukan!")
        return None, None, None, None

    with open(filename, 'r') as file:
        data_chatbot = json.load(file)

    patterns = []
    tags = []
    tag_response_map = {}

    for intent in data_chatbot['penggadaian']:
        tag_response_map[intent['tag']] = intent['responses']
        for pattern in intent['patterns']:
            clean_pattern = pattern.lower() 
            patterns.append(clean_pattern)
            tags.append(intent['tag'])

    vectorizer = TfidfVectorizer(tokenizer=nltk.word_tokenize)
    train_vectors = vectorizer.fit_transform(patterns)
    model = SVC(kernel='linear', probability=True)
    model.fit(train_vectors, tags)
    
    return vectorizer, model, train_vectors, tag_response_map, tags

vectorizer, model, train_vectors, tag_response_map, all_tags = load_model_nltk_cosine()


def get_response(user_input, debug_mode=True):
    if model is None: return "Error: Model belum dimuat."

    clean_input = user_input.lower()
    input_vector = vectorizer.transform([clean_input])
    
    # Cosine Similarity
    similarities = cosine_similarity(input_vector, train_vectors)
    best_match_index = np.argmax(similarities)
    highest_score = similarities[0][best_match_index]
    predicted_tag = model.predict(input_vector)[0]

    if debug_mode:
        st.sidebar.markdown("### 🕵️ Analisis Bot")
        st.sidebar.text(f"Input: '{clean_input}'")
        st.sidebar.write(f"Skor Kemiripan: **{highest_score*100:.2f}%**")
        st.sidebar.progress(float(highest_score))
        st.sidebar.caption(f"Mirip kategori: {all_tags[best_match_index]}")

    # Threshold 0.2 (20%)
    if highest_score < 0.2: 
        return "Maaf, saya tidak paham maksud Anda. Silakan gunakan kata kunci yang relevan dengan Pegadaian."

    return random.choice(tag_response_map[predicted_tag])

def get_img_as_base64(file_path):
    if not os.path.exists(file_path): return None
    with open(file_path, "rb") as f: data = f.read()
    return base64.b64encode(data).decode()

# Load gambar ke memori sekali saja (biar tidak berat)
bot_icon_b64 = get_img_as_base64(r"assets\images\bot1.png") 
user_icon_b64 = get_img_as_base64(r"assets\images\user.png")

def render_chat_message(text, role):
    if role == "user":
        # === USER (Kanan) ===
        if user_icon_b64:
            avatar = f'<img src="data:image/png;base64,{user_icon_b64}" class="avatar-img mr-user">'
        else:
            avatar = '<div class="avatar-emoji mr-user">👤</div>'
        
        # Susunan: [Bubble] [Avatar] dalam row-reverse
        return f"""
        <div class="chat-row row-reverse">
            {avatar}
            <div class="chat-bubble bubble-user">{text}</div>
        </div>
        """
    else:
        # === BOT (Kiri) ===
        if bot_icon_b64:
            avatar = f'<img src="data:image/png;base64,{bot_icon_b64}" class="avatar-img mr-bot">'
        else:
            avatar = '<div class="avatar-emoji mr-bot">🤖</div>'
            
        # Susunan: [Avatar] [Bubble] dalam row-normal
        return f"""
        <div class="chat-row row-normal">
            {avatar}
            <div class="chat-bubble bubble-bot">{text}</div>
        </div>
        """

# --- SIDEBAR & HEADER ---
with st.sidebar:
    if os.path.exists(r"assets\images\foto3x4.jpg"):
        st.image(r"assets\images\foto3x4.jpg", width=100)
    st.title("Tugas UAS Chatbot")
    st.markdown("---")
    st.write("**Nama:** Roni Fitriandi Sinaga")
    st.write("**NIM:** 2510122000068")
    st.write("**Kelas:** 01MKMM002")
    st.markdown("---")
    debug_on = st.checkbox("Aktifkan Debug Mode", value=True)
    if st.button("🗑️ Hapus Chat"):
        st.session_state.messages = []
        st.rerun()

col1, col2 = st.columns([1, 8])
with col1:
    if os.path.exists(r"assets\images\bot.png"):
        st.image(r"assets\images\bot.png", width=80)
    else: st.header("💰")
with col2:
    st.title("Asisten Virtual Pegadaian")
    st.caption("Siap membantu gadai & investasi Anda")
st.markdown("---")

# --- AREA CHAT ---
if "messages" not in st.session_state:
    st.session_state.messages = []

chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        st.markdown(render_chat_message(message["content"], message["role"]), unsafe_allow_html=True)

# --- INPUT USER & TYPING EFFECT ---
if prompt := st.chat_input("Ketik pertanyaan Anda..."):
    # 1. User
    st.session_state.messages.append({"role": "user", "content": prompt})
    with chat_container:
        st.markdown(render_chat_message(prompt, "user"), unsafe_allow_html=True)

    # 2. Bot Response
    full_response = get_response(prompt, debug_mode=debug_on)
    
    # 3. Typing Effect
    with chat_container:
        message_placeholder = st.empty()
        partial_response = ""
        for chunk in full_response.split():
            partial_response += chunk + " "
            # Render ulang dengan CSS class
            message_placeholder.markdown(render_chat_message(partial_response + "▌", "assistant"), unsafe_allow_html=True)
            time.sleep(0.05)
            
        message_placeholder.markdown(render_chat_message(partial_response, "assistant"), unsafe_allow_html=True)

    st.session_state.messages.append({"role": "assistant", "content": full_response})