"""
user_input.py
PetMatch - 사용자 정보 입력 화면 (담당: C)

역할
- 추천에 필요한 사용자 생활환경과 선호 조건을 Streamlit 화면에서 입력받는다.
- 입력값을 검증한 뒤, models.py의 UserProfile 객체로 반환한다.
"""

from dataclasses import asdict
from typing import Optional
import streamlit as st
from models import UserProfile

# ---------------------------------------------------------------------
# 1. 선택지 정의 (팀 전체가 같은 값을 쓰도록 상수로 관리)
# ---------------------------------------------------------------------
HOUSING_OPTIONS = ["아파트", "주택"]
SIZE_OPTIONS = ["소형", "중형", "대형", "상관없음"]
ACTIVITY_OPTIONS = ["낮음", "보통", "높음"]
EXPERIENCE_OPTIONS = ["처음", "경험 있음"]
CARE_TIME_OPTIONS = ["1~2시간", "3~4시간", "5시간 이상"]

# 세션 상태 저장 키
SESSION_KEY = "user_preferences"


# ---------------------------------------------------------------------
# 2. 데이터 검증 및 객체 생성 함수
# ---------------------------------------------------------------------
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


def build_user_profile(housing, size, activity, experience, care_time) -> UserProfile:
    """
    검증을 통과한 입력값으로 UserProfile 객체를 만든다.
    잘못된 값이 있으면 ValueError를 발생시킨다.
    """
    errors = validate_preferences(housing, size, activity, experience, care_time)
    if errors:
        raise ValueError(" / ".join(errors))

    return UserProfile(
        housing=housing,
        preferred_size=size,
        preferred_activity=activity,
        experience=experience,
        care_time=care_time,
    )


# ---------------------------------------------------------------------
# 3. Streamlit 화면
# ---------------------------------------------------------------------
def _show_summary(profile: UserProfile):
    """입력한 조건을 한눈에 보여준다."""
    st.markdown("#### 입력한 조건")
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"🏠 **거주 형태:** {profile.housing}")
        st.write(f"🐕 **선호 크기:** {profile.preferred_size}")
        st.write(f"🏃 **선호 활동량:** {profile.preferred_activity}")
    with col2:
        st.write(f"📚 **양육 경험:** {profile.experience}")
        st.write(f"⏰ **하루 돌봄 시간:** {profile.care_time}")


def get_user_preferences() -> Optional[UserProfile]:
    """
    PAGE 2. 사용자 정보 입력 화면을 그린다.

    반환값
    - 제출 완료: UserProfile 객체
    - 제출 전: None
    """
    st.header("🐾 나에게 맞는 보호견 찾기")
    st.write("생활환경과 원하는 조건을 선택하면, 잘 맞는 보호견을 추천해 드립니다.")

    saved: Optional[UserProfile] = st.session_state.get(SESSION_KEY)

    def _index(options, attr_name, default=0):
        """이전에 입력한 값이 있으면 그 값을 기본 선택으로 보여준다."""
        if saved is not None:
            val = getattr(saved, attr_name, None)
            if val in options:
                return options.index(val)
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
            index=_index(SIZE_OPTIONS, "preferred_size", default=3),
            horizontal=True,
        )
        activity = st.radio(
            "3. 선호 활동량",
            ACTIVITY_OPTIONS,
            index=_index(ACTIVITY_OPTIONS, "preferred_activity", default=1),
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

    profile: Optional[UserProfile] = st.session_state.get(SESSION_KEY)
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
        st.json(asdict(result))
