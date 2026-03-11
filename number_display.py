import streamlit as st

# 1. Force the page to be centered and have a dark background via CSS injection
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0e1117;
    }

    .main-container {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        width: 100%;
        position: fixed;
        top: 0;
        left: 0;
    }

    .number {
        font-family: sans-serif;
        font-size: 25px;
        font-weight: bold;
        color: white;
    }

    /* Hide the default Streamlit header and footer for a cleaner look */
    header, footer {
        visibility: hidden;
    }
    </style>

    <div class="main-container">
        <div class="number">012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789</div>
    </div>
    """,
    unsafe_allow_html=True
)
