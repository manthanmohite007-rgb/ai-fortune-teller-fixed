
import streamlit as st
import random
import datetime

st.set_page_config(page_title="AI Fortune Teller", page_icon="🔮", layout="centered")

st.title("🔮 AI Fortune Teller")
st.write("Welcome to your mystical reading session. Ask a question, choose your vibe, and reveal your destiny!")

# User inputs
question = st.text_input("💭 What do you want to ask the fortune teller?")
style = st.selectbox("🔍 Choose your reading style", ["Tarot", "Horoscope", "Tea Leaf"])
mood = st.selectbox("🎭 Select the reading mood", ["Mysterious", "Funny", "Romantic", "Serious", "Spiritual"])
seed_value = st.text_input("🔢 Enter a lucky number (optional for same results every time)", "")

if seed_value:
    random.seed(seed_value)

generate = st.button("Reveal My Fortune ✨")

# Sample fortunes
tarot_cards = [
    "The Fool: A new journey begins — embrace it without fear.",
    "The Lovers: Choices of the heart are ahead.",
    "The Tower: Expect sudden change, but growth will follow.",
    "The Sun: Joy and success are on your path.",
    "Death: Not an end, but transformation — shed the old."
]

horoscopes = [
    "Today is a good day to listen to your intuition.",
    "Someone from your past may bring unexpected news.",
    "Financial luck is on the horizon — be wise with it.",
    "Your confidence will attract positive attention.",
    "Avoid overthinking — let the universe guide you."
]

tea_leaf_readings = [
    "A stranger’s kindness will open a new opportunity.",
    "You will soon travel to a place that refreshes your soul.",
    "Something you lost will return in a surprising way.",
    "Patience will bring you the reward you seek.",
    "Your creative spark will lead you to success."
]

# Local generator
def generate_fortune(style, mood):
    if style == "Tarot":
        base = random.choice(tarot_cards)
    elif style == "Horoscope":
        base = random.choice(horoscopes)
    else:
        base = random.choice(tea_leaf_readings)

    mood_twists = {
        "Mysterious": "The universe whispers secrets in symbols — read between the lines.",
        "Funny": "Don’t take it too seriously — unless your cat starts acting weird.",
        "Romantic": "Love’s energy dances around your aura.",
        "Serious": "Take this as a gentle nudge from fate itself.",
        "Spiritual": "Your inner light is aligning with cosmic vibrations."
    }

    result = f"{base}\n\n🪶 {mood_twists[mood]}"
    return result

# Generate and display result
if generate:
    if not question.strip():
        st.warning("Please enter a question first to receive your fortune.")
    else:
        result = generate_fortune(style, mood)
        st.success(f"✨ **Your Fortune:**\n\n{result}")

        # Store in session history
        if "history" not in st.session_state:
            st.session_state["history"] = []
        st.session_state["history"].append({
            "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "question": question,
            "fortune": result
        })

# Show history
if "history" in st.session_state and st.session_state["history"]:
    st.divider()
    st.subheader("📜 Your Reading History")
    for entry in st.session_state["history"][::-1]:
        with st.expander(f"{entry['time']} — {entry['question'][:40]}..."):
            st.write(entry["fortune"])

st.caption("🧙‍♂️ Powered by imagination — no internet or API required.")
