import streamlit as st
from qabot.bot import QABot


st.set_page_config(page_title="QABot GUI", page_icon="🤖")
st.title("QABot — simple AI Q&A")

st.write("Ask a question and the bot will answer. If you have `EURI_API_KEY` set in `.env`, it will use Euri; otherwise it will use the offline fallback.")

question = st.text_area("Your question", height=120)
if st.button("Ask"):
    if not question.strip():
        st.warning("Please type a question first.")
    else:
        with st.spinner("Thinking..."):
            bot = QABot()
            try:
                ans = bot.answer(question)
            except Exception as e:
                ans = f"Error: {e}"
        st.subheader("Answer")
        st.write(ans)
