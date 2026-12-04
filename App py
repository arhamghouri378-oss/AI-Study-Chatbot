import streamlit as st

st.set_page_config(page_title="AI Study Assistant", page_icon="🤖")

st.title("🤖 AI Study & GKS Assistant")
st.write("Assalam-o-Alaikum! Mujh se **GKS**, **Korea**, **Robotics**, ya **Tips** ke baare mein poochhein.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Apna sawal yahan likhein..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    q = prompt.lower()
    if "gks" in q:
        reply = "🎓 **GKS Scholarship:** Yeh South Korea ki 100% fully funded scholarship hai. Is ke liye 80%+ marks aur acha Study Plan zaroori hai!"
    elif "korea" in q or "hanshin" in q or "ajou" in q:
        reply = "🇰🇷 **South Korea:** AI aur Robotics mein duniya ke top mumalik mein se hai. Hanshin aur Ajou University behtareen options hain."
    elif "robotics" in q:
        reply = "🦾 **Robotics:** Robotics seekhne ke liye Python, C++, aur Computer Engineering ki buniyad bohat madadgar hoti hai."
    elif "tips" in q:
        reply = "💡 **Study Tip:** Rozana 30 minute coding karein aur Korean language (TOPIK) ki practice zaroor karein!"
    else:
        reply = "Main abhi seekh raha hoon! Mujh se **GKS**, **Korea**, **Robotics**, ya **Tips** ke baare mein poochhein."

    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
