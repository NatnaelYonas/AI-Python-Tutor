import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
# -----------------------------
# AI Tutor for Introductory Python Programming
# -----------------------------

st.set_page_config(page_title="AI Python Tutor", page_icon="🐍", layout="centered")

st.title("🐍 AI Tutor for Introductory Python Programming")
st.write("Ask questions about Python basics, debugging, examples, exercises, or feedback.")

# Get API key from Streamlit secrets or environment variable
api_key = None

try:
    api_key = st.secrets["OPENAI_API_KEY"]
except Exception:
    api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.warning("Please add your OpenAI API key before using the tutor.")
    st.info("Create a .env file or use Streamlit secrets with OPENAI_API_KEY.")
    st.stop()

client = OpenAI(api_key=api_key)


def detect_mode(user_input):
    """
    Detects what type of tutoring help the student wants.
    This supports the required Core Tutoring Modules.
    """
    text = user_input.lower()

    if "error" in text or "debug" in text or "doesn't work" in text or "does not work" in text or "traceback" in text:
        return "Error Debugger"
    elif "example" in text or "show me" in text or "code for" in text:
        return "Code Example Generator"
    elif "exercise" in text or "practice" in text or "problem" in text or "quiz" in text:
        return "Exercise Creator"
    elif "explain" in text or "what is" in text or "how does" in text:
        return "Concept Explainer"
    else:
        return "Feedback Provider"


def build_prompt(mode, user_input):
    """
    Creates a structured prompt based on the selected tutoring mode.
    """
    system_prompt = """
You are an AI tutor for beginner Python programming students.

Your goals:
1. Explain concepts simply.
2. Help debug beginner Python code.
3. Give short code examples with comments.
4. Create beginner-friendly practice exercises.
5. Give encouraging and constructive feedback.

Rules:
- Be clear and beginner-friendly.
- Do not give overly advanced explanations.
- Use simple Python examples.
- When debugging, explain the problem and provide a corrected version.
- When giving feedback, be kind and helpful.
- Format your answer with clear headings.
"""

    user_prompt = f"""
Tutoring Mode: {mode}

Student Input:
{user_input}

Please respond using this structure when useful:

Concept Explanation:
Code Example:
Practice Exercise:
Feedback:
Key Takeaway:
"""

    return system_prompt, user_prompt


def ask_tutor(user_input):
    mode = detect_mode(user_input)
    system_prompt, user_prompt = build_prompt(mode, user_input)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.4
    )

    answer = response.choices[0].message.content

    # Token and cost information for project requirement
    usage = response.usage
    prompt_tokens = usage.prompt_tokens if usage else 0
    completion_tokens = usage.completion_tokens if usage else 0
    total_tokens = usage.total_tokens if usage else 0

    return mode, answer, prompt_tokens, completion_tokens, total_tokens


with st.sidebar:
    st.header("Required Tutor Modules")
    st.write("✅ Concept Explainer")
    st.write("✅ Code Example Generator")
    st.write("✅ Error Debugger")
    st.write("✅ Exercise Creator")
    st.write("✅ Feedback Provider")
    st.divider()
    st.write("This app also displays token usage for API cost analysis.")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_area(
    "Enter your Python question or code:",
    height=180,
    placeholder="Example: Explain what a for loop does."
)

if st.button("Ask Tutor"):
    if user_input.strip() == "":
        st.error("Please type a question or code snippet first.")
    else:
        with st.spinner("Tutor is thinking..."):
            mode, answer, prompt_tokens, completion_tokens, total_tokens = ask_tutor(user_input)

        st.subheader(f"Detected Mode: {mode}")
        st.markdown(answer)

        st.subheader("Tokenization / API Usage")
        st.write(f"Prompt tokens: {prompt_tokens}")
        st.write(f"Completion tokens: {completion_tokens}")
        st.write(f"Total tokens: {total_tokens}")

        st.session_state.history.append({
            "question": user_input,
            "mode": mode,
            "answer": answer,
            "tokens": total_tokens
        })

if st.session_state.history:
    st.divider()
    st.subheader("Conversation History")
    for i, item in enumerate(reversed(st.session_state.history), 1):
        with st.expander(f"{i}. {item['mode']} — {item['tokens']} tokens"):
            st.write("Student input:")
            st.code(item["question"])
            st.write("Tutor response:")
            st.markdown(item["answer"])
