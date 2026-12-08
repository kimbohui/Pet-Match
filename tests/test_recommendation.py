import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import UserProfile, Dog
from recommendation import calculate_score, recommend_dogs


def get_sample_dogs():
    return [
        Dog("DOG001", "초코", 3, "소형", "보통", "온순함", "낮음", "아파트", 3, "DOG001.jpg", True),
        Dog("DOG002", "두부", 2, "중형", "높음", "활발함", "보통", "주택", 4, "DOG002.jpg", True),
        Dog("DOG003", "콩이", 5, "소형", "낮음", "차분함", "낮음", "무관", 2, "DOG003.jpg", True),
        Dog("DOG004", "해피", 4, "대형", "높음", "사교적", "높음", "주택", 5, "DOG004.jpg", False),  # 입양 불가
    ]


def test_perfect_match():
    user = UserProfile(
        housing="아파트",
        preferred_size="소형",
        preferred_activity="보통",
        experience="처음",
        care_time="3~4시간",
    )
    dogs = get_sample_dogs()
    results = recommend_dogs(user, dogs, top_n=3)

    assert len(results) == 3
    assert results[0].dog.name == "초코"
    assert results[0].score == 100.0
    assert len(results[0].reasons) > 0


def test_exclude_unavailable():
    user = UserProfile("주택", "대형", "높음", "경험 있음", "5시간 이상")
    dogs = get_sample_dogs()
    results = recommend_dogs(user, dogs, top_n=5)

    # 해피(DOG004)는 available=False 이므로 결과에 포함되면 안 됨
    dog_ids = [r.dog.dog_id for r in results]
    assert "DOG004" not in dog_ids