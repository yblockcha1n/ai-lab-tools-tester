import base64
from io import BytesIO
from PIL import Image
from typing import Union, BinaryIO


class ImageHandler:
    """画像の読み込み、変換、保存を行うクラス"""
    
    @staticmethod
    def load_image(image_source: Union[str, BytesIO, BinaryIO]) -> Image.Image:
        """
        画像を読み込む
        
        Args:
            image_source: 画像ファイルパス、BytesIOオブジェクト、またはファイルオブジェクト
            
        Returns:
            Image.Image: PIL画像オブジェクト
        """
        return Image.open(image_source)
    
    @staticmethod
    def to_bytes(image: Image.Image, format: str = "PNG") -> bytes:
        """
        PIL画像をバイト列に変換
        
        Args:
            image: PIL画像オブジェクト
            format: 出力形式（PNG, JPEG等）
            
        Returns:
            bytes: 画像のバイト列
        """
        buffer = BytesIO()
        image.save(buffer, format=format)
        buffer.seek(0)
        return buffer.getvalue()
    
    @staticmethod
    def to_base64(image: Image.Image, format: str = "PNG") -> str:
        """
        PIL画像をBase64エンコード文字列に変換
        
        Args:
            image: PIL画像オブジェクト
            format: 出力形式（PNG, JPEG等）
            
        Returns:
            str: Base64エンコードされた画像文字列
        """
        image_bytes = ImageHandler.to_bytes(image, format)
        return base64.b64encode(image_bytes).decode('utf-8')
    
    @staticmethod
    def save_image(image: Image.Image, output_path: str, format: str = None):
        """
        画像をファイルに保存
        
        Args:
            image: PIL画像オブジェクト
            output_path: 保存先パス
            format: 出力形式（指定しない場合は拡張子から判断）
        """
        if format:
            image.save(output_path, format=format)
        else:
            image.save(output_path)
    
    @staticmethod
    def resize_image(
        image: Image.Image, 
        max_width: int = None, 
        max_height: int = None,
        maintain_aspect_ratio: bool = True
    ) -> Image.Image:
        """
        画像をリサイズ
        
        Args:
            image: PIL画像オブジェクト
            max_width: 最大幅
            max_height: 最大高さ
            maintain_aspect_ratio: アスペクト比を維持するか
            
        Returns:
            Image.Image: リサイズされた画像
        """
        if not max_width and not max_height:
            return image
        
        original_width, original_height = image.size
        
        if maintain_aspect_ratio:
            # アスペクト比を維持してリサイズ
            if max_width and max_height:
                ratio = min(max_width / original_width, max_height / original_height)
            elif max_width:
                ratio = max_width / original_width
            else:
                ratio = max_height / original_height
            
            new_width = int(original_width * ratio)
            new_height = int(original_height * ratio)
        else:
            # アスペクト比を無視してリサイズ
            new_width = max_width or original_width
            new_height = max_height or original_height
        
        return image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    @staticmethod
    def get_image_info(image: Image.Image) -> dict:
        """
        画像情報を取得
        
        Args:
            image: PIL画像オブジェクト
            
        Returns:
            dict: 画像情報（幅、高さ、形式等）
        """
        return {
            "width": image.width,
            "height": image.height,
            "format": image.format,
            "mode": image.mode,
            "size_bytes": len(ImageHandler.to_bytes(image))
        }