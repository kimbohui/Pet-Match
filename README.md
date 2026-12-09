# 🐶 PetMatch – AI 기반 맞춤형 보호견 입양 추천 서비스

## 1. 프로젝트 개요
**PetMatch**는 입양 희망자의 주거 환경, 선호하는 반려견 크기 및 활동량, 양육 경험, 하루 돌봄 가능 시간을 종합적으로 분석하여 가장 잘 맞는 보호견 **TOP 3**를 추천하는 웹 애플리케이션입니다.
* **개발 목적:** 외모 위주의 충동 입양을 줄이고, 보호자의 실제 생활 여건과 보호견의 성향을 정량적으로 매칭하여 파양률을 낮추고 성공적인 입양을 돕습니다.
* **핵심 기능:**
  * 사용자 생활 환경 및 선호 조건 입력 UI (`user_input.py`)
  * 보호견 30마리 데이터셋 로드 및 무결성 검증 (`dog_data.py`)
  * 100점 만점 가중치 기반 적합도 점수 산출 및 추천 사유 생성 알고리즘 (`recommendation.py`)
  * 추천 보호견 TOP 3 카드 및 상세 정보 조회 화면 (`result_output.py`)

---

## 2. 실행 화면 (데모 예시)
> ※ 아래에 실행 화면 캡처 이미지를 첨부하세요 (GitHub 편집기에서 이미지를 드래그하면 자동 삽입됩니다).

* **메인 소개 및 조건 입력 화면**
  `![조건 입력 화면](여기에_입력화면_스크린샷_경로_삽입)`
* **맞춤형 보호견 TOP 3 추천 결과 화면**
  `![추천 결과 화면](여기에_결과화면_스크린샷_경로_삽입)`

---

## 3. 개발 환경 및 사용한 패키지 버전
* **Language:** Python 3.11 이상 (테스트 환경: Python 3.15)
* **사용 패키지 및 버전 (`requirements.txt`):**
  * `streamlit == 1.68.0` (웹 UI 구축 및 세션 상태 관리)
  * `pandas == 3.1.2` (보호견 CSV 데이터 로딩 및 유효성 검증)
  * `pytest == 9.2.0` (추천 알고리즘 단위 테스트)

---

## 4. 설치 및 실행 방법
* **필수패키지**
  * python -m pip install -r requirements.txt
* **어플리케이션 실행**
  * python -m streamlit run app.py
* **단위 테스트 실행**
  * python -m pytest
 
---

## 5. 디렉토리 및 커스텀 모듈 구조
*Pet-Match/
├── app.py                  # 메인 진입점 및 전체 페이지 흐름 제어
├── models.py               # 공통 데이터 규격 (UserProfile, Dog, RecommendationResult)
├── dog_data.py             # CSV 데이터 로더 및 결측치·중복·형식 검증 모듈
├── user_input.py           # 사용자 조건 입력 폼 및 유효성 검증 모듈
├── recommendation.py       # 가중치 기반 점수 계산 및 추천 사유 생성 엔진
├── result_output.py        # 추천 TOP 3 및 상세 프로필 출력 UI 모듈
├── data/
│   └── dogs.csv            # 보호견 데이터셋 (소형·중형·대형견 총 30마리)
├── tests/
│   └── test_recommendation.py # 추천 알고리즘 단위 테스트
└── requirements.txt        # 의존성 패키지 목록

---

## 6. 참고 자료
* **공식 문서**
  * Streamlit Documentation: https://docs.streamlit.io/
  * Pandas Documentation: https://pandas.pydata.org/docs/
  * Python dataclasses 공식 문서: https://docs.python.org/3/library/dataclasses.html
* **데이터 출처**
  *농림축산식품부 동물보호관리시스템(APMS) 보호동물 정보 항목 구조를 참고하여 프로젝트용 가상 데이터(data/dogs.csv)를 자체 구축함.

