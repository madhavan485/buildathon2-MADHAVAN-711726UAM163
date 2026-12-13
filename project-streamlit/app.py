"""
My Buildathon 2 project (Streamlit)
TODO: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

# ---------- 1. Page setup ----------
# TODO: your app's name and an emoji
st.set_page_config(page_title="My Project", page_icon="🚀")


# ---------- 2. Memory (session_state) ----------
# Everything your app must REMEMBER between clicks goes here.
# (Remember: every click reruns this whole file from the top.)
# TODO: add what your app needs, e.g. st.session_state.score = 0
if "entries" not in st.session_state:
    st.session_state.entries = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("TODO: one line about your app, and your name")


# ---------- 4. Title ----------
st.title("🚀 My Project")
st.caption("TODO: say in one sentence what your app does")


# ---------- 5. Inputs ----------
# TODO: replace with your inputs (text_input, number_input, selectbox, slider...)
text = st.text_input("Type something")


# ---------- 6. Action + logic ----------
# TODO: replace with what should happen when the user clicks
if st.button("Add"):
    if text:
        st.session_state.entries.append(text)
        st.success(f"Added: {text}")
    else:
        st.warning("Please type something first.")


# ---------- 7. Output ----------
# TODO: show your results: st.write, st.metric, st.table, st.bar_chart...
st.subheader("Your items")
if st.session_state.entries:
    for number, item in enumerate(st.session_state.entries, start=1):
        st.write(f"{number}. {item}")
else:
    st.info("Nothing yet. Add something above!")
import streamlit as st

# --- Text ---
st.title("Big title")
st.header("Section")
st.write("Anything: text, numbers, lists, tables")
st.markdown("**bold** and *italic*")

# --- Inputs (each one returns the current value) ---
name   = st.text_input("Name")
age    = st.number_input("Age", min_value=0, max_value=120, value=18)
level  = st.slider("Level", 1, 10, 5)
dept   = st.selectbox("Department", ["CSE", "ECE", "MECH"])
choice = st.radio("Pick one", ["Yes", "No"])
agree  = st.checkbox("I agree")
when   = st.date_input("Date")

# --- Buttons ---
if st.button("Submit"):
    st.write("Clicked!")

# --- Messages ---
st.success("Done!")
st.error("Oops")
st.warning("Careful")
st.info("FYI")
st.balloons()          # 🎈 celebration

# --- Layout ---
col1, col2 = st.columns(2)
col1.metric("Score", 42)
with st.sidebar:
    st.write("Sidebar stuff")
tab1, tab2 = st.tabs(["Home", "Stats"])

# --- Data and charts ---
data = {"Subject": ["Maths", "Physics"], "Marks": [88, 76]}
st.table(data)
st.bar_chart(data, x="Subject", y="Marks")

# --- Remember values between reruns ---
if "score" not in st.session_state:
    st.session_state.score = 0
if st.button("+1"):
    st.session_state.score += 1
st.write("Score:", st.session_state.score)
