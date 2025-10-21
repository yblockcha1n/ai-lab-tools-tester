import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

def get_api_key() -> Optional[str]:
    """
    環境変数からAPIキーを取得
    
    Returns:
        Optional[str]: APIキー（設定されていない場合はNone）
    """
    return os.getenv("AILAB_API_KEY")


class Config:
    """アプリケーション設定クラス"""
    
    # API設定
    API_KEY = get_api_key()
    
    # 画像制限
    MAX_FILE_SIZE_MB = 3
    MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024
    
    MIN_WIDTH = 32
    MIN_HEIGHT = 32
    MAX_WIDTH = 5000
    MAX_HEIGHT = 5000
    
    # サポートされるファイル形式
    SUPPORTED_FORMATS = ["JPEG", "JPG", "PNG", "BMP"]
    SUPPORTED_EXTENSIONS = [".jpg", ".jpeg", ".png", ".bmp"]
    
    # タイムアウト設定
    API_TIMEOUT = 30
    IMAGE_DOWNLOAD_TIMEOUT = 10