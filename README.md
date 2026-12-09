# 🐶 PetMatch – AI 기반 맞춤형 보호견 입양 추천 서비스

## 1. 프로젝트 개요
**PetMatch**는 입양 희망자의 생활 환경과 돌봄 여건을 정량적으로 분석하여 가장 잘 맞는 보호견 **TOP 3**를 추천하는 웹 애플리케이션입니다.
* **기획 의도:** 외모 위주의 충동 입양을 줄이고, 보호자의 주거 형태·활동량·돌봄 가능 시간과 보호견의 성향을 매칭하여 파양률을 낮추고 성공적인 입양을 돕습니다.
* **주요 기능:**
  * 사용자 생활 환경 및 선호 조건 입력 UI (`user_input.py`)
  * 보호견 30마리 데이터셋 로딩 및 결측치·중복·형식 검증 (`dog_data.py`)
  * 100점 만점 가중치 기반 적합도 산출 및 맞춤형 추천 사유 생성 (`recommendation.py`)
  * 추천 보호견 TOP 3 카드 및 상세 정보 조회 화면 (`result_output.py`)

---

## 2. 실행 화면 (데모 예시)
* **메인 소개 및 조건 입력 화면**
  *매인 소개 화면 <img width="935" height="806" alt="image" src="https://github.com/user-attachments/assets/3f1bb70e-6f4e-4990-a76a-e6dbcfac0ba2" />

  *조건 입력 화면 <img width="900" height="757" alt="image" src="https://github.com/user-attachments/assets/bad59731-5be3-4c3a-ab81-88d85c154ec0" />

* **맞춤형 보호견 TOP 3 추천 결과 및 상세 화면**
  *<img width="903" height="857" alt="image" src="https://github.com/user-attachments/assets/8ba3cef7-6765-4523-90cb-3b37ff87412b" />


---

## 3. 사용한 패키지 및 버전
* **Python:** 3.11 이상 (테스트 환경: Python 3.15)
* **라이브러리 (`requirements.txt`):**
  * `streamlit == 1.68.0` : 웹 애플리케이션 UI 구현 및 페이지 흐름 관리
  * `pandas == 3.1.2` : 보호견 CSV 데이터셋 로딩 및 무결성 검증
  * `pytest == 9.2.0` : 추천 알고리즘 핵심 로직 단위 테스트

---

## 4. 설치 및 실행 방법

### 1) 저장소 복제 (Clone)
```bash
git clone https://github.com/kimbohui/Pet-Match.git
```

### 2) 필수 패키지 설치
```bash
python -m pip install -r requirements.txt
```

### 3) 웹 애플리케이션 실행
```bash
python -m streamlit run app.py
```
실행 후 브라우저가 자동으로 열리면 **[나에게 맞는 보호견 찾기 시작하기]** 버튼을 눌러 조건을 입력하고 추천 결과를 확인할 수 있습니다.

### 4) 알고리즘 단위 테스트 실행 (선택)
```bash
python -m pytest
```

---

## 5. 디렉토리 및 커스텀 모듈 구조
```text
Pet-Match/
├── app.py                     # 메인 진입점 및 전체 페이지 흐름 통합 제어
├── models.py                  # 공통 데이터 규격 (UserProfile, Dog, RecommendationResult)
├── dog_data.py                # 보호견 CSV 데이터 로더 및 유효성 검증 모듈
├── user_input.py              # 사용자 조건 입력 화면 및 입력값 검증 모듈
├── recommendation.py          # 가중치 기반 적합도 계산 및 추천 사유 생성 엔진
├── result_output.py           # 추천 TOP 3 및 상세 정보 출력 UI 모듈
├── data/
│   └── dogs.csv               # 보호견 데이터셋 (소형·중형·대형견 총 30마리)
├── tests/
│   └── test_recommendation.py # 추천 알고리즘 자동 검증 단위 테스트
├── requirements.txt           # 의존성 패키지 목록
├── LICENSE                    # 오픈소스 라이선스
└── README.md                  # 프로젝트 설명서
```

---

## 6. 참고 자료
* **공식 문서:**
  * Streamlit 공식 문서: https://docs.streamlit.io/
  * Pandas 공식 문서: https://pandas.pydata.org/docs/
  * Python `dataclasses` 공식 문서: https://docs.python.org/3/library/dataclasses.html
* **데이터 출처:**
  * 농림축산식품부 동물보호관리시스템(APMS) 보호동물 정보 항목 구조를 참고하여 프로젝트용 보호견 데이터(`data/dogs.csv`)를 자체 구축함. 
