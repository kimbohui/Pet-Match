# 데이터 규격 
from dataclasses import dataclass
from typing import List

@dataclass
class UserProfile:
    housing: str          # "아파트" | "주택"
    preferred_size: str   # "소형" | "중형" | "대형" | "상관없음"
    preferred_activity: str  # "낮음" | "보통" | "높음"
    experience: str       # "처음" | "경험 있음"
    care_time: str        # "1~2시간" | "3~4시간" | "5시간 이상"

@dataclass
class Dog:
    dog_id: str           # 예: "DOG001"
    name: str             # 예: "초코"
    age: int              # 예: 3
    size: str             # "소형" | "중형" | "대형"
    activity: str         # "낮음" | "보통" | "높음"
    personality: str      # 예: "온순함"
    difficulty: str       # "낮음" | "보통" | "높음"
    housing: str          # "아파트" | "주택" | "무관"
    required_time: int    # 권장 돌봄 시간 (숫자: 1~5)
    image: str            # 예: "DOG001.jpg"
    available: bool       # True | False

@dataclass
class RecommendationResult:
    dog: Dog
    score: float          # 총점 (0 ~ 100)
    reasons: List[str]    # 추천 이유 문장 리스트