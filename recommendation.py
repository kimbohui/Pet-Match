# 기본 틀
from typing import List
from models import UserProfile, Dog, RecommendationResult

def calculate_score(user: UserProfile, dog: Dog) -> float:
    return 0.0

def generate_reasons(user: UserProfile, dog: Dog) -> List[str]:
    return []

def recommend_dogs(user: UserProfile, dogs: List[Dog], top_n: int = 3) -> List[RecommendationResult]:
    # TODO: A 팀장이 점수 계산 및 TOP 3 정렬 로직 구현
    return []