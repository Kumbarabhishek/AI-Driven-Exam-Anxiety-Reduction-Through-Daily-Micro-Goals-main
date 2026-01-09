import streamlit as st
import requests

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="MindEase Dashboard",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ==============================
# HEADER
# ==============================
st.markdown(
    """
    <div style="text-align:center; padding:10px">
        <h1>🌱 MindEase</h1>
        <h4>Your Calm Exam Companion</h4>
        <p style="color:gray;">
            Small steps • Clear mind • Growing confidence
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# ==============================
# SIDEBAR
# ==============================
st.sidebar.markdown("## 🎓 Student Panel")

student_id = st.sidebar.number_input(
    "Enter Student ID",
    value=101,
    step=1,
    help="Use mock student IDs like 101–105"
)

st.sidebar.info(
    """
    MindEase focuses on **progress, habits, and calmness**.
    There are **no ranks, no comparisons, and no penalties**.
    """
)

refresh = st.sidebar.button("🔄 Refresh Dashboard")

# ==============================
# API CALL
# ==============================
if refresh or True:
    try:
        response = requests.get(
            f"http://127.0.0.1:8000/dashboard/{student_id}",
            timeout=5
        )

        if response.status_code == 200:
            data = response.json()

            # ==============================
            # ENCOURAGEMENT
            # ==============================
            st.markdown("### 💬 Today's Support Message")
            st.success(f"✨ {data.get('encouragement', 'Keep going. Small steps matter.')}")

            with st.expander("🤖 Why am I seeing this message?"):
                st.caption(data.get("explanation", "Generated from your recent activity patterns."))

            st.divider()

            # ==============================
            # METRICS
            # ==============================
            st.markdown("### 📊 Your Preparation Snapshot")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                label="💯 Confidence Score",
                value=f"{data.get('confidence_score', 50)}%"
            )

            col2.metric(
                label="🔥 Study Streak",
                value=f"{data.get('streak', 0)} Days"
            )

            col3.metric(
                label="🧠 Anxiety Level",
                value=data.get("anxiety_level", "Unknown")
            )

            with st.expander("ℹ️ What does this snapshot mean?"):
                st.write(
                    """
                    • **Confidence Score** reflects consistency, learning trend, and effort stability  
                    • **Study Streak** rewards showing up, not perfection  
                    • **Anxiety Level** helps detect overload or burnout early  
                    """
                )

            st.divider()

            # ==============================
            # MICRO-GOALS
            # ==============================
            st.markdown("### 🎯 Today's Micro-Goals")
            st.caption("Each goal is intentionally small and stress-free")

            completed = 0
            for g in data.get("daily_goals", []):
                checked = st.checkbox(
                    f"**{g['task']}**  ⏱️ _{g['duration']}_",
                    help=g.get("why", "Designed to keep effort light and focused")
                )
                if checked:
                    completed += 1

            if completed > 0:
                st.info(
                    f"🌿 You completed {completed} task(s) today. "
                    "That effort counts."
                )

            st.markdown(
                """
                <div style="text-align:center; margin-top:25px; color:gray;">
                    🌱 Consistency matters more than perfection.
                </div>
                """,
                unsafe_allow_html=True
            )

        else:
            st.warning("⚠️ Student ID not found in the mock dataset.")

    except requests.exceptions.ConnectionError:
        st.error("🚫 Backend is offline. Please start the FastAPI server.")
    except Exception as e:
        st.error("⚠️ Something went wrong while loading the dashboard.")
