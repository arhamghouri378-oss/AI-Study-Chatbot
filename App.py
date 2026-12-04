import streamlit as st

st.set_page_config(page_title="GKS A-to-Z AI Expert", page_icon="🇰🇷")

st.title("🇰🇷 GKS Scholarship A-to-Z AI Expert")
st.caption("Developed by Arham Ghouri | Future AI & Robotics Engineer")
st.write("Assalam-o-Alaikum! Main aapka **Global Korea Scholarship (GKS)** A-to-Z Assistant hoon. Neeche kisi bhi topic par click karein ya apna sawal likhein!")

st.markdown("### 📌 A-to-Z GKS Quick Guide (Click Karein):")
col1, col2, col3 = st.columns(3)
btn_query = None

with col1:
    if st.button("🎓 GKS Kya Hai?"):
        btn_query = "gks kya hai"
    if st.button("📋 Eligibility"):
        btn_query = "eligibility"
    if st.button("🛤️ Best Track?"):
        btn_query = "best track"

with col2:
    if st.button("📝 Kaise Apply Karein?"):
        btn_query = "kaise apply karein"
    if st.button("📂 Documents"):
        btn_query = "documents"
    if st.button("⭐ Sab Se Important?"):
        btn_query = "important"

with col3:
    if st.button("✍️ Study Plan"):
        btn_query = "study plan"
    if st.button("✉️ Recommendation"):
        btn_query = "recommendation"
    if st.button("🎤 Interview & TOPIK"):
        btn_query = "interview topik"

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_prompt = st.chat_input("GKS ke baare mein A-to-Z kuch bhi poochhein...")
prompt = btn_query if btn_query else user_prompt

if prompt:
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    q = prompt.lower()

    if any(w in q for w in ["salam", "hello", "hi", "assalam"]):
        reply = "Wa-Alaikum-Assalam! 🇰🇷 Main GKS A-to-Z AI Expert hoon. Mujh se GKS ki eligibility, documents, apply karne ka tareeqa, Study Plan, Recommendation Letter, ya interview ke baare mein kuch bhi poochhein!"
    elif any(w in q for w in ["kya hai", "what is", "gks", "benefits", "stipend", "fayde", "hota"]):
        reply = "🎓 **GKS (Global Korea Scholarship) Kya Hai?**\nYeh South Korean government (NIIED) ki **100% Fully Funded** scholarship hai jo Bachelor's, Master's, aur PhD ke liye di jati hai.\n\n**Fayde (Benefits):**\n* **100% Tuition Fee:** Poori degree aur admission fee muft.\n* **1 Saal Korean Language:** Degree se pehle 1 saal Korean language course muft.\n* **Monthly Stipend:** Rehaish aur khane ke liye mahana wazifa (~900,000+ KRW UG aur ~1,000,000+ KRW PG ke liye).\n* **Airfare & Insurance:** Korea aane-jane ka ticket aur health insurance."
    elif any(w in q for w in ["eligibility", "marks", "age", "umar", "percentage", "gpa", "shart", "criteria"]):
        reply = "📋 **GKS Eligibility Criteria:**\n1. **Marks / GPA:** Pichli taleem mein kam az kam **80% marks** (ya equivalent CGPA) lazmi hai.\n2. **Umar (Age):** Bachelor's (UG) ke liye **25 saal se kam**, aur Master's/PhD ke liye **40 saal se kam**.\n3. **Nationality:** Applicant aur parents Korean citizen na hon.\n4. **Health:** Jismani aur zehni taur par sehatmand hon."
    elif any(w in q for w in ["best", "track", "embassy", "university track", "kaun sa"]):
        reply = "🛤️ **Apply Karne Ke 2 Tracks (Sirf Ek Chun Sakte Hain):**\n1. **Embassy Track:** Korean Embassy ke zariye apply karein. Is mein **3 universities** chun sakte hain.\n2. **University Track (Recommended):** Seedha kisi **1 university** ko documents bhej kar apply karein. Type B universities mein muqabla nisbatan kam hota hai aur selection ke chances zyada hote hain!"
    elif any(w in q for w in ["kaise apply", "apply", "process", "step", "deadline", "kab"]):
        reply = "📝 **Apply Karne Ka Tareeqa:**\n* **Timings:** Bachelor's (UG) har saal **September** mein aur Master's/PhD (PG) **February** mein khulti hai.\n* **Steps:** `studyinkorea.go.kr` se guidelines download karein -> Documents attest/apostille karwayein -> Forms, Personal Statement aur Study Plan likhein -> Embassy ya University ko courier (DHL/FedEx) karein -> Interview pass kar ke selection hasil karein."
    elif any(w in q for w in ["document", "kaghzat", "apostille", "ibcc", "mofa", "frc"]):
        reply = "📂 **Zaroori Documents Checklist:**\n1. GKS Application Form, Personal Statement, Study Plan, Applicant Agreement, Medical Assessment.\n2. **1 Recommendation Letter** (sealed envelope mein).\n3. Matric & Inter/Bachelor's ki sanad aur marksheets (**IBCC/HEC** attest + **MOFA Apostille**).\n4. Passport, Walidain ke CNIC, NADRA **FRC**, aur Birth Certificate (**MOFA Apostille**).\n5. Optional Bonus: IELTS/TOEFL, TOPIK, aur coding/awards certificates."
    elif any(w in q for w in ["recommendation", "letter", "teacher"]):
        reply = "✉️ **Recommendation Letter Guide:**\nTeacher ya principal se **band lifafe (sealed envelope)** mein letter lein jis ke flap par sign hon.\n\n**Sample:** *'I am pleased to recommend [Name] for the Global Korea Scholarship. Having taught [him/her], I have observed [his/her] dedication, analytical skills, and passion for technology. I strongly recommend [him/her] for GKS.'*"
    elif any(w in q for w in ["study plan", "personal statement", "sop", "essay"]):
        reply = "✍️ **Acha Study Plan Kaise Likhein?**\n1. **Language Plan:** 1 saal mein Korean seekh kar TOPIK Level 4+ lene ka plan likhein.\n2. **Goal of Study:** Apne major (AI/Computer Engineering) aur university chunne ki wajah likhein.\n3. **Future Plan:** Batayein ke graduation ke baad aap Pakistan mein healthcare, agriculture, ya technology ki tarraqi ke liye kya banayengi."
    elif any(w in q for w in ["important", "sab se", "selection", "secret", "tip", "zaroori"]):
        reply = "⭐ **Selection Mein Sab Se Important Kya Hai?**\n1. **Strong Story:** Personal Statement aur Study Plan unique aur wazeh ho.\n2. **Practical Skills:** Online certificates (Python, AI) aur chote projects.\n3. **Language Edge:** TOPIK 1/2 ya IELTS ke extra points.\n4. **Complete Documents:** Tamam Apostille stamps bilkul sahi hon."
    elif any(w in q for w in ["interview", "topik", "ielts", "language"]):
        reply = "🎤 **Interview, IELTS & TOPIK:**\n* **IELTS/TOPIK:** Lazmi nahi hain, lekin hon to extra bonus points milte hain!\n* **Interview Questions:** Introduce yourself, Why Korea & this university?, Why this major?, aur Future plan after graduation?"
    else:
        reply = "Main **GKS Scholarship** ke A-to-Z har topic par jawab de sakta hoon! Upar diye gaye buttons dabayein ya **Eligibility, Benefits, Tracks, Documents, Study Plan, Recommendation Letter, ya Interview** ke baare mein poochhein! 🇰🇷"

    with st.chat_message("assistant"):
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    
