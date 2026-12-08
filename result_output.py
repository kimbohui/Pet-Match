import inspect
import os
from typing import List, Optional

import plotly.graph_objects as go
import streamlit as st
from PIL import Image

from models import RecommendationResult

# ------------------------------------------------------------------
# 설정값 (사진 폴더가 다르면 여기 한 줄만 고치면 됨)
# ------------------------------------------------------------------
IMAGE_DIR = "data/images"
TOP_N = 3

LEVEL_SCORE = {"낮음": 1, "보통": 3, "높음": 5}
SIZE_SCORE = {"소형": 1, "중형": 3, "대형": 5}
RANK_LABEL = {1: "🥇 1순위", 2: "🥈 2순위", 3: "🥉 3순위"}

SELECTED_KEY = "selected_dog_id"
SIGNATURE_KEY = "result_signature"

# Streamlit 버전에 따라 "가로 꽉 채우기" 옵션 이름이 달라서 자동으로 맞춤
if "width" in inspect.signature(st.button).parameters:
    STRETCH = {"width": "stretch"}
else:
    STRETCH = {"use_container_width": True}


# ------------------------------------------------------------------
# 내부 헬퍼
# ------------------------------------------------------------------
def _load_image(image_name: str) -> Image.Image:
    """사진을 불러오고, 파일이 없으면 회색 대체 이미지를 돌려준다."""
    path = os.path.join(IMAGE_DIR, image_name) if image_name else ""
    try:
        if path and os.path.isfile(path):
            return Image.open(path)
    except Exception:
        pass
    return Image.new("RGB", (400, 300), color=(225, 225, 225))


def _has_image(image_name: str) -> bool:
    return bool(image_name) and os.path.isfile(os.path.join(IMAGE_DIR, image_name))


def _show_dog_image(image_name: str) -> None:
    st.image(_load_image(image_name), **STRETCH)
    if not _has_image(image_name):
        st.caption("사진 준비 중")


def _score_color_text(score: float) -> str:
    if score >= 80:
        return "매우 잘 맞아요"
    if score >= 60:
        return "잘 맞아요"
    if score >= 40:
        return "보통이에요"
    return "조금 아쉬워요"


def _sorted_top(results: List[RecommendationResult]) -> List[RecommendationResult]:
    # A가 이미 정렬해서 주지만, 혹시 모르니 한 번 더 정렬
    ordered = sorted(results, key=lambda r: r.score, reverse=True)
    return ordered[:TOP_N]


def _make_radar(dog) -> go.Figure:
    labels = ["활동량", "크기", "관리 난이도", "필요 돌봄 시간"]
    values = [
        LEVEL_SCORE.get(dog.activity, 3),
        SIZE_SCORE.get(dog.size, 3),
        LEVEL_SCORE.get(dog.difficulty, 3),
        max(1, min(5, int(dog.required_time))),
    ]
    # 레이더 차트는 처음 점을 마지막에 한 번 더 넣어야 닫힌다
    fig = go.Figure(
        go.Scatterpolar(
            r=values + values[:1],
            theta=labels + labels[:1],
            fill="toself",
            name=dog.name,
        )
    )
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 5], tickvals=[1, 2, 3, 4, 5])),
        showlegend=False,
        margin=dict(l=40, r=40, t=20, b=20),
        height=340,
    )
    return fig


# ------------------------------------------------------------------
# 화면 조각
# ------------------------------------------------------------------
def _show_empty() -> None:
    st.header("🐾 추천 결과")
    st.info(
        "조건에 맞는 보호견을 찾지 못했어요.\n\n"
        "입력한 조건을 조금 넓혀서 다시 시도해 보세요. "
        "예를 들어 선호 크기를 '상관없음'으로 바꾸면 결과가 늘어날 수 있어요."
    )


def _show_card(rank: int, result: RecommendationResult) -> None:
    dog = result.dog
    with st.container(border=True):
        st.markdown(f"**{RANK_LABEL.get(rank, f'{rank}순위')}**")
        _show_dog_image(dog.image)
        st.markdown(f"### {dog.name}")
        st.caption(f"{dog.age}살 · {dog.size} · {dog.personality}")

        st.metric("적합도", f"{result.score:.0f}점")
        st.progress(max(0.0, min(1.0, result.score / 100)))
        st.caption(_score_color_text(result.score))

        st.markdown("**추천 이유**")
        if result.reasons:
            for reason in result.reasons:
                st.markdown(f"- {reason}")
        else:
            st.caption("추천 이유가 아직 없어요.")

        if st.button("상세 정보 보기", key=f"detail_btn_{dog.dog_id}", **STRETCH):
            st.session_state[SELECTED_KEY] = dog.dog_id


def _show_detail(result: RecommendationResult) -> None:
    dog = result.dog
    st.divider()
    st.subheader(f"{dog.name} 상세 정보")

    left, right = st.columns([1, 1])
    with left:
        _show_dog_image(dog.image)
    with right:
        st.markdown(f"**적합도** {result.score:.0f}점")
        st.markdown(f"**나이** {dog.age}살")
        st.markdown(f"**크기** {dog.size}")
        st.markdown(f"**성격** {dog.personality}")
        st.markdown(f"**활동량** {dog.activity}")
        st.markdown(f"**관리 난이도** {dog.difficulty}")
        st.markdown(f"**적합한 주거 형태** {dog.housing}")
        st.markdown(f"**권장 돌봄 시간** 하루 약 {dog.required_time}시간")
        if dog.available:
            st.success("현재 입양 상담이 가능해요.")
        else:
            st.warning("현재 입양 상담이 어려워요.")

    st.markdown("**특성 한눈에 보기**")
    st.plotly_chart(_make_radar(dog), **STRETCH)
    st.caption("바깥쪽일수록 높음/큼/오래 필요해요. (1~5 단계)")

    if st.button("상세 정보 닫기", key="close_detail"):
        st.session_state.pop(SELECTED_KEY, None)
        _rerun_fragment()


# ------------------------------------------------------------------
# main.py에서 호출하는 함수 (시그니처 유지)
# ------------------------------------------------------------------
# Streamlit은 버튼을 누르면 main.py 전체를 다시 실행한다.
# 그러면 C의 입력 버튼 상태가 풀려서 결과 화면이 사라질 수 있으므로,
# 결과 화면을 fragment로 감싸서 "상세 정보" 버튼은 이 화면만 다시 그리게 한다.
_fragment = getattr(st, "fragment", None) or (lambda f: f)


def _rerun_fragment() -> None:
    try:
        st.rerun(scope="fragment")
    except TypeError:  # 오래된 Streamlit 버전
        st.rerun()


def show_results(results: List[RecommendationResult]) -> None:
    _render_results(results)


@_fragment
def _render_results(results: List[RecommendationResult]) -> None:
    if not results:
        st.session_state.pop(SELECTED_KEY, None)
        st.session_state.pop(SIGNATURE_KEY, None)
        _show_empty()
        return

    top = _sorted_top(results)

    # 조건을 다시 입력해서 추천 결과가 바뀌면, 예전에 열어 둔 상세 화면은 닫는다
    signature = tuple((r.dog.dog_id, r.score) for r in top)
    if st.session_state.get(SIGNATURE_KEY) != signature:
        st.session_state[SIGNATURE_KEY] = signature
        st.session_state.pop(SELECTED_KEY, None)

    st.header(f"🐾 나에게 맞는 보호견 TOP {len(top)}")

    cols = st.columns(len(top))
    for idx, (col, result) in enumerate(zip(cols, top), start=1):
        with col:
            _show_card(idx, result)

    selected_id: Optional[str] = st.session_state.get(SELECTED_KEY)
    if selected_id:
        selected = next((r for r in top if r.dog.dog_id == selected_id), None)
        if selected:
            _show_detail(selected)
        else:
            st.session_state.pop(SELECTED_KEY, None)


# ------------------------------------------------------------------
# 단독 테스트용: streamlit run result_output.py
# (A, B, C 코드 없이 더미 데이터로 내 화면만 확인할 수 있음)
# ------------------------------------------------------------------
def _demo() -> None:
    from models import Dog

    st.title("🐶 result_output.py 단독 테스트")
    mode = st.radio("테스트 모드", ["결과 3개", "결과 없음"], horizontal=True)

    if mode == "결과 없음":
        show_results([])
        return

    dummy = [
        RecommendationResult(
            dog=Dog("DOG001", "초코", 3, "소형", "보통", "온순함", "낮음", "아파트", 3, "DOG001.jpg", True),
            score=92,
            reasons=["아파트 환경에 잘 맞아요", "초보 보호자도 돌보기 쉬워요"],
        ),
        RecommendationResult(
            dog=Dog("DOG002", "두부", 2, "중형", "높음", "활발함", "보통", "주택", 4, "DOG002.jpg", True),
            score=78,
            reasons=["활동량이 높은 편이라 산책을 좋아하는 분께 잘 맞아요"],
        ),
        RecommendationResult(
            dog=Dog("DOG003", "콩이", 5, "소형", "낮음", "차분함", "낮음", "무관", 2, "DOG003.jpg", False),
            score=64,
            reasons=["돌봄 시간이 적게 필요해요", "주거 형태 상관없이 지낼 수 있어요"],
        ),
    ]
    show_results(dummy)


if __name__ == "__main__":
    _demo()
