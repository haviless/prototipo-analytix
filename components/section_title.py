import streamlit as st


def render_section_title(title: str, icon: str = ""):
    st.markdown(
        f'''
        <div class="section-header">
            <h3>{icon} {title}</h3>
        </div>
        ''',
        unsafe_allow_html=True
    )
