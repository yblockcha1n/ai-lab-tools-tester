from typing import Tuple
from PIL import Image
from io import BytesIO
from .config import Config


class ImageValidator:
    """画像ファイルのバリデーションクラス"""
    
    @staticmethod
    def validate_uploaded_file(uploaded_file) -> Tuple[bool, str]:
        """
        アップロードされたファイルを検証
        
        Args:
            uploaded_file: Streamlitのアップロードファイルオブジェクト
            
        Returns:
            Tuple[bool, str]: (検証結果, エラーメッセージ)
        """
        # ファイルサイズチェック
        if uploaded_file.size > Config.MAX_FILE_SIZE_BYTES:
            return False, f"ファイルサイズが大きすぎます（最大{Config.MAX_FILE_SIZE_MB}MB）"
        
        # ファイル形式チェック
        file_extension = uploaded_file.name.lower().split('.')[-1]
        if f".{file_extension}" not in Config.SUPPORTED_EXTENSIONS:
            return False, f"サポートされていないファイル形式です（対応形式: {', '.join(Config.SUPPORTED_FORMATS)}）"
        
        # 画像として読み込めるかチェック
        try:
            uploaded_file.seek(0)
            image = Image.open(uploaded_file)
            
            # 解像度チェック
            width, height = image.size
            
            if width < Config.MIN_WIDTH or height < Config.MIN_HEIGHT:
                return False, f"解像度が小さすぎます（最小{Config.MIN_WIDTH}x{Config.MIN_HEIGHT}px）"
            
            if width > Config.MAX_WIDTH or height > Config.MAX_HEIGHT:
                return False, f"解像度が大きすぎます（最大{Config.MAX_WIDTH}x{Config.MAX_HEIGHT}px）"
            
            # ファイルポインタを先頭に戻す
            uploaded_file.seek(0)
            
            return True, ""
            
        except Exception as e:
            return False, f"画像ファイルの読み込みに失敗しました: {str(e)}"
    
    @staticmethod
    def validate_image_file(image_path: str) -> Tuple[bool, str]:
        """
        画像ファイルパスを検証
        
        Args:
            image_path: 画像ファイルのパス
            
        Returns:
            Tuple[bool, str]: (検証結果, エラーメッセージ)
        """
        try:
            with Image.open(image_path) as image:
                width, height = image.size
                
                if width < Config.MIN_WIDTH or height < Config.MIN_HEIGHT:
                    return False, f"解像度が小さすぎます（最小{Config.MIN_WIDTH}x{Config.MIN_HEIGHT}px）"
                
                if width > Config.MAX_WIDTH or height > Config.MAX_HEIGHT:
                    return False, f"解像度が大きすぎます（最大{Config.MAX_WIDTH}x{Config.MAX_HEIGHT}px）"
                
                return True, ""
                
        except Exception as e:
            return False, f"画像ファイルの読み込みに失敗しました: {str(e)}"