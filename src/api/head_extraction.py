from typing import Optional, BinaryIO
from .client import AILabClient
from .response import APIResponse


class HeadExtractionAPI:
    """Head Extraction APIのラッパークラス"""
    
    ENDPOINT = "/api/cutout/portrait/avatar-extraction"
    
    def __init__(self, api_key: str):
        """
        Args:
            api_key: AILab API キー
        """
        self.client = AILabClient(api_key)
    
    def extract(
        self, 
        image_file: BinaryIO,
        filename: str,
        return_form: Optional[str] = None
    ) -> APIResponse:
        """
        画像から頭部を抽出
        
        Args:
            image_file: 画像ファイルオブジェクト（バイナリモード）
            filename: ファイル名
            return_form: 返却形式（'mask' または None）
                - None: 4チャンネルPNG（デフォルト）
                - 'mask': 単一チャンネルマスク
        
        Returns:
            APIResponse: 抽出結果を含むレスポンス
            
        Raises:
            Exception: API呼び出しが失敗した場合
        """
        files = {
            'image': (filename, image_file, self._get_mime_type(filename))
        }
        
        data = {}
        if return_form:
            data['return_form'] = return_form
        
        return self.client.post(
            endpoint=self.ENDPOINT,
            files=files,
            data=data
        )
    
    @staticmethod
    def _get_mime_type(filename: str) -> str:
        """
        ファイル名からMIMEタイプを取得
        
        Args:
            filename: ファイル名
            
        Returns:
            str: MIMEタイプ
        """
        extension = filename.lower().split('.')[-1]
        mime_types = {
            'jpg': 'image/jpeg',
            'jpeg': 'image/jpeg',
            'png': 'image/png',
            'bmp': 'image/bmp'
        }
        return mime_types.get(extension, 'application/octet-stream')
    
    def close(self):
        """クライアントをクローズ"""
        self.client.close()