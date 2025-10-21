import requests
from typing import Dict, Any, Optional
from .response import APIResponse


class AILabClient:
    """AILab API通信の基底クラス"""
    
    BASE_URL = "https://www.ailabapi.com"
    
    def __init__(self, api_key: str):
        """
        Args:
            api_key: AILab API キー
        """
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update(self._get_default_headers())
    
    def _get_default_headers(self) -> Dict[str, str]:
        """デフォルトのHTTPヘッダーを取得"""
        return {
            "ailabapi-api-key": self.api_key
        }
    
    def post(
        self, 
        endpoint: str, 
        files: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None
    ) -> APIResponse:
        """
        POSTリクエストを送信
        
        Args:
            endpoint: APIエンドポイント（/api/...）
            files: アップロードするファイル
            data: フォームデータ
            
        Returns:
            APIResponse: パース済みのレスポンス
            
        Raises:
            requests.exceptions.RequestException: リクエスト失敗時
        """
        url = f"{self.BASE_URL}{endpoint}"
        
        try:
            response = self.session.post(
                url,
                files=files,
                data=data,
                timeout=30
            )
            response.raise_for_status()
            
            return APIResponse(response.json())
            
        except requests.exceptions.Timeout:
            raise Exception("リクエストがタイムアウトしました")
        except requests.exceptions.ConnectionError:
            raise Exception("接続エラーが発生しました")
        except requests.exceptions.HTTPError as e:
            raise Exception(f"HTTPエラー: {e.response.status_code}")
        except requests.exceptions.RequestException as e:
            raise Exception(f"リクエストエラー: {str(e)}")
    
    def close(self):
        """セッションをクローズ"""
        self.session.close()