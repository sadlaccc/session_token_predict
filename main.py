import streamlit as st
import secrets
import math
from collections import Counter

st.set_page_config(page_title="Secure Token Lab", page_icon="🔐")

st.title("Secure Token Lab")
st.write("A small playground for safe token generation and randomness checks")

st.header("Generate a fresh secure token")
size = st.slider("Token size in bytes", min_value=16, max_value=64, value=32)
if st.button("Generate token"):
    token = secrets.token_urlsafe(size)
    st.code(token)

st.header("Randomness and entropy check")
st.write("Enter a few **non secret** sample strings to examine character distribution")

samples = st.text_area("Enter sample lines")
if st.button("Analyze"):
    lines = [s for s in samples.splitlines() if s.strip()]
    if not lines:
        st.error("Please enter at least one non secret sample")
    else:
        joined = "".join(lines)
        freq = Counter(joined)
        total = len(joined)

        st.subheader("Character frequencies")
        st.write({ch: count for ch, count in freq.items()})

        st.subheader("Shannon entropy estimate")
        entropy = 0
        for count in freq.values():
            p = count / total
            entropy -= p * math.log2(p)
        st.write(f"Estimated entropy per character: {entropy:.4f} bits")

st.header("About")
st.write("This app generates strong tokens using the Python secrets module and provides simple randomness checks for educational purposes only.")
