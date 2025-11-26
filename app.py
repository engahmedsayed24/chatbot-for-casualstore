import streamlit as st
import requests

# ===================== CONFIG ===================== #
URL = "https://glabellar-lashaunda-nonreducibly.ngrok-free.dev/generate"  
API_KEY = "secret123"
headers = {"Authorization": f"Bearer {API_KEY}"}

# ===================== STREAMLIT UI ===================== #
st.set_page_config(page_title="Casual Shoes Store Bot 👟", page_icon="👟")

st.title("👟 Casual Shoes Store Chatbot")
st.write("اسأل اي حاجة تخص منتجات الأحذية، المقاسات، الأسعار، الشحن...")

# Initialize Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display existing messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("اكتب سؤالك هنا...")

# ===================== PROCESSING ===================== #
if user_input:
    # Show user message on UI
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Send to API
    payload = {"prompt": user_input}

    try:
        res = requests.post(URL, headers=headers, json=payload, timeout=60)
        bot_reply = res.json().get("response", "⚠ حصل خطأ من السيرفر.")
        bot_reply = bot_reply.split("Answer:")[-1]

    except Exception:
        bot_reply = "❌ مشكلة في الاتصال بـ API، حاول تاني."

    # Show bot response
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.markdown(bot_reply)

