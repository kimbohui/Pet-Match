"""
user_input.py
PetMatch - 사용자 정보 입력 화면 (담당: C)

역할
- 추천에 필요한 사용자 생활환경과 선호 조건을 Streamlit 화면에서 입력받는다.
- 입력값을 검증한 뒤, 추천 모듈(recommendation.py)이 사용할 수 있는 형태로 반환한다.

외부에서 사용하는 함수
- get_user_preferences() : 입력 화면을 그리고, 제출되면 사용자 정보(dict)를 반환한다.
                          아직 제출 전이면 None을 반환한다.

반환 데이터 형식 (dogs.csv 항목명과 맞춤)
{
    "housing": "아파트" | "주택",
    "size": "소형" | "중형" | "대형" | "상관없음",
    "activity": "낮음" | "보통" | "높음",
    "experience": "처음" | "경험 있음",
    "care_time": "1~2시간" | "3~4시간" | "5시간 이상",
    "care_hours": 2 | 4 | 5      # dogs.csv의 required_time(정수)과 비교하기 위한 값
}
"""

import streamlit as st

# ---------------------------------------------------------------------
# 1. 선택지 정의 (팀 전체가 같은 값을 쓰도록 상수로 관리)
# ---------------------------------------------------------------------
HOUSING_OPTIONS = ["아파트", "주택"]
SIZE_OPTIONS = ["소형", "중형", "대형", "상관없음"]
ACTIVITY_OPTIONS = ["낮음", "보통", "높음"]
EXPERIENCE_OPTIONS = ["처음", "경험 있음"]
CARE_TIME_OPTIONS = ["1~2시간", "3~4시간", "5시간 이상"]

# 돌봄 가능 시간 → 숫자(시간) 변환표
# 각 구간의 최댓값을 사용한다. dogs.csv의 required_time과 비교할 때
# "사용자가 돌볼 수 있는 시간 >= 보호견에게 필요한 시간"이면 조건을 만족한다고 본다.
CARE_TIME_TO_HOURS = {
    "1~2시간": 2,
    "3~4시간": 4,
    "5시간 이상": 5,
}

# 반환 dict의 키 목록 (models.py / recommendation.py와 합의한 이름)
USER_KEYS = ["housing", "size", "activity", "experience", "care_time", "care_hours"]

# 세션 상태 저장 키
SESSION_KEY = "user_preferences"


# ---------------------------------------------------------------------
# 2. 데이터 처리 함수 (Streamlit 없이도 테스트 가능)
# ---------------------------------------------------------------------
def care_time_to_hours(care_time):
    """돌봄 가능 시간 선택지를 숫자(시간)로 바꾼다."""
    if care_time not in CARE_TIME_TO_HOURS:
        raise ValueError(f"알 수 없는 돌봄 시간 선택지입니다: {care_time}")
    return CARE_TIME_TO_HOURS[care_time]


def validate_preferences(housing, size, activity, experience, care_time):
    """
    입력값이 정해진 선택지 안에 있는지 확인한다.
    문제가 있으면 오류 메시지 리스트를, 없으면 빈 리스트를 반환한다.
    """
    checks = [
        ("거주 형태", housing, HOUSING_OPTIONS),
        ("선호하는 강아지 크기", size, SIZE_OPTIONS),
        ("선호 활동량", activity, ACTIVITY_OPTIONS),
        ("양육 경험", experience, EXPERIENCE_OPTIONS),
        ("하루 돌봄 가능 시간", care_time, CARE_TIME_OPTIONS),
    ]
    errors = []
    for label, value, options in checks:
        if value is None or value == "":
            errors.append(f"'{label}'을(를) 선택해 주세요.")
        elif value not in options:
            errors.append(f"'{label}' 값이 올바르지 않습니다: {value}")
    return errors


def build_user_profile(housing, size, activity, experience, care_time):
    """
    검증을 통과한 입력값으로 사용자 정보 dict를 만든다.
    잘못된 값이 있으면 ValueError를 발생시킨다.
    """
    errors = validate_preferences(housing, size, activity, experience, care_time)
    if errors:
        raise ValueError(" / ".join(errors))

    return {
        "housing": housing,
        "size": size,
        "activity": activity,
        "experience": experience,
        "care_time": care_time,
        "care_hours": care_time_to_hours(care_time),
    }


# ---------------------------------------------------------------------
# 3. Streamlit 화면
# ---------------------------------------------------------------------
def _show_summary(profile):
    """입력한 조건을 한눈에 보여준다."""
    st.markdown("#### 입력한 조건")
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"🏠 **거주 형태:** {profile['housing']}")
        st.write(f"🐕 **선호 크기:** {profile['size']}")
        st.write(f"🏃 **선호 활동량:** {profile['activity']}")
    with col2:
        st.write(f"📚 **양육 경험:** {profile['experience']}")
        st.write(f"⏰ **하루 돌봄 시간:** {profile['care_time']}")


def get_user_preferences():
    """
    PAGE 2. 사용자 정보 입력 화면을 그린다.

    반환값
    - 제출 완료: 사용자 정보 dict
    - 제출 전: None
    """
    st.header("🐾 나에게 맞는 보호견 찾기")
    st.write("생활환경과 원하는 조건을 선택하면, 잘 맞는 보호견을 추천해 드립니다.")

    saved = st.session_state.get(SESSION_KEY)

    def _index(options, key, default=0):
        """이전에 입력한 값이 있으면 그 값을 기본 선택으로 보여준다."""
        if saved and saved.get(key) in options:
            return options.index(saved[key])
        return default

    with st.form("user_input_form"):
        housing = st.radio(
            "1. 거주 형태",
            HOUSING_OPTIONS,
            index=_index(HOUSING_OPTIONS, "housing"),
            horizontal=True,
        )
        size = st.radio(
            "2. 선호하는 강아지 크기",
            SIZE_OPTIONS,
            index=_index(SIZE_OPTIONS, "size", default=3),
            horizontal=True,
        )
        activity = st.radio(
            "3. 선호 활동량",
            ACTIVITY_OPTIONS,
            index=_index(ACTIVITY_OPTIONS, "activity", default=1),
            horizontal=True,
            help="산책·놀이를 얼마나 자주, 오래 할 수 있는지 기준으로 골라 주세요.",
        )
        experience = st.radio(
            "4. 반려견 양육 경험",
            EXPERIENCE_OPTIONS,
            index=_index(EXPERIENCE_OPTIONS, "experience"),
            horizontal=True,
        )
        care_time = st.radio(
            "5. 하루 돌봄 가능 시간",
            CARE_TIME_OPTIONS,
            index=_index(CARE_TIME_OPTIONS, "care_time"),
            horizontal=True,
            help="산책, 식사, 놀이 등 강아지와 함께할 수 있는 시간입니다.",
        )

        submitted = st.form_submit_button("추천 받기", type="primary", use_container_width=True)

    if submitted:
        errors = validate_preferences(housing, size, activity, experience, care_time)
        if errors:
            for msg in errors:
                st.error(msg)
            return None
        profile = build_user_profile(housing, size, activity, experience, care_time)
        st.session_state[SESSION_KEY] = profile

    profile = st.session_state.get(SESSION_KEY)
    if profile:
        _show_summary(profile)
        if st.button("조건 다시 입력하기"):
            reset_user_preferences()
            st.rerun()
    return profile


def reset_user_preferences():
    """저장된 사용자 입력을 지운다."""
    st.session_state.pop(SESSION_KEY, None)


# ---------------------------------------------------------------------
# 4. 단독 실행 테스트용: streamlit run user_input.py
# ---------------------------------------------------------------------
if __name__ == "__main__":
    st.set_page_config(page_title="PetMatch - 정보 입력", page_icon="🐾")
    result = get_user_preferences()
    if result:
        st.success("입력 완료! 아래 데이터가 추천 모듈로 전달됩니다.")
        st.json(result)
