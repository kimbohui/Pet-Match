# 기본 틀
import streamlit as st
from typing import List
from models import RecommendationResult

def show_results(results: List[RecommendationResult]) -> None:
    # TODO: D 담당자가 추천 결과 TOP 3 및 상세 정보 화면 구현
    st.info("추천 결과 화면 구현 예정 (D 담당)")