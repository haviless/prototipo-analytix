import streamlit as st


def load_styles():
    st.markdown(
        '''
        <style>
            .stApp {
                background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
            }

            .main .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
                max-width: 1200px;
            }

            .titulo-app {
                text-align: center;
                font-size: 2.25rem;
                font-weight: 800;
                color: #0f172a;
                margin-bottom: 0.35rem;
            }

            .subtitulo-app {
                text-align: center;
                font-size: 1rem;
                color: #64748b;
                margin-bottom: 1.8rem;
            }

            .card {
                background: #ffffff;
                padding: 2rem;
                border-radius: 20px;
                border: 1px solid #e2e8f0;
                box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
            }

            .titulo-seccion {
                font-size: 1.35rem;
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

            .login-note {
                text-align: center;
                color: #64748b;
                margin-top: 1rem;
            }
        </style>
        ''',
        unsafe_allow_html=True
    )
