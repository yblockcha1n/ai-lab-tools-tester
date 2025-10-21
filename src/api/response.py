from typing import Dict, Any, Optional, List
from dataclasses import dataclass


@dataclass
class ErrorDetail:
    """エラー詳細"""
    status_code: int
    code: str
    code_message: str
    message: str


@dataclass
class ExtractionElement:
    """抽出された要素"""
    image_url: str
    width: int
    height: int
    x: int
    y: int


class APIResponse:
    """AILab APIレスポンスのラッパークラス"""
    
    def __init__(self, response_data: Dict[str, Any]):
        """
        Args:
            response_data: APIからのJSONレスポンス
        """
        self.raw_data = response_data
        self.request_id = response_data.get("request_id", "")
        self.log_id = response_data.get("log_id", "")
        self.error_code = response_data.get("error_code", 0)
        self.error_msg = response_data.get("error_msg", "")
        
        # エラー詳細
        error_detail_data = response_data.get("error_detail", {})
        self.error_detail = ErrorDetail(
            status_code=error_detail_data.get("status_code", 200),
            code=error_detail_data.get("code", ""),
            code_message=error_detail_data.get("code_message", ""),
            message=error_detail_data.get("message", "")
        )
        
        # データ部分
        self.data = response_data.get("data", {})
    
    def is_success(self) -> bool:
        """
        リクエストが成功したかどうか
        
        Returns:
            bool: 成功した場合True
        """
        return self.error_code == 0 and self.error_detail.status_code == 200
    
    def get_elements(self) -> List[ExtractionElement]:
        """
        抽出された要素のリストを取得
        
        Returns:
            List[ExtractionElement]: 抽出要素のリスト
        """
        elements_data = self.data.get("elements", [])
        return [
            ExtractionElement(
                image_url=elem.get("image_url", ""),
                width=elem.get("width", 0),
                height=elem.get("height", 0),
                x=elem.get("x", 0),
                y=elem.get("y", 0)
            )
            for elem in elements_data
        ]
    
    def get_error_message(self) -> str:
        """
        エラーメッセージを取得
        
        Returns:
            str: エラーメッセージ
        """
        if self.error_msg:
            return self.error_msg
        if self.error_detail.message:
            return self.error_detail.message
        return "不明なエラーが発生しました"