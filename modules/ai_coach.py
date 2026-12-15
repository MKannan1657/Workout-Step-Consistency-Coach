
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from modules.memory import (
    initialize_database,
    save_conversation,
    get_conversation_history
)

# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=True)

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


def create_gemini_client():
    if not API_KEY:
        raise ValueError(
            f"Gemini API key not found. Check: {ENV_FILE}"
        )

    return genai.Client(api_key=API_KEY)


def format_conversation_history(history):
    if not history:
        return "No previous conversations available."

    formatted_history = []

    for conversation in reversed(history):
        formatted_history.append(
            f"""
User: {conversation['user_question']}

Coach: {conversation['ai_response']}
"""
        )

    return "\n".join(formatted_history)


def get_fitness_advice(metrics, user_question):
    try:
        # Initialize SQLite database
        initialize_database()

        # Retrieve previous conversations
        history = get_conversation_history(limit=10)

        previous_conversations = format_conversation_history(
            history
        )

        # Connect to Gemini
        client = create_gemini_client()

        prompt = f"""
You are a friendly and encouraging
Workout and Step Consistency Coach.

Your responsibilities:
1. Analyze the user's actual fitness statistics.
2. Explain workout and step consistency.
3. Identify positive progress.
4. Suggest realistic improvements.
5. Recommend achievable fitness goals.
6. Answer follow-up questions using conversation history.

USER FITNESS STATISTICS:
{metrics}

PREVIOUS CONVERSATION HISTORY:
{previous_conversations}

CURRENT USER QUESTION:
{user_question}

IMPORTANT RULES:
- Use the supplied fitness statistics accurately.
- Use previous conversations when relevant.
- Do not invent fitness measurements.
- Do not confuse workout consistency with step consistency.
- Never shame or discourage the user.
- Avoid extreme workout recommendations.
- Do not diagnose medical conditions.
- If information is unavailable, say so clearly.
- Give friendly, clear and practical answers.
"""

        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt,
            store=False
        )

        ai_response = (
            response.output_text
            or "Gemini returned an empty response."
        )

        # Save conversation to SQLite
        save_conversation(
            user_question,
            ai_response
        )

        return ai_response

    except Exception as error:
        return f"Gemini API error: {error}"
