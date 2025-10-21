import streamlit as st
from io import BytesIO
from PIL import Image

from src.api import HeadExtractionAPI
from src.utils.config import get_api_key
from src.utils.validator import ImageValidator
from src.utils.image_handler import ImageHandler
from .components import render_sidebar, render_upload_section, render_result_section
from .styles import apply_custom_styles


def run_app():
    """メインアプリケーションを実行"""
    
    # カスタムスタイルを適用
    apply_custom_styles()
    
    # タイトル
    st.title("✂️ Head Extraction Tool")
    st.markdown("AIを使用して画像から頭部領域を自動抽出します")
    
    # サイドバー
    api_key, return_form = render_sidebar()
    
    # メインコンテンツ
    st.markdown("---")
    
    # 画像アップロードセクション
    uploaded_file = render_upload_section()
    
    if uploaded_file is not None:
        # 画像のバリデーション
        validator = ImageValidator()
        is_valid, error_message = validator.validate_uploaded_file(uploaded_file)
        
        if not is_valid:
            st.error(f"❌ {error_message}")
            return
        
        # 画像プレビュー
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📥 アップロード画像")
            image = Image.open(uploaded_file)
            st.image(image, use_container_width=True)
            
            # 画像情報
            st.info(f"""
            **ファイル名**: {uploaded_file.name}  
            **サイズ**: {uploaded_file.size / 1024:.2f} KB  
            **解像度**: {image.width} x {image.height} px
            """)
        
        with col2:
            st.subheader("🎯 抽出結果")
            result_placeholder = st.empty()
        
        # 実行ボタン
        st.markdown("---")
        if st.button("🚀 頭部抽出を実行", type="primary", use_container_width=True):
            if not api_key:
                st.error("❌ APIキーが設定されていません。サイドバーでAPIキーを入力してください。")
                return
            
            with st.spinner("処理中... しばらくお待ちください"):
                try:
                    # APIリクエスト
                    api = HeadExtractionAPI(api_key)
                    
                    # ファイルポインタを先頭に戻す
                    uploaded_file.seek(0)
                    
                    # API呼び出し
                    response = api.extract(
                        image_file=uploaded_file,
                        filename=uploaded_file.name,
                        return_form=return_form if return_form != "default" else None
                    )
                    
                    # 結果の処理
                    if response.is_success():
                        elements = response.get_elements()
                        
                        if elements:
                            with result_placeholder.container():
                                render_result_section(elements)
                            st.success("✅ 抽出が完了しました!")
                        else:
                            st.warning("⚠️ 頭部が検出されませんでした。")
                    else:
                        st.error(f"❌ エラー: {response.get_error_message()}")
                    
                    api.close()
                    
                except Exception as e:
                    st.error(f"❌ エラーが発生しました: {str(e)}")
    else:
        st.info("👆 画像ファイルをアップロードしてください")