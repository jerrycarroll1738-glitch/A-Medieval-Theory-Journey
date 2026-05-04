import streamlit as st
from streamlit_folium import st_folium
import folium
import os
import base64

# --- 1. PAGE CONFIG ---
st.set_page_config(page_title="A Medieval Theory Journey", layout="wide")

# --- 2. MEDIEVAL STYLING ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=MedievalSharp&family=Cinzel+Decorative:wght@400;700&family=Cinzel:wght@400;600;700&family=IM+Fell+English:ital@0;1&display=swap');

/* Root parchment palette */
:root {
    --parchment:     #f5e6c8;
    --parchment-dark:#e8d5a3;
    --ink:           #2c1a0e;
    --ink-light:     #4a2f1a;
    --gold:          #b8860b;
    --gold-bright:   #d4a017;
    --crimson:       #8b1a1a;
    --forest:        #2d5016;
    --shadow:        rgba(44, 26, 14, 0.35);
}

/* === GLOBAL BACKGROUND === */
.stApp {
    background-color: var(--parchment);
    background-image:
        url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23b8860b' fill-opacity='0.07'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    font-family: 'IM Fell English', serif;
    color: var(--ink);
}

/* === TITLES & HEADERS === */
h1 {
    font-family: 'Cinzel Decorative', serif !important;
    color: var(--crimson) !important;
    text-shadow: 2px 2px 4px var(--shadow);
    border-bottom: 3px double var(--gold);
    padding-bottom: 0.4em;
    letter-spacing: 0.05em;
}

h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: var(--ink-light) !important;
    border-left: 4px solid var(--gold);
    padding-left: 0.6em;
}

/* === BODY TEXT === */
p, .stMarkdown, label, .stRadio label {
    font-family: 'IM Fell English', serif !important;
    color: var(--ink) !important;
    font-size: 1.05rem !important;
    line-height: 1.8 !important;
}

/* === CAPTION / SMALL TEXT === */
.stCaption, small {
    font-family: 'IM Fell English', serif !important;
    font-style: italic;
    color: var(--ink-light) !important;
}

/* === BUTTONS === */
.stButton > button {
    font-family: 'Cinzel', serif !important;
    background: linear-gradient(135deg, var(--parchment-dark), var(--parchment));
    color: var(--ink) !important;
    border: 2px solid var(--gold) !important;
    border-radius: 3px !important;
    box-shadow: 2px 2px 6px var(--shadow);
    letter-spacing: 0.04em;
    transition: all 0.2s ease;
}
.stButton > button:hover {
    background: linear-gradient(135deg, var(--gold-bright), var(--gold)) !important;
    color: var(--parchment) !important;
    border-color: var(--crimson) !important;
    box-shadow: 3px 3px 10px var(--shadow);
    transform: translateY(-1px);
}

/* === RADIO BUTTONS === */
.stRadio > div {
    background: rgba(232, 213, 163, 0.4);
    border: 1px solid var(--gold);
    border-radius: 4px;
    padding: 0.5em 1em;
}

/* === SUCCESS / ERROR / INFO BOXES === */
.stSuccess {
    background-color: rgba(45, 80, 22, 0.12) !important;
    border-left: 5px solid var(--forest) !important;
    font-family: 'IM Fell English', serif !important;
}
.stError {
    background-color: rgba(139, 26, 26, 0.1) !important;
    border-left: 5px solid var(--crimson) !important;
    font-family: 'IM Fell English', serif !important;
}
.stInfo {
    background-color: rgba(184, 134, 11, 0.1) !important;
    border-left: 5px solid var(--gold) !important;
    font-family: 'IM Fell English', serif !important;
    font-style: italic;
}
.stWarning {
    background-color: rgba(184, 134, 11, 0.15) !important;
    border-left: 5px solid var(--gold-bright) !important;
}

/* === SIDEBAR === */
section[data-testid="stSidebar"] {
    background-color: #3a2010 !important;
    border-right: 3px solid var(--gold);
}
section[data-testid="stSidebar"] * {
    color: var(--parchment) !important;
    font-family: 'Cinzel', serif !important;
}
section[data-testid="stSidebar"] .stSuccess {
    background-color: rgba(45, 80, 22, 0.35) !important;
    border-left: 4px solid #6abf4b !important;
}
section[data-testid="stSidebar"] .stInfo {
    background-color: rgba(184, 134, 11, 0.25) !important;
    border-left: 4px solid var(--gold-bright) !important;
    font-style: italic;
}

/* === DIVIDER === */
hr {
    border-color: var(--gold) !important;
    border-style: double !important;
    border-width: 3px 0 0 0 !important;
    margin: 1.5em 0 !important;
}

/* === PROGRESS BAR === */
.stProgress > div > div {
    background: linear-gradient(90deg, var(--crimson), var(--gold-bright)) !important;
    border-radius: 2px;
}
.stProgress > div {
    background-color: var(--parchment-dark) !important;
    border: 1px solid var(--gold);
    border-radius: 2px;
}

/* === SELECTBOX / GENERAL INPUTS === */
.stSelectbox select, .stTextInput input {
    background-color: var(--parchment) !important;
    border: 1px solid var(--gold) !important;
    font-family: 'IM Fell English', serif !important;
    color: var(--ink) !important;
}

/* === DECORATIVE PAGE BORDER === */
.stApp::before {
    content: '';
    position: fixed;
    top: 8px; left: 8px; right: 8px; bottom: 8px;
    border: 2px solid var(--gold);
    pointer-events: none;
    z-index: 9999;
    box-shadow: inset 0 0 30px rgba(184,134,11,0.08);
}
</style>
""", unsafe_allow_html=True)

# --- 3. SESSION STATE INITIALIZATION ---
if 'stage' not in st.session_state:
    st.session_state.stage = "map"
if 'quiz_step' not in st.session_state:
    st.session_state.quiz_step = 1
if 'last_quote' not in st.session_state:
    st.session_state.last_quote = ""
if 'mastered' not in st.session_state:
    st.session_state.mastered = []

# --- 4. ANSWER CONSTANTS ---
ARISTOTLE_Q1 = "The cultivation of virtue and the good life for its citizens"
ARISTOTLE_Q2 = "The mixed constitution (monarchy, aristocracy, polity)"

POLYBIUS_Q1 = "The Mixed Constitution where the three elements check and balance one another"
POLYBIUS_Q2 = "Anacyclosis — the natural cycle of constitutional decay and renewal"

KAUTILYA_Q1 = "A pragmatic science of statecraft where stability justifies tough measures"
KAUTILYA_Q2 = "The seven elements of the state (saptanga): king, ministers, territory, etc."

WUJING_Q1 = "Moral legitimacy and popular support are the true foundations of military power"
WUJING_Q2 = "Adaptability — the general must respond to circumstances, not fixed rules"

ALGHAZALI_Q1 = "Without a ruler, chaos reigns — political order is a religious obligation"
ALGHAZALI_Q2 = "The ruler must embody justice; tyranny forfeits the ruler's legitimacy"

AQUINAS_Q1 = "A just law participates in eternal and natural law; unjust law is no law at all"
AQUINAS_Q2 = "The common good — law must serve the whole community, not just the ruler"

PIZAN_Q1 = "A wise prince governs through counsel, justice, and protection of all subjects"
PIZAN_Q2 = "Women are capable of political wisdom and have historically governed well"

HERODOTUS_Q1 = "Democracy — rule by the many with equal law (isonomia)"
HERODOTUS_Q2 = "Hubris — overreach leads to divine punishment and political collapse"

# --- 5. HELPER FUNCTIONS ---
def go_to_map():
    st.session_state.stage = "map"
    st.session_state.quiz_step = 1
    st.session_state.last_quote = ""

def start_thinker(thinker_id):
    st.session_state.stage = thinker_id
    st.session_state.quiz_step = 1
    st.session_state.last_quote = ""

def award_mastery(name):
    if name not in st.session_state.mastered:
        st.session_state.mastered.append(name)

def load_img(img_id):
    candidates = [
        f"{img_id}.jpg", f"{img_id}.jpeg",
        f"{img_id.replace('-', '')}.jpg",
        f"{img_id.replace('-', '_')}.jpg",
    ]
    for path in candidates:
        if os.path.exists(path):
            st.image(path, width=350)
            return
    st.caption(f"📷 Portrait image '{img_id}.jpg' not found — place it in the app directory.")

def get_img_base64(img_id):
    candidates = [
        f"{img_id}.jpg", f"{img_id}.jpeg",
        f"{img_id.replace('-', '')}.jpg",
        f"{img_id.replace('-', '_')}.jpg",
    ]
    for path in candidates:
        if os.path.exists(path):
            with open(path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode("utf-8")
            return f"data:image/jpeg;base64,{encoded}"
    return None

def wrong_answer_feedback():
    st.error("❌ Not quite. Re-read the passage and try again.")

def submit_button(key):
    return st.button("⚔️ Submit Answer", key=key)

# --- 6. THINKER DATA ---
THINKERS = [
    {"name": "Kautilya",   "loc": [25.6, 85.1],  "id": "kautilya"},
    {"name": "Aristotle",  "loc": [37.9, 23.7],  "id": "aristotle"},
    {"name": "Polybius",   "loc": [41.9, 12.5],  "id": "polybius"},
    {"name": "Wu Jing",    "loc": [34.2, 108.9], "id": "wujing"},
    {"name": "Al-Ghazali", "loc": [36.2, 59.6],  "id": "alghazali"},
    {"name": "Aquinas",    "loc": [41.6, 13.6],  "id": "aquinas"},
    {"name": "Pizan",      "loc": [48.8, 2.3],   "id": "pizan"},
    {"name": "Herodotus",  "loc": [37.0, 27.4],  "id": "herodotus"},
]

# --- 7. SIDEBAR ---
st.sidebar.title("📜 Journey Progress")
st.sidebar.write(f"**Knowledge Gained:** {len(st.session_state.mastered)}/8")
st.sidebar.progress(len(st.session_state.mastered) / 8)
for m in st.session_state.mastered:
    st.sidebar.success(f"✓ {m}")
if st.session_state.last_quote:
    st.sidebar.divider()
    st.sidebar.info(f"**Current Theory:**\n\n_{st.session_state.last_quote}_")

# ==============================================================================
# --- 8. THE SWITCHBOARD ---
# ==============================================================================

# ── MAP HUB ───────────────────────────────────────────────────────────────────
if st.session_state.stage == "map":
    st.title("🗺️ A Medieval Theory Journey")
    st.caption("Click a portrait on the map or use the Quick Travel Log below.")

    m = folium.Map(location=[30.0, 40.0], zoom_start=3, tiles="CartoDB positron")
    for t in THINKERS:
        mastered = t['name'] in st.session_state.mastered
        border_color = "#2d5016" if mastered else "#8b1a1a"
        img_data = get_img_base64(t['id'])

        if img_data:
            icon_html = f"""
                <div style="
                    width: 52px; height: 52px;
                    border-radius: 50%;
                    border: 3px solid {border_color};
                    overflow: hidden;
                    box-shadow: 0 2px 8px rgba(44,26,14,0.5);
                    background: #c8a96e;
                ">
                    <img src="{img_data}" width="52" height="52"
                         style="object-fit: cover; object-position: top center;">
                </div>
            """
            icon = folium.DivIcon(html=icon_html, icon_size=(52, 52), icon_anchor=(26, 26))
        else:
            color = 'green' if mastered else 'red'
            icon = folium.Icon(color=color, icon='info-sign')

        folium.Marker(
            t['loc'],
            popup=folium.Popup(f"<b>{t['name']}</b>{'  ✅' if mastered else ''}", max_width=150),
            tooltip=t['name'],
            icon=icon
        ).add_to(m)

    map_data = st_folium(m, width=1200, height=450, key="main_map")

    if map_data and map_data.get("last_object_clicked_tooltip"):
        clicked_name = map_data["last_object_clicked_tooltip"]
        match = next((t for t in THINKERS if t['name'] == clicked_name), None)
        if match:
            start_thinker(match['id'])
            st.rerun()

    st.subheader("📍 Quick Travel Log")
    cols = st.columns(8)
    for i, t in enumerate(THINKERS):
        label = f"✅ {t['name']}" if t['name'] in st.session_state.mastered else t['name']
        if cols[i].button(label, key=f"btn_{t['id']}", use_container_width=True):
            start_thinker(t['id'])
            st.rerun()

# ── ARISTOTLE ─────────────────────────────────────────────────────────────────
elif st.session_state.stage == "aristotle":
    st.title("🎭 Aristotle: The Father of Political Science")
    load_img("aristotle")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("Aristotle argues the state is not a mere alliance for trade but a community of well-being. What is the *telos* (end goal) of the Polis?")
        choice = st.radio("Select the correct answer:",
                          ["The maximization of aggregate national wealth", ARISTOTLE_Q1], key="q_ar1")
        if submit_button("sub_ar1"):
            if choice == ARISTOTLE_Q1:
                st.session_state.last_quote = "Aristotle: 'The state exists for the sake of a good life, and not for the sake of life only.' (Politics)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("Aristotle categorizes constitutions by who rules and for whose benefit. Which form does he consider the *best practicable* constitution for most cities?")
        choice = st.radio("Select the correct answer:",
                          ["Oligarchy — rule by the wealthy few who are best equipped to govern",
                           ARISTOTLE_Q2], key="q_ar2")
        if submit_button("sub_ar2"):
            if choice == ARISTOTLE_Q2:
                st.session_state.last_quote = "Aristotle: 'The best political community is formed by citizens of the middle class.' (Politics, Book IV)"
                award_mastery("Aristotle")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Aristotle has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_ar_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_ar"):
            go_to_map()
            st.rerun()

# ── POLYBIUS ──────────────────────────────────────────────────────────────────
elif st.session_state.stage == "polybius":
    st.title("🏛️ Polybius: The Architect of Balance")
    load_img("polybius")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("Polybius observed that 'simple' governments (Pure Monarchy, Pure Aristocracy, Pure Democracy) are inherently unstable. What mechanism prevents the Roman Republic from falling into this cycle?")
        choice = st.radio("Select the correct answer:",
                          ["The absolute veto power of a single dictator during times of crisis",
                           POLYBIUS_Q1], key="q_po1")
        if submit_button("sub_po1"):
            if choice == POLYBIUS_Q1:
                st.session_state.last_quote = "Polybius: 'The best constitution... partakes of all three elements.' (Histories, VI)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("Polybius describes a natural cycle of constitutional change. What term describes this recurring pattern of decay and renewal?")
        choice = st.radio("Select the correct answer:",
                          [POLYBIUS_Q2,
                           "Dialectical materialism — the conflict between social classes drives history"], key="q_po2")
        if submit_button("sub_po2"):
            if choice == POLYBIUS_Q2:
                st.session_state.last_quote = "Polybius: 'Such is the cycle of political evolution.' (Histories, VI.9)"
                award_mastery("Polybius")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Polybius has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_po_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_po"):
            go_to_map()
            st.rerun()

# ── KAUTILYA ──────────────────────────────────────────────────────────────────
elif st.session_state.stage == "kautilya":
    st.title("⚔️ Kautilya: The Indian Machiavelli")
    load_img("kautilya")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("Kautilya's *Arthashastra* treats politics as a science (*artha*). What best characterizes his overall theory of statecraft?")
        choice = st.radio("Select the correct answer:",
                          [KAUTILYA_Q1,
                           "A spiritual framework where the king rules only through dharmic devotion"], key="q_ka1")
        if submit_button("sub_ka1"):
            if choice == KAUTILYA_Q1:
                st.session_state.last_quote = "Kautilya: 'In the happiness of his subjects lies the king's happiness.' (Arthashastra, 1.19)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("Kautilya outlines the fundamental components that constitute a functioning state. What is this framework called?")
        choice = st.radio("Select the correct answer:",
                          ["The Mandala theory — concentric circles of allied and enemy kingdoms",
                           KAUTILYA_Q2], key="q_ka2")
        if submit_button("sub_ka2"):
            if choice == KAUTILYA_Q2:
                st.session_state.last_quote = "Kautilya: 'The state consists of seven elements: the king, the minister, the country, the fort, the treasury, the army, and the ally.' (Arthashastra)"
                award_mastery("Kautilya")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Kautilya has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_ka_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_ka"):
            go_to_map()
            st.rerun()

# ── WU JING ───────────────────────────────────────────────────────────────────
elif st.session_state.stage == "wujing":
    st.title("🐉 Wu Jing: The Seven Military Classics")
    load_img("wujing")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("The *Wu Jing Zongyao* and the broader Seven Military Classics emphasize that military victory is inseparable from political virtue. What is the core argument?")
        choice = st.radio("Select the correct answer:",
                          ["Superior weapons technology determines the outcome of every conflict",
                           WUJING_Q1], key="q_wu1")
        if submit_button("sub_wu1"):
            if choice == WUJING_Q1:
                st.session_state.last_quote = "Sun Tzu (Seven Classics tradition): 'The moral law causes the people to be in complete accord with their ruler.' (Art of War, I)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("What quality does the classical Chinese military tradition prize above all in a commanding general?")
        choice = st.radio("Select the correct answer:",
                          [WUJING_Q2,
                           "Unwavering loyalty to the emperor regardless of battlefield conditions"], key="q_wu2")
        if submit_button("sub_wu2"):
            if choice == WUJING_Q2:
                st.session_state.last_quote = "Sun Tzu: 'In war, the way is to avoid what is strong, and strike at what is weak.' (Art of War, VI)"
                award_mastery("Wu Jing")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Wu Jing has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_wu_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_wu"):
            go_to_map()
            st.rerun()

# ── AL-GHAZALI ────────────────────────────────────────────────────────────────
elif st.session_state.stage == "alghazali":
    st.title("📿 Al-Ghazali: Faith, Order, and Political Power")
    load_img("alghazali")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("Al-Ghazali argues in the *Nasihat al-Muluk* that political authority is not merely convenient but religiously necessary. What is his core justification?")
        choice = st.radio("Select the correct answer:",
                          [ALGHAZALI_Q1,
                           "The caliph derives power solely from military conquest and tribal loyalty"], key="q_ag1")
        if submit_button("sub_ag1"):
            if choice == ALGHAZALI_Q1:
                st.session_state.last_quote = "Al-Ghazali: 'The sultan is indispensable for the good order of the world and the well-being of mankind.' (Nasihat al-Muluk)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("Al-Ghazali places limits on political power through a moral framework. What condition can delegitimize a ruler in his view?")
        choice = st.radio("Select the correct answer:",
                          ["Failure to expand the territory of the Islamic world through jihad",
                           ALGHAZALI_Q2], key="q_ag2")
        if submit_button("sub_ag2"):
            if choice == ALGHAZALI_Q2:
                st.session_state.last_quote = "Al-Ghazali: 'Justice is the foundation of civilization.' (Ihya Ulum al-Din)"
                award_mastery("Al-Ghazali")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Al-Ghazali has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_ag_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_ag"):
            go_to_map()
            st.rerun()

# ── AQUINAS ───────────────────────────────────────────────────────────────────
elif st.session_state.stage == "aquinas":
    st.title("✝️ Thomas Aquinas: Law, Reason, and the Common Good")
    load_img("aquinas")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("In the *Summa Theologica*, Aquinas develops a hierarchy of law. What distinguishes a *just* human law from an unjust one?")
        choice = st.radio("Select the correct answer:",
                          ["A just law is whatever the sovereign decrees; legitimacy comes from authority alone",
                           AQUINAS_Q1], key="q_aq1")
        if submit_button("sub_aq1"):
            if choice == AQUINAS_Q1:
                st.session_state.last_quote = "Aquinas: 'An unjust law is no law at all.' (Summa Theologica, I-II, Q. 96)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("Aquinas asks: toward what end must all legitimate law be directed?")
        choice = st.radio("Select the correct answer:",
                          [AQUINAS_Q2,
                           "The glory of God exclusively — earthly political ends are morally irrelevant"], key="q_aq2")
        if submit_button("sub_aq2"):
            if choice == AQUINAS_Q2:
                st.session_state.last_quote = "Aquinas: 'Law is nothing else but a dictate of reason in the ruler, for the common good.' (Summa Theologica)"
                award_mastery("Aquinas")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Aquinas has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_aq_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_aq"):
            go_to_map()
            st.rerun()

# ── PIZAN ─────────────────────────────────────────────────────────────────────
elif st.session_state.stage == "pizan":
    st.title("👑 Christine de Pizan: Counsel, Virtue, and the Body Politic")
    load_img("pizan")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("In *The Book of the Body Politic*, Christine de Pizan outlines the duties of a good prince. What is her primary prescription for just rule?")
        choice = st.radio("Select the correct answer:",
                          ["A prince must rule through fear — mercy is interpreted as weakness by subjects",
                           PIZAN_Q1], key="q_pi1")
        if submit_button("sub_pi1"):
            if choice == PIZAN_Q1:
                st.session_state.last_quote = "Pizan: 'The prince who wishes to govern well must surround himself with wise counselors.' (Body Politic)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("In *The Book of the City of Ladies*, Pizan makes a bold political claim about women. What is her argument?")
        choice = st.radio("Select the correct answer:",
                          [PIZAN_Q2,
                           "Women's virtue is best expressed through silence and deference to male authority"], key="q_pi2")
        if submit_button("sub_pi2"):
            if choice == PIZAN_Q2:
                st.session_state.last_quote = "Pizan: 'I am amazed by the opinion of some men who claim that they do not want their daughters... to be educated.' (City of Ladies)"
                award_mastery("Pizan")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Pizan has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_pi_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_pi"):
            go_to_map()
            st.rerun()

# ── HERODOTUS ─────────────────────────────────────────────────────────────────
elif st.session_state.stage == "herodotus":
    st.title("📖 Herodotus: History, Power, and the Constitutional Debate")
    load_img("herodotus")
    step = st.session_state.quiz_step

    if step == 1:
        st.subheader("Question 1 of 2")
        st.write("In the famous Constitutional Debate (*Histories*, Book III), three Persian nobles debate the best form of government. Which form does Otanes ultimately defend?")
        choice = st.radio("Select the correct answer:",
                          ["Monarchy — a single wise ruler is the most efficient form of government",
                           HERODOTUS_Q1], key="q_he1")
        if submit_button("sub_he1"):
            if choice == HERODOTUS_Q1:
                st.session_state.last_quote = "Herodotus: 'The rule of the many has the finest of all names: equality before the law.' (Histories, III.80)"
                st.session_state.quiz_step = 2
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 2:
        st.subheader("Question 2 of 2")
        st.write("Herodotus's *Histories* is permeated by a moral and political lesson about the downfall of great empires (especially Persia). What recurring theme explains their collapse?")
        choice = st.radio("Select the correct answer:",
                          [HERODOTUS_Q2,
                           "Geographic determinism — cold climates produce stronger, more virtuous peoples"], key="q_he2")
        if submit_button("sub_he2"):
            if choice == HERODOTUS_Q2:
                st.session_state.last_quote = "Herodotus: 'Great deeds are usually wrought at great risks.' (Histories, VII)"
                award_mastery("Herodotus")
                st.session_state.quiz_step = 3
                st.rerun()
            else:
                wrong_answer_feedback()

    elif step == 3:
        st.success("🏛️ Enlightenment Achieved! Herodotus has been added to your Chronicle of Knowledge.")
        st.info(f"_{st.session_state.last_quote}_")
        if st.button("⬅️ Return to Map", key="back_he_final"):
            go_to_map()
            st.rerun()

    if step < 3:
        st.divider()
        if st.button("⬅️ Return to Map", key="back_he"):
            go_to_map()
            st.rerun()

# ── FALLBACK ──────────────────────────────────────────────────────────────────
else:
    st.warning(f"Module for '{st.session_state.stage}' not found.")
    if st.button("⬅️ Back to Map", key="back_fallback"):
        go_to_map()
        st.rerun()