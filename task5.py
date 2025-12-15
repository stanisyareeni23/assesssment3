
import streamlit as st
from groq import Groq
st.title("Chat Box")
client = Groq(api_key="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")

if "history" not in st.session_state:
    st.session_state.history = []
if st.button("Reset"):
    st.session_state.history = []
msgs = st.text_input("Your message")
if st.button("Send") and msgs:
    st.session_state.history.append(
        {"role": "user", "content": msgs})
    messages = [
        {"role": "system", "content": "Chat with the user simply."}]
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages)
    reply = response.choices[0].message.content
    st.session_state.history.append(
        {"role": "assistant", "content": reply})
for msg in st.session_state.history:
    if msg["role"] == "user":
        st.write(f"**You:** {msg['content']}")
    else:
        st.write(f"**Assistant:** {msg['content']}")
