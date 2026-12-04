import streamlit as st

st.set_page_config(page_title="GKS A-to-Z AI Expert", page_icon="🇰🇷")

st.title("🇰🇷 GKS Scholarship A-to-Z AI Expert")
st.caption("Developed by Arham Ghouri | Future AI & Robotics Engineer")
st.write("Assalam-o-Alaikum! Main aapka **Global Korea Scholarship (GKS)** A-to-Z Assistant hoon. Neeche kisi bhi topic par click karein ya apna sawal likhein!")

# Quick Topic Buttons (A to Z Guide)
st.markdown("### 📌 A-to-Z GKS Quick Guide (Click Karein):")
col1, col2, col3 = st.columns(3)
btn_query = None

with col1:
    if st.button("🎓 GKS Kya Hai?"):
        btn_query = "gks kya hai"
    if st.button("📋 Eligibility"):
        btn_query = "eligibility"
    if st.button("🛤️ Kaun Sa Track Best?"):
        btn_query = "best track"

with col2:
    if st.button("📝 Kaise Apply Karein?"):
        btn_query = "kaise apply karein"
    if st.button("📂 Zaroori Documents"):
        btn_query = "documents"
    if st.button("⭐ Sab Se Important Kya?"):
        btn_query = "sab se important kya hai"

with col3:
    if st.button("✍️ Study Plan Sample"):
        btn_query = "study plan"
    if st.button("✉️ Recommendation Letter"):
        btn_query = "recommendation letter"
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
        reply = "Wa-Alaikum-Assalam! 🇰🇷 Main GKS A-to-Z AI Expert hoon. Aap mujh se GKS ki eligibility, documents, apply karne ka tareeqa, Study Plan, Recommendation Letter, ya interview ke baare mein sab kuch pooch sakte hain!"

    elif any(w in q for w in ["kya hai", "what is", "gks", "benefits", "stipend", "fayde", "hota"]):
        reply = """🎓 **GKS (Global Korea Scholarship) Kya Hai Aur Is Mein Kya Kya Hota Hai?**
GKS South Korean government (NIIED) ki **100% Fully Funded** scholarship hai jo Bachelor's (UG), Master's, aur PhD (PG) ke liye di jati hai.

**Is Mein Kya Kya Milta Hai (Benefits):**
* **100% Tuition Fee:** Poori degree aur admission ki fees muft.
* **1 Saal Korean Language:** Degree se pehle 1 saal Korean language course (bilkul muft).
* **Monthly Stipend:** Rehaish aur khane ke liye mahana wazifa (~900,000+ KRW UG ke liye aur ~1,000,000+ KRW PG ke liye).
* **Airfare:** Apne mulk se Korea jane aur degree ke baad wapas aane ka hawai ticket.
* **Medical Insurance & Settlement Allowance:** Shuru mein settle hone ka allowance aur poori parhai ke dauran health insurance."""

    elif any(w in q for w in ["eligibility", "marks", "age", "umar", "percentage", "gpa", "shart", "criteria"]):
        reply = """📋 **GKS Eligibility Criteria (Buniyadi Shara'it):**
1. **Marks / GPA:** Pichli taleem (Matric/Inter ya Bachelor's) mein kam az kam **80% marks** (ya equivalent CGPA) hona lazmi hai.
2. **Umar (Age Limit):**
   * **Undergraduate (Bachelor's):** 25 saal se kam.
   * **Graduate (Master's/PhD):** 40 saal se kam.
3. **Nationality:** Applicant aur us ke walidain (parents) Korean citizen na hon (dual nationality with Korea qabool nahi).
4. **Health:** Applicant jismani aur zehni taur par sehatmand ho.
5. **Previous Degree:** Jis level ke liye apply kar rahe hain woh pehle mukammal na ki ho (maslan Bachelor's wale dobara Bachelor's ke liye apply nahi kar sakte)."""

    elif any(w in q for w in ["best", "track", "embassy", "university track", "kaun sa"]):
        reply = """🛤️ **Apply Karne Ke 2 Tracks — Kaun Sa Best Hai?**
Aap sirf **1 track** se apply kar sakte hain (dono se apply karne par form cancel ho jata hai):

1. **Embassy Track:**
   * Apne mulk mein Korean Embassy ke zariye apply karein.
   * Is mein aap **3 universities** (Type A aur Type B mila kar) chun sakte hain.
   * *Kiske liye best:* Jin ke marks bohat zyada (90%+) aur profile bohat extraordinary ho.
2. **University Track (Recommended for Many):**
   * Seedha kisi **1 university** ko documents bhej kar apply karein.
   * *Kiske liye best:* Is mein aksar muqabla Embassy track se thora kam hota hai, is liye agar aap kisi achi Type B university mein apply karein to selection ke chances zyada hote hain!"""

    elif any(w in q for w in ["kaise apply", "apply", "process", "step", "deadline", "kab"]):
        reply = """📝 **GKS Mein Apply Karne Ka Step-by-Step Tareeqa:**
* **Step 1 (Timings Check Karein):** 
  * Bachelor's (UG): Har saal **September** mein khulti hai.
  * Master's/PhD (PG): Har saal **February** mein khulti hai.
* **Step 2 (Official Guidelines):** `studyinkorea.go.kr` par ja kar us saal ki guidelines aur university list download karein.
* **Step 3 (Documents Tayyar Karein):** Tamam taleemi asnad aur NADRA documents ko attest/apostille karwayein.
* **Step 4 (Forms Likhein):** Application Form, Personal Statement, aur Study Plan likhein aur Recommendation Letter lein.
* **Step 5 (Submission):** Embassy Track mein Embassy ko aur University Track mein courier (DHL/FedEx) ke zariye seedha Korea university ko documents bhejein.
* **Step 6 (Interview & Result):** 1st round pass karne par interview hota hai, jis ke baad NIIED final selected students ka elaan karta hai."""

    elif any(w in q for w in ["document", "kaghzat", "apostille", "ibcc", "mofa", "frc"]):
        reply = """📂 **GKS Ke Liye Zaroori Documents (A to Z Checklist):**
1. **Application Forms:** GKS Application Form, Personal Statement, Study Plan, GKS Applicant Agreement, aur Personal Medical Assessment.
2. **Recommendation Letter:** 1 sealed (band lifafe mein) letter apne teacher/principal/professor se.
3. **Educational Documents:** Matric aur Inter (ya Bachelor's/Master's) ki sanad aur marksheets. *(Pakistan se pehle **IBCC/HEC** se attest aur phir **MOFA se Apostille** karwana zaroori hai).*
4. **Citizenship & Family Proof:** Apna Passport, Walidain ke CNIC ki copies, NADRA **FRC (Family Registration Certificate)**, aur Birth Certificate *(MOFA Apostille shuda)*.
5. **Optional (Bonus Points):** IELTS/TOEFL, TOPIK certificate, aur koi awards/coding certificates."""

    elif any(w in q for w in ["recommendation", "letter", "teacher"]):
        reply = """✉️ **Recommendation Letter Kaise Likhna Chahiye?**
* Yeh letter aapke teacher, principal, ya professor ki taraf se hota hai aur **band lifafe (sealed envelope)** mein hona chahiye jis ke jor (flap) par teacher ke sign hon.
* Is mein aapki class performance, mehnat, leadership, aur subject mein dilchaspi ka zikr hona chahiye.

**Chota Sa English Sample:**
> *"I am pleased to recommend [Student Name] for the Global Korea Scholarship. Having taught [him/her] in [Subject], I have observed [his/her] exceptional dedication, strong analytical skills, and passion for technology. [He/She] consistently ranks among the top students and possesses the adaptability to excel in South Korea. I strongly recommend [him/her] for GKS."*"""

    elif any(w in q for w in ["study plan", "personal statement", "sop", "essay"]):
        reply = """✍️ **Acha Study Plan Kaise Likhein? (3 Zaroori Hisse)**
1. **Language Study Plan:** Likhein ke aap 1 saal mein Korean language kaise seekhengi (maslan rozana practice, Korean friends se baat, aur TOPIK Level 4+ hasil karne ka target).
2. **Goal of Study (Sab Se Ahem):** Apne subject (maslan AI/Computer Engineering) ka zikr karein, batayein ke aapne wahi university kyun chuni, aur university mein kin topics/projects par kaam karengi.
3. **Future Plan After Graduation:** Batayein ke degree ke baad aap apni taleem ko apne mulk (Pakistan) ki tarraqi aur Korea-Pakistan friendship ke liye kaise istemal karengi.

**Sample Line:** *"I aim to combine hardware and AI skills in South Korea to develop practical, affordable technologies that solve real-world problems in healthcare and agriculture back home."*"""

    elif any(w in q for w in ["important", "sab se", "selection", "secret", "tip", "zaroori"]):
        reply = """⭐ **GKS Selection Mein Sab Se Important Kya Hai?**
1. **Strong Story (Personal Statement + Study Plan):** Sirf 90% marks kafi nahi hote; aapka Study Plan wazeh, unique, aur dil se likha hona chahiye.
2. **Practical Skills & Certificates:** Online courses (Python, AI, etc.), chote projects, ya social work aapko baqi students se alag banate hain.
3. **Language Edge (TOPIK / IELTS):** Agar aapke paas basic Korean (TOPIK 1/2) ya English test ho to selection committee bohat mutasir hoti hai.
4. **Zero Mistakes in Documents:** Tamam Apostille stamps aur forms bilkul guidelines ke mutabiq poore hon."""

    elif any(w in q for w in ["interview", "topik", "ielts", "language"]):
        reply = """🎤 **Interview, IELTS Aur TOPIK Ki Maloomat:**
* **IELTS / TOPIK:** Apply karne ke liye lazmi nahi hain (English Proficiency letter chal jata hai), lekin agar hon to extra bonus points milte hain!
* **Interview Mein Kya Poochte Hain:**
  1. Introduce yourself.
  2. Why did you choose South Korea and this specific university?
  3. Why this major (subject)?
  4. How will you handle cultural differences and Korean language?
  5. What is your plan after graduation?
* **Tip:** Apne Personal Statement aur Study Plan ko achi tarah yaad rakh kar jayein!"""

    else:
        reply = """Main aapko **GKS Scholarship** ke baare mein A-to-Z sab kuch bata sakta hoon! Upar diye gaye buttons dabayein ya in mein se koi lafz likhein:
* **GKS kya hai** (Benefits & Stipend)
* **Eligibility** (Marks & Age)
* **Best Track** (Embassy vs University)
* **Kaise Apply Karein** (Steps & Deadlines)
* **Documents** (Checklist & Apostille)
* **Study Plan** aur **Recommendation Letter**
