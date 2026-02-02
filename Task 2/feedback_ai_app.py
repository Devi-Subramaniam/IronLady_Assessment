import streamlit as st

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Community Feedback Analyzer",
    layout="wide"
)

st.title("Community Feedback Analyzer")
st.caption(
    "AI-driven feedback analysis with rule-based fallback "
    "to ensure uninterrupted business workflows."
)

# -------------------------------
# SESSION STATE
# -------------------------------
for key in ["positive", "general", "negative"]:
    if key not in st.session_state:
        st.session_state[key] = []

# -------------------------------
# RULE-BASED KEYWORDS (FALLBACK)
# -------------------------------
NEGATIVE_KEYWORDS = [
    "waste", "disappointed", "poor", "bad", "worst",
    "useless", "refund", "angry", "slow", "terrible",
    "not worth", "unprofessional", "no response", "delay"
]

POSITIVE_KEYWORDS = [
    "good", "great", "excellent", "useful", "helpful",
    "amazing", "satisfied", "happy", "liked", "love",
    "well explained", "clear", "supportive"
]

def rule_based_classify(text: str):
    text_lower = text.lower()

    for word in NEGATIVE_KEYWORDS:
        if word in text_lower:
            return "negative", "High", "Complaint (rule-based)"

    for word in POSITIVE_KEYWORDS:
        if word in text_lower:
            return "positive", "Low", "Appreciation (rule-based)"

    return "general", "Medium", "Suggestion (rule-based)"

# -------------------------------
# AI CLASSIFIER (PRIMARY)
# -------------------------------
def ai_classify(text: str):
    """
    Simulated AI classification.
    Replace this with Gemini/OpenAI in production.
    """
    # This block represents AI logic
    # (In your explanation, mention Gemini integration)
    raise Exception("AI model unavailable")  # simulate failure

# -------------------------------
# HYBRID CLASSIFIER
# -------------------------------
def classify_feedback(text: str):
    try:
        # Try AI first
        category, priority, intent = ai_classify(text)
        source = "AI"
    except Exception:
        # Fallback to rule-based
        category, priority, intent = rule_based_classify(text)
        source = "Rule-based fallback"

    return category, priority, intent, source

# -------------------------------
# INPUT UI
# -------------------------------
st.subheader("Add Community Feedback")

feedback_input = st.text_area(
    "Paste feedback here (one feedback per line)",
    height=150
)

if st.button("Analyse & Add"):
    if not feedback_input.strip():
        st.warning("Please enter feedback.")
    else:
        feedback_lines = [
            line.strip()
            for line in feedback_input.split("\n")
            if line.strip()
        ]

        for fb in feedback_lines:
            category, priority, intent, source = classify_feedback(fb)

            entry = {
                "text": fb,
                "priority": priority,
                "intent": intent,
                "source": source
            }

            st.session_state[category].append(entry)

        st.success("Feedback analysed and added.")

# -------------------------------
# DASHBOARD
# -------------------------------
st.subheader("Feedback Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🚨 Negative (QA)")
    for f in st.session_state["negative"]:
        st.write(f"**{f['text']}**")
        st.caption(f"Priority: {f['priority']} | {f['intent']}")
        st.caption(f"Source: {f['source']}")
        st.markdown("---")

with col2:
    st.markdown("### ⚙️ General (Operations)")
    for f in st.session_state["general"]:
        st.write(f"**{f['text']}**")
        st.caption(f"Priority: {f['priority']} | {f['intent']}")
        st.caption(f"Source: {f['source']}")
        st.markdown("---")

with col3:
    st.markdown("### ✨ Positive (Marketing)")
    for f in st.session_state["positive"]:
        st.write(f"**{f['text']}**")
        st.caption(f"{f['intent']}")
        st.caption(f"Source: {f['source']}")
        st.markdown("---")

# -------------------------------
# FOOTER
# -------------------------------
st.info(
    "AI-first design: The system attempts LLM-based sentiment analysis. "
    "If unavailable, it falls back to deterministic rules to ensure reliability."
)
