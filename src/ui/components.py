import streamlit as st
import requests
from typing import Tuple, Optional, List
from src.utils.config import get_api_key
from src.api.response import ExtractionElement


def render_sidebar() -> Tuple[str, str]:
    """
    サイドバーをレンダリング
    
    Returns:
        Tuple[str, str]: (APIキー, 返却形式)
    """
    with st.sidebar:
        st.header("⚙️ 設定")
        
        # APIキー入力
        st.subheader("APIキー")
        default_key = get_api_key()
        
        if default_key:
            st.success("✅ 環境変数からAPIキーを読み込みました")
            api_key = default_key
        else:
            api_key = st.text_input(
                "AILab APIキーを入力",
                type="password",
                help="APIキーは https://www.ailabtools.com/ から取得できます"
            )
        
        st.markdown("---")
        
        # 返却形式選択
        st.subheader("返却形式")
        return_form = st.radio(
            "出力形式を選択",
            options=["default", "mask"],
            format_func=lambda x: "4チャンネルPNG（デフォルト）" if x == "default" else "単一チャンネルマスク",
            help="デフォルト: 透過PNG形式\nマスク: 白黒マスク画像"
        )
        
        st.markdown("---")
        
        # 使い方
        st.subheader("📖 使い方")
        st.markdown("""
        1. APIキーを入力（または環境変数で設定）
        2. 返却形式を選択
        3. 画像をアップロード
        4. 「頭部抽出を実行」ボタンをクリック
        """)
        
        # 画像要件
        st.subheader("📋 画像要件")
        st.markdown("""
        - **形式**: JPEG, JPG, BMP, PNG
        - **サイズ**: 3MB以下
        - **解像度**: 32×32px 〜 2000×2000px
        """)
        
        # リンク
        st.markdown("---")
        st.markdown("[📚 公式ドキュメント](https://www.ailabtools.com/docs/ai-cutout/portrait/avatar-extraction/api)")
        st.markdown("[🔑 APIキー取得](https://www.ailabtools.com/)")
    
    return api_key, return_form


def render_upload_section():
    """
    ファイルアップロードセクションをレンダリング
    
    Returns:
        UploadedFile: アップロードされたファイル（またはNone）
    """
    uploaded_file = st.file_uploader(
        "画像ファイルを選択",
        type=["jpg", "jpeg", "png", "bmp"],
        help="対応形式: JPEG, JPG, PNG, BMP（最大3MB、解像度32×32〜2000×2000px）"
    )
    
    return uploaded_file


def render_result_section(elements: List[ExtractionElement]):
    """
    結果セクションをレンダリング
    
    Args:
        elements: 抽出された要素のリスト
    """
    for idx, element in enumerate(elements, 1):
        st.markdown(f"### 結果 {idx}")
        
        # 画像表示
        try:
            response = requests.get(element.image_url, timeout=10)
            response.raise_for_status()
            st.image(response.content, use_container_width=True)
            
            # 情報表示
            col1, col2 = st.columns(2)
            with col1:
                st.metric("幅", f"{element.width}px")
                st.metric("X座標", f"{element.x}px")
            with col2:
                st.metric("高さ", f"{element.height}px")
                st.metric("Y座標", f"{element.y}px")
            
            # ダウンロードボタン
            st.download_button(
                label="📥 画像をダウンロード",
                data=response.content,
                file_name=f"extracted_head_{idx}.png",
                mime="image/png",
                use_container_width=True
            )
            
            # URLも表示
            with st.expander("🔗 画像URL（24時間有効）"):
                st.code(element.image_url, language=None)
            
        except Exception as e:
            st.error(f"画像の読み込みに失敗しました: {str(e)}")
        
        if idx < len(elements):
            st.markdown("---")