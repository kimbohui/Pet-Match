from typing import List
from models import UserProfile, Dog, RecommendationResult

# 활동량 단계 매핑 (부분 점수 계산용)
ACTIVITY_LEVEL = {"낮음": 1, "보통": 2, "높음": 3}

# 사용자 하루 돌봄 가능 시간 구간 매핑 (최대 가능 시간 기준)
CARE_TIME_MAX = {
    "1~2시간": 2,
    "3~4시간": 4,
    "5시간 이상": 6,
}


def calculate_activity_score(user: UserProfile, dog: Dog) -> float:
    """1. 활동량 일치 (배점 30점)"""
    u_act = ACTIVITY_LEVEL.get(user.preferred_activity, 2)
    d_act = ACTIVITY_LEVEL.get(dog.activity, 2)
    diff = abs(u_act - d_act)

    if diff == 0:
        return 30.0
    elif diff == 1:
        return 15.0  # 1단계 차이(예: 보통 vs 높음)는 절반 점수
    return 0.0


def calculate_size_score(user: UserProfile, dog: Dog) -> float:
    """2. 선호 크기 일치 (배점 25점)"""
    if user.preferred_size == "상관없음" or user.preferred_size == dog.size:
        return 25.0
    return 0.0


def calculate_housing_score(user: UserProfile, dog: Dog) -> float:
    """3. 거주환경 적합성 (배점 20점)"""
    if dog.housing == "무관" or user.housing == dog.housing:
        return 20.0
    # 강아지는 아파트 권장인데 사용자가 주택에 사는 경우(공간이 더 넓으므로 부분 허용)
    if dog.housing == "아파트" and user.housing == "주택":
        return 15.0
    return 0.0


def calculate_care_time_score(user: UserProfile, dog: Dog) -> float:
    """4. 돌봄 가능 시간 (배점 15점)"""
    user_max_time = CARE_TIME_MAX.get(user.care_time, 2)
    if user_max_time >= dog.required_time:
        return 15.0
    elif user_max_time + 1 == dog.required_time:
        return 7.5  # 1시간 정도 부족한 경우 부분 점수
    return 0.0


def calculate_experience_score(user: UserProfile, dog: Dog) -> float:
    """5. 양육 경험 및 관리 난이도 (배점 10점)"""
    if user.experience == "경험 있음":
        return 10.0
    # 양육 경험이 '처음'인 경우 관리 난이도에 따라 차등 배점
    if dog.difficulty == "낮음":
        return 10.0
    elif dog.difficulty == "보통":
        return 5.0
    return 0.0  # 초보자에게 관리 난이도 '높음'은 0점


def calculate_score(user: UserProfile, dog: Dog) -> float:
    """항목별 점수를 합산하여 총점(0~100점) 반환"""
    total = (
        calculate_activity_score(user, dog)
        + calculate_size_score(user, dog)
        + calculate_housing_score(user, dog)
        + calculate_care_time_score(user, dog)
        + calculate_experience_score(user, dog)
    )
    return round(total, 1)


def generate_reasons(user: UserProfile, dog: Dog) -> List[str]:
    """사용자 조건과 잘 맞는 구체적인 추천 이유 문장 생성"""
    reasons: List[str] = []

    if user.preferred_activity == dog.activity:
        reasons.append(f"원하시는 활동량('{dog.activity}')과 딱 맞아요.")
    elif abs(ACTIVITY_LEVEL.get(user.preferred_activity, 2) - ACTIVITY_LEVEL.get(dog.activity, 2)) == 1:
        reasons.append(f"활동량('{dog.activity}')이 선호도와 무난하게 어울려요.")

    if user.preferred_size == "상관없음":
        reasons.append(f"크기 제한 없이 키우기 좋은 {dog.size}견이에요.")
    elif user.preferred_size == dog.size:
        reasons.append(f"선호하시는 {dog.size}견 크기와 일치해요.")

    if dog.housing == "무관":
        reasons.append("어떤 주거 환경에서도 잘 적응하는 친구예요.")
    elif user.housing == dog.housing:
        reasons.append(f"현재 거주 중인 '{user.housing}' 환경에서 생활하기 적합해요.")

    user_max_time = CARE_TIME_MAX.get(user.care_time, 2)
    if user_max_time >= dog.required_time:
        reasons.append(f"하루 권장 돌봄 시간({dog.required_time}시간)을 충분히 채워줄 수 있어요.")

    if user.experience == "처음" and dog.difficulty == "낮음":
        reasons.append("관리 난이도가 낮아 초보 보호자님도 부담 없이 함께할 수 있어요.")
    elif user.experience == "경험 있음":
        reasons.append(f"양육 경험을 살려 '{dog.personality}' 성격을 잘 케어할 수 있어요.")

    # 일치 항목이 적어 문장이 비어 있을 때 기본 문구 보완
    if not reasons:
        reasons.append(f"'{dog.personality}' 성격을 가진 매력적인 친구예요.")

    return reasons


def recommend_dogs(
    user: UserProfile, dogs: List[Dog], top_n: int = 3
) -> List[RecommendationResult]:
    """입양 가능한 보호견 중 적합도 점수가 높은 상위 N마리 추천"""
    if not dogs:
        return []

    results: List[RecommendationResult] = []
    for dog in dogs:
        # 입양 불가능(available=False) 상태인 보호견 제외
        if not dog.available:
            continue

        score = calculate_score(user, dog)
        reasons = generate_reasons(user, dog)
        results.append(RecommendationResult(dog=dog, score=score, reasons=reasons))

    # 점수 내림차순 정렬 (동점일 경우 권장 돌봄 시간이 적은 순 -> 이름순 정렬)
    results.sort(key=lambda r: (-r.score, r.dog.required_time, r.dog.name))
    return results[:top_n]