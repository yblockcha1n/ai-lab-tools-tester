import streamlit as st


def apply_custom_styles():
    st.markdown("""
    <style>
    /* メインコンテナ */
    .main {
        padding-top: 2rem;
    }
    
    /* タイトル */
    h1 {
        color: #1f77b4;
        padding-bottom: 1rem;
    }
    
    /* ボタン */
    .stButton > button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        font-weight: 600;
    }
    
    /* ファイルアップローダー */
    .uploadedFile {
        border-radius: 8px;
    }
    
    /* 画像コンテナ */
    .stImage {
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    /* メトリクス */
    .stMetric {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
    }
    
    /* インフォボックス */
    .stAlert {
        border-radius: 8px;
    }
    
    /* サイドバー */
    .css-1d391kg {
        padding-top: 2rem;
    }
    
    /* コードブロック */
    .stCodeBlock {
        border-radius: 8px;
    }
    
    /* 区切り線 */
    hr {
        margin: 2rem 0;
        border: none;
        border-top: 2px solid #e0e0e0;
    }
    </style>
    """, unsafe_allow_html=True)