import streamlit as st

def init_history():
    if "history" not in st.session_state:
        st.session_state.history = []

def add_history(q, a):
    st.session_state.history.append({
        "question": q,
        "answer": a
    })