from dataclasses import dataclass
from typing import List, Optional


@dataclass
class BoundingBox:
    """抽出された頭部の境界ボックス"""
    x: int  # 左上のX座標
    y: int  # 左上のY座標
    width: int  # 幅
    height: int  # 高さ
    
    def to_dict(self) -> dict:
        """辞書形式に変換"""
        return {
            "x": self.x,
            "y": self.y,
            "width": self.width,
            "height": self.height
        }
    
    @property
    def center_x(self) -> float:
        """中心のX座標"""
        return self.x + self.width / 2
    
    @property
    def center_y(self) -> float:
        """中心のY座標"""
        return self.y + self.height / 2
    
    @property
    def area(self) -> int:
        """面積"""
        return self.width * self.height


@dataclass
class ExtractionResult:
    """頭部抽出結果"""
    image_url: str  # 抽出された画像のURL
    bounding_box: BoundingBox  # 境界ボックス
    confidence: Optional[float] = None  # 信頼度（将来的な拡張用）
    
    def to_dict(self) -> dict:
        """辞書形式に変換"""
        result = {
            "image_url": self.image_url,
            "bounding_box": self.bounding_box.to_dict()
        }
        if self.confidence is not None:
            result["confidence"] = self.confidence
        return result
    
    @classmethod
    def from_api_element(cls, element: dict) -> "ExtractionResult":
        """
        APIレスポンスの要素から生成
        
        Args:
            element: APIレスポンスのelements配列の要素
            
        Returns:
            ExtractionResult: 抽出結果オブジェクト
        """
        bounding_box = BoundingBox(
            x=element.get("x", 0),
            y=element.get("y", 0),
            width=element.get("width", 0),
            height=element.get("height", 0)
        )
        
        return cls(
            image_url=element.get("image_url", ""),
            bounding_box=bounding_box
        )


@dataclass
class ExtractionResults:
    """複数の抽出結果を管理するコンテナ"""
    results: List[ExtractionResult]
    request_id: str = ""
    
    def __len__(self) -> int:
        """結果の数"""
        return len(self.results)
    
    def __iter__(self):
        """イテレータ"""
        return iter(self.results)
    
    def __getitem__(self, index: int) -> ExtractionResult:
        """インデックスアクセス"""
        return self.results[index]
    
    def to_dict(self) -> dict:
        """辞書形式に変換"""
        return {
            "request_id": self.request_id,
            "results": [result.to_dict() for result in self.results],
            "count": len(self.results)
        }
    
    @property
    def has_results(self) -> bool:
        """結果が存在するか"""
        return len(self.results) > 0
    
    def get_largest_detection(self) -> Optional[ExtractionResult]:
        """
        最も大きい検出結果を取得
        
        Returns:
            Optional[ExtractionResult]: 最大の検出結果（結果がない場合はNone）
        """
        if not self.has_results:
            return None
        
        return max(self.results, key=lambda r: r.bounding_box.area)