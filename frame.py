import streamlit as st
import streamlit.components.v1 as components
import global_css as g_css
# import frame_option as f_option

REACT_URL = "http://localhost:5173/"

st.set_page_config(layout="wide",initial_sidebar_state="collapsed")

col1, col2, col3 = st.columns(3)

with col2:
    option=st.sidebar.radio(
        "Select a frame",
        ["📱mobile", "📟tablet", "💻desktop"],
        index=0,
        key="page",
        label_visibility="collapsed",
        horizontal=True,
    )
# st.write(option)

if option == "📱mobile":
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col2:
     components.iframe(REACT_URL, height=475, width=375, scrolling=False)
elif option == "📟tablet":
    t_col1, t_col2, t_col3 = st.columns([2, 5, 1])
    with t_col2:
      components.iframe(REACT_URL, height=475, width=820, scrolling=False)
else:
    # components.iframe(REACT_URL, height=600, width=None, scrolling=True) 
    components.iframe(REACT_URL, height=480, width=None, scrolling=True) 
# Inject CSS
st.markdown(g_css.render(), unsafe_allow_html=True)

