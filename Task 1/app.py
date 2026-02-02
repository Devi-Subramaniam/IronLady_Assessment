import streamlit as st

# =========================================================
# SESSION STATE INIT
# =========================================================
if "phase" not in st.session_state:
    st.session_state.phase = "phase1_diagnostic"

if "current_module" not in st.session_state:
    st.session_state.current_module = 1

if "answers" not in st.session_state:
    st.session_state.answers = {"q1": "", "q2": "", "q3": ""}

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

if "suggested_program" not in st.session_state:
    st.session_state.suggested_program = ""


# =========================================================
# PHASE 1 : DIAGNOSTIC LOGIC (STRICT – 3 PROGRAMS ONLY)
# =========================================================
def analyze_diagnostic(answers):
    combined_text = " ".join(v.strip().lower() for v in answers.values())

    if len(combined_text) < 50:
        return "Leadership Essentials Program"

    beginner_signals = [
        "confused", "not sure", "learning", "beginner", "guidance",
        "improve myself", "want to learn", "need clarity"
    ]

    intermediate_signals = [
        "team", "communication", "decision", "responsibility",
        "managing", "collaboration", "influence"
    ]

    advanced_signals = [
        "strategy", "governance", "board", "business growth",
        "scaling", "vision", "impact", "enterprise", "market"
    ]

    beginner_score = sum(w in combined_text for w in beginner_signals)
    intermediate_score = sum(w in combined_text for w in intermediate_signals)
    advanced_score = sum(w in combined_text for w in advanced_signals)

    if advanced_score >= 2 and len(combined_text) >= 120:
        return "C-Suite League – Master of Business Warfare"

    if intermediate_score >= 2:
        return "100 Board Members Program"

    return "Leadership Essentials Program"


def show_phase1_diagnostic():
    st.title("Iron Lady – Learning Assistant")
    st.subheader("Phase 1: Diagnostic Assessment")

    st.session_state.answers["q1"] = st.text_area(
        "How confident are you in expressing your ideas and opinions?",
        value=st.session_state.answers["q1"]
    )

    st.session_state.answers["q2"] = st.text_area(
        "What kind of leadership or influence challenges do you face today?",
        value=st.session_state.answers["q2"]
    )

    st.session_state.answers["q3"] = st.text_area(
        "Where do you see yourself growing in the next few years?",
        value=st.session_state.answers["q3"]
    )

    if st.button("View Program Suggestion"):
        st.session_state.suggested_program = analyze_diagnostic(st.session_state.answers)
        st.session_state.phase = "phase1_result"
        st.rerun()


def show_phase1_result():
    st.title("Iron Lady – Learning Assistant")
    st.subheader("Program Recommendation")

    st.success(f"Suggested Program: {st.session_state.suggested_program}")

    if st.button("Enroll in This Program"):
        st.session_state.phase = "phase2_learning"
        st.session_state.current_module = 1
        st.session_state.answers = {"q1": "", "q2": "", "q3": ""}
        st.session_state.feedback = ""
        st.rerun()


# =========================================================
# PHASE 2 : MODULE LEARNING
# =========================================================
MODULE_QUESTIONS = {
    1: {
        "q1": "What leadership idea stood out to you?",
        "q2": "What feels challenging in leadership?",
        "q3": "How can this help you at work?"
    },
    2: {
        "q1": "What did you learn about communication?",
        "q2": "Where do misunderstandings occur?",
        "q3": "How can clarity improve outcomes?"
    },
    3: {
        "q1": "What did you learn about decision-making?",
        "q2": "What makes decisions hard?",
        "q3": "How does responsibility help?"
    },
    4: {
        "q1": "What did you learn about yourself?",
        "q2": "What mindset do you want to improve?",
        "q3": "How will self-awareness help you?"
    }
}


def generate_feedback(answers):
    def analyze(text, pos, mid, gentle):
        t = text.strip()
        if len(t) >= 20:
            return pos
        elif len(t) >= 8:
            return mid
        else:
            return gentle

    return " ".join([
        analyze(
            answers["q1"],
            "You have clearly grasped an important idea.",
            "You are developing understanding.",
            "This area may benefit from more guidance."
        ),
        analyze(
            answers["q2"],
            "You are honestly identifying challenges.",
            "You are becoming more aware.",
            "With support, this will improve."
        ),
        analyze(
            answers["q3"],
            "You are thinking about real-world application.",
            "You are starting to connect learning to work.",
            "This connection will strengthen with practice."
        )
    ])


def show_phase2_module():
    module_no = st.session_state.current_module
    titles = [
        "Leadership Essentials",
        "Communication & Clarity",
        "Decision Making & Responsibility",
        "Self-Awareness & Growth"
    ]

    st.title("Iron Lady – Learning Assistant")
    st.subheader(f"Phase 2: {titles[module_no - 1]} (Module {module_no})")

    q = MODULE_QUESTIONS[module_no]

    st.session_state.answers["q1"] = st.text_area(q["q1"])
    st.session_state.answers["q2"] = st.text_area(q["q2"])
    st.session_state.answers["q3"] = st.text_area(q["q3"])

    if st.button("Submit Reflection"):
        if all(len(v.strip()) == 0 for v in st.session_state.answers.values()):
            st.warning(
                "Please share at least one reflection before submitting. "
                "This helps us give meaningful feedback."
            )
        else:
            st.session_state.feedback = generate_feedback(st.session_state.answers)
            st.success("Reflection recorded.")

    if st.session_state.feedback:
        st.info(st.session_state.feedback)

        if module_no < 4:
            if st.button("Next Module"):
                st.session_state.current_module += 1
                st.session_state.answers = {"q1": "", "q2": "", "q3": ""}
                st.session_state.feedback = ""
                st.rerun()
        else:
            if st.button("Proceed to Phase 3"):
                st.session_state.phase = "phase3_reflection"
                st.rerun()


# =========================================================
# PHASE 3 : DAILY LIFE REFLECTION
# =========================================================
def show_phase3():
    st.title("Iron Lady – Learning Assistant")
    st.subheader("Phase 3: Daily Life Reflection")

    st.text_area("How did you apply your learning?")
    st.text_area("What felt easy or difficult?")
    st.text_area("What leadership action will you try next?")

    if st.button("Save Reflection"):
        st.success(
            "Reflection saved. You are encouraged to return anytime for clarity."
        )


# =========================================================
# MAIN CONTROLLER
# =========================================================
if st.session_state.phase == "phase1_diagnostic":
    show_phase1_diagnostic()
elif st.session_state.phase == "phase1_result":
    show_phase1_result()
elif st.session_state.phase == "phase2_learning":
    show_phase2_module()
elif st.session_state.phase == "phase3_reflection":
    show_phase3()
