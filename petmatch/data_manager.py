import pandas as pd
from pathlib import Path

# CSV 파일 불러오기
def load_dogs():
    path = Path(__file__).resolve().parent.parent / "data" / "dogs.csv"
    dogs = pd.read_csv(path, encoding="utf-8")
    return dogs


# 데이터 오류 및 누락 확인
def check_data(dogs):
    print("전체 강아지 수:", len(dogs))
    print("누락된 데이터 수:", dogs.isnull().sum().sum())
    print("중복된 ID 수:", dogs["id"].duplicated().sum())

    print("\n크기별 강아지 수")
    print(dogs["size"].value_counts())

    print("\n잘못된 활동량 데이터 수:",
          (~dogs["activity"].isin(["낮음", "보통", "높음"])).sum())


# 실행 테스트
if __name__ == "__main__":
    dogs = load_dogs()
    check_data(dogs)

    print("\n데이터 불러오기 결과")
    print(dogs.head())