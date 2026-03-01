import streamlit as st
import re
from datetime import datetime

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Persuasive Writing Studio",
    layout="centered"
)

# ---------------- Styling ----------------
st.markdown("""
<style>
body { background-color: #f7f9fc; }
.main {
    background-color: #ffffff;
    padding: 2rem;
    border-radius: 12px;
}
h1, h2, h3 { color: #2c3e50; }
.category-box {
    background-color: #eef2f7;
    padding: 1rem;
    border-radius: 8px;
    margin-bottom: 1rem;
}
.good { color: #1e8449; font-weight: 600; }
.issue { color: #a04000; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# ---------------- Title ----------------
st.title("📝 Persuasive Writing Studio")
st.write(
    """
    A **student-friendly, academic writing tool** for Pakistani ESL undergraduates.
    It provides **explicit feedback**, **persuasive-writing categories**, and
    **draft-based progress tracking**.
    """
)

# ---------------- Session State ----------------
if "drafts" not in st.session_state:
    st.session_state.drafts = []

# ---------------- Difficulty ----------------
level = st.selectbox(
    "🎯 Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

# ---------------- Writing Area ----------------
essay = st.text_area(
    "✍️ Write or paste your persuasive essay:",
    height=280,
    placeholder="Start drafting your persuasive essay here..."
)

# ---------------- Analysis Logic ----------------
def analyze_essay(text, level):
    feedback = {
        "Claim & Argument Strength": [],
        "Organization & Cohesion": [],
        "Language & Academic Style": [],
        "Persuasive Techniques": []
    }

    # Claim & Argument
    if len(text.split()) < 120:
        feedback["Claim & Argument Strength"].append(
            "Your argument is underdeveloped. Expand your main claim with examples or explanations."
        )

    # Organization
    connectors = ["because", "therefore", "however", "thus", "moreover", "for example"]
    if not any(c in text.lower() for c in connectors):
        feedback["Organization & Cohesion"].append(
            "Use logical connectors (because, however, therefore) to improve idea flow."
        )

    # Language & Style
    if re.search(r"\\bi think\\b|\\bi believe\\b", text.lower()):
        feedback["Language & Academic Style"].append(
            "Avoid personal phrases (e.g., *I think*, *I believe*) in academic persuasive writing."
        )

    if re.search(r"\\bvery\\b|\\breally\\b|\\ba lot\\b", text.lower()):
        feedback["Language & Academic Style"].append(
            "Replace informal intensifiers with precise academic vocabulary."
        )

    # Persuasive Techniques
    if level in ["Intermediate", "Advanced"]:
        if not any(m in text.lower() for m in ["should", "must", "need to"]):
            feedback["Persuasive Techniques"].append(
                "Use stronger modal verbs (should, must) to assert your stance."
            )

    if level == "Advanced":
        if not any(p in text.lower() for p in ["although", "some may argue", "on the other hand"]):
            feedback["Persuasive Techniques"].append(
                "Acknowledge counter-arguments to increase credibility."
            )

    return feedback

# ---------------- Buttons ----------------
col1, col2 = st.columns(2)
analyze_btn = col1.button("🔍 Analyze Essay")
save_btn = col2.button("💾 Save Draft")

# ---------------- Save Draft ----------------
if save_btn and essay.strip():
    st.session_state.drafts.append({
        "text": essay,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    st.success("Draft saved! You can review your progress below.")

# ---------------- Feedback Display ----------------
if analyze_btn:
    if essay.strip() == "":
        st.error("Please write something before analysis.")
    else:
        results = analyze_essay(essay, level)
        st.subheader("📊 Explicit & Categorized Feedback")

        for category, comments in results.items():
            st.markdown(f"<div class='category-box'><h4>{category}</h4>", unsafe_allow_html=True)
            if comments:
                for c in comments:
                    st.markdown(f"<p class='issue'>• {c}</p>", unsafe_allow_html=True)
            else:
                st.markdown("<p class='good'>✓ This area is strong.</p>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Draft History ----------------
if st.session_state.drafts:
    st.subheader("📈 Draft History & Writing Progress")
    for i, d in enumerate(st.session_state.drafts, 1):
        with st.expander(f"Draft {i} — {d['time']}"):
            st.write(d["text"])

# ---------------- Footer ----------------
st.markdown("---")
st.caption("Persuasive Writing Studio | ESL Academic Writing Support")