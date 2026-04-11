import streamlit as st


def load_styles():
    st.markdown(
        '''
        <style>
            .stApp {
                background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
            }
            .main .block-container {
                padding-top: 1.5rem;
                padding-bottom: 2rem;
                max-width: 1300px;
            }
            .titulo-app {
                text-align: center;
                font-size: 2.2rem;
                font-weight: 800;
                color: #0f172a;
                margin-bottom: 0.35rem;
            }
            .subtitulo-app {
                text-align: center;
                font-size: 1rem;
                color: #64748b;
                margin-bottom: 1.5rem;
            }
            .card {
                background: #ffffff;
                padding: 1.5rem;
                border-radius: 18px;
                border: 1px solid #e2e8f0;
                box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
            }
            .titulo-seccion {
                font-size: 1.25rem;
                font-weight: 700;
                color: #0f172a;
                margin-bottom: 1rem;
            }
            .texto-centro {
                text-align: center;
                color: #475569;
                font-size: 0.95rem;
            }
            .enlace-falso {
                color: #2563eb;
                font-weight: 600;
                text-decoration: none;
            }
            .menu-title {
                font-size: 1rem;
                font-weight: 700;
                color: #0f172a;
                margin-bottom: 0.5rem;
            }
            .section-note {
                padding: 0.85rem 1rem;
                border-radius: 12px;
                background: #eff6ff;
                border: 1px solid #bfdbfe;
                color: #1e3a8a;
                font-size: 0.92rem;
                margin-top: 1rem;
            }
            .section-header {
                background-color: #f1f5f9;
                padding: 12px 16px;
                border-radius: 10px;
                margin-bottom: 18px;
                border: 1px solid #e2e8f0;
            }
            .section-header h3 {
                margin: 0;
                color: #0f172a;
            }
        </style>
        ''',
        unsafe_allow_html=True
    )
