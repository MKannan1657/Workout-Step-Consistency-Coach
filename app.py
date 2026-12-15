
import streamlit as st
import pandas as pd

from modules.csv_handler import load_fitness_csv
from modules.analytics import calculate_fitness_metrics
from modules.charts import (
    create_steps_chart,
    create_workout_chart,
    create_progress_chart
)
from modules.ai_coach import get_fitness_advice
from modules.memory import (
    initialize_database,
    get_conversation_history,
    clear_conversation_history
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Workout & Step Consistency Coach",
    page_icon="🏃",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 34px;
        font-weight: 700;
        color: #2563eb;
    }

    .subtitle {
        font-size: 16px;
        color: #808080;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(128, 128, 128, 0.08);
        padding: 18px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# INITIALIZE DATABASE
# --------------------------------------------------

initialize_database()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<p class="main-title">🏃 Workout & Step Consistency Coach</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your personal AI-powered fitness progress assistant</p>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SIDEBAR - DATA UPLOAD
# --------------------------------------------------

st.sidebar.title("⚙️ Dashboard Settings")

st.sidebar.subheader("Upload Fitness Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload your fitness CSV file",
    type=["csv"],
    help="Required columns: Date, Steps, Workout_Minutes"
)

st.sidebar.info(
    "CSV format: Date, Steps, Workout_Minutes"
)


# --------------------------------------------------
# LOAD FITNESS DATA
# --------------------------------------------------

df = None

try:
    if uploaded_file is not None:
        df = load_fitness_csv(uploaded_file)

        st.sidebar.success("CSV uploaded successfully!")

    else:
        df = load_fitness_csv(
            "data/sample_fitness.csv"
        )

        st.sidebar.info(
            "Currently displaying sample fitness data."
        )

except Exception as error:
    st.error(f"Unable to load fitness data: {error}")

    st.stop()


# --------------------------------------------------
# CALCULATE FITNESS METRICS
# --------------------------------------------------

try:
    metrics = calculate_fitness_metrics(df)

except Exception as error:
    st.error(f"Unable to calculate fitness metrics: {error}")

    st.stop()


# --------------------------------------------------
# FITNESS SUMMARY
# --------------------------------------------------

st.header("📊 Weekly Fitness Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Steps",
        f"{metrics['total_steps']:,}"
    )

with col2:
    st.metric(
        "Average Daily Steps",
        f"{metrics['average_steps']:,.0f}"
    )

with col3:
    st.metric(
        "Total Workout Minutes",
        metrics["total_workout_minutes"]
    )


col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Workout Days",
        f"{metrics['workout_days']} / {metrics['total_days']}"
    )

with col5:
    st.metric(
        "Workout Consistency",
        f"{metrics['consistency_rate']}%"
    )

with col6:
    st.metric(
        "Highest Steps",
        f"{metrics['highest_steps']:,}"
    )


st.divider()


# --------------------------------------------------
# FITNESS CHARTS
# --------------------------------------------------

st.header("📈 Fitness Analytics")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.plotly_chart(
        create_steps_chart(df),
        use_container_width=True
    )

with chart_col2:
    st.plotly_chart(
        create_workout_chart(df),
        use_container_width=True
    )


st.plotly_chart(
    create_progress_chart(df),
    use_container_width=True
)


# --------------------------------------------------
# FITNESS DATA TABLE
# --------------------------------------------------

with st.expander("📋 View Fitness Records"):

    display_df = df.copy()

    display_df["date"] = (
        display_df["date"].dt.strftime("%Y-%m-%d")
    )

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )


st.divider()


# --------------------------------------------------
# GEMINI AI FITNESS COACH
# --------------------------------------------------

st.header("🤖 AI Fitness Coach")

st.write(
    "Ask questions about your steps, workouts, "
    "consistency, and weekly progress."
)


# Retrieve previous conversations
history = get_conversation_history(limit=50)

# Display in chronological order
for conversation in reversed(history):

    with st.chat_message("user"):
        st.write(conversation["user_question"])

    with st.chat_message("assistant"):
        st.write(conversation["ai_response"])


# Chat input
user_question = st.chat_input(
    "Ask your fitness coach a question..."
)


if user_question:

    with st.chat_message("user"):
        st.write(user_question)

    with st.chat_message("assistant"):

        with st.spinner("Your AI coach is thinking..."):

            ai_response = get_fitness_advice(
                metrics,
                user_question
            )

            st.write(ai_response)

    # Refresh to show the newly saved conversation
    st.rerun()


# --------------------------------------------------
# CONVERSATION MANAGEMENT
# --------------------------------------------------

st.divider()

st.subheader("💬 Conversation Management")

st.caption(
    f"Saved conversations: {len(history)}"
)

if history:

    if st.button(
        "🗑️ Clear Conversation History",
        type="secondary"
    ):

        clear_conversation_history()

        st.success("Conversation history cleared!")

        st.rerun()

else:

    st.info(
        "No previous conversations yet. "
        "Start chatting with your AI coach!"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    "<center>Built with Python, Streamlit, "
    "Plotly, SQLite and Google Gemini AI ❤️</center>",
    unsafe_allow_html=True
)
