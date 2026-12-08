import streamlit as st
from dog_data import load_dogs
from user_input import get_user_preferences, reset_user_preferences
from recommendation import recommend_dogs
from result_output import show_results


def show_intro_page():
    """PAGE 1. 메인 소개 페이지"""
    st.title("🐶 PetMatch – 나에게 맞는 보호견 찾기")
    st.subheader("생활환경과 돌봄 여건에 꼭 맞는 보호견을 추천해 드립니다.")
    st.divider()

    st.markdown(
        """
        ### 💡 PetMatch 소개
        단순히 외모만 보고 입양을 결정하기보다, **보호자님의 생활환경과 보호견의 성향**을 비교하여
        서로에게 가장 잘 맞는 가족을 만날 수 있도록 돕는 맞춤형 입양 추천 서비스입니다.

        ### 📝 이용 방법
        1. **조건 입력**: 거주 형태, 선호 크기·활동량, 양육 경험, 하루 돌봄 가능 시간을 선택합니다.
        2. **적합도 분석**: 100점 만점 가중치 알고리즘으로 보호견들과의 궁합을 계산합니다.
        3. **TOP 3 추천 확인**: 가장 잘 맞는 보호견 3마리와 추천 이유, 상세 정보를 확인합니다.
        """
    )
    st.write("")
    if st.button("🐾 나에게 맞는 보호견 찾기 시작하기", type="primary", use_container_width=True):
        st.session_state["started"] = True
        st.rerun()


def main():
    st.set_page_config(
        page_title="PetMatch - 맞춤형 보호견 추천",
        page_icon="🐶",
        layout="centered",
    )

    if "started" not in st.session_state:
        st.session_state["started"] = False

    # PAGE 1: 시작 버튼 누르기 전에는 메인 소개 화면 표시
    if not st.session_state["started"]:
        show_intro_page()
        return

    # 상단 홈으로 돌아가기 버튼
    if st.button("← 처음으로"):
        reset_user_preferences()
        st.session_state["started"] = False
        st.rerun()

    # PAGE 2: 사용자 조건 입력 (C 모듈)
    user = get_user_preferences()

    # PAGE 3 & 4: 입력이 완료되면 데이터 로드(B) -> 추천 계산(A) -> 결과 출력(D)
    if user is not None:
        st.divider()
        try:
            dogs = load_dogs("data/dogs.csv")
        except Exception as e:
            st.error(f"보호견 데이터를 불러오는 중 오류가 발생했습니다: {e}")
            return

        results = recommend_dogs(user, dogs, top_n=3)
        show_results(results)


if __name__ == "__main__":
    main()