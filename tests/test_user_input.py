"""user_input.py 테스트 — 실행: python -m pytest tests/test_user_input.py"""

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from user_input import (  # noqa: E402
    USER_KEYS,
    build_user_profile,
    care_time_to_hours,
    validate_preferences,
)


def test_정상_입력이면_사용자_정보를_만든다():
    profile = build_user_profile("아파트", "소형", "보통", "처음", "3~4시간")
    assert profile == {
        "housing": "아파트",
        "size": "소형",
        "activity": "보통",
        "experience": "처음",
        "care_time": "3~4시간",
        "care_hours": 4,
    }


def test_반환_키가_합의한_이름과_같다():
    profile = build_user_profile("주택", "상관없음", "높음", "경험 있음", "5시간 이상")
    assert list(profile.keys()) == USER_KEYS


@pytest.mark.parametrize(
    "care_time, hours",
    [("1~2시간", 2), ("3~4시간", 4), ("5시간 이상", 5)],
)
def test_돌봄_시간을_숫자로_바꾼다(care_time, hours):
    assert care_time_to_hours(care_time) == hours


def test_없는_돌봄_시간은_오류():
    with pytest.raises(ValueError):
        care_time_to_hours("10시간")


def test_정상_입력은_검증_오류가_없다():
    assert validate_preferences("아파트", "중형", "낮음", "처음", "1~2시간") == []


def test_잘못된_선택지는_검증_오류():
    errors = validate_preferences("오피스텔", "소형", "보통", "처음", "1~2시간")
    assert len(errors) == 1
    assert "거주 형태" in errors[0]


def test_빈_값은_검증_오류():
    errors = validate_preferences("", None, "보통", "처음", "1~2시간")
    assert len(errors) == 2


def test_잘못된_값으로_만들면_ValueError():
    with pytest.raises(ValueError):
        build_user_profile("아파트", "초대형", "보통", "처음", "1~2시간")
