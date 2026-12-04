import pandas as pd
from typing import List
from models import Dog


# CSV 파일 불러오기
def load_dogs(csv_path: str = "data/dogs.csv") -> List[Dog]:
    df = pd.read_csv(csv_path, encoding="utf-8",
                     dtype={"available": str}, comment="#")

    # 누락 및 중복 데이터 확인
    if df.isnull().sum().sum() > 0:
        raise ValueError("누락된 데이터가 있습니다.")

    if df["dog_id"].duplicated().sum() > 0:
        raise ValueError("중복된 ID가 있습니다.")

    # 데이터 형식 확인
    valid_values = {
        "size": ["소형", "중형", "대형"],
        "activity": ["낮음", "보통", "높음"],
        "difficulty": ["낮음", "보통", "높음"],
        "housing": ["아파트", "주택", "무관"],
        "available": ["True", "False"]
    }

    for column, values in valid_values.items():
        if not df[column].isin(values).all():
            raise ValueError(column + " 데이터 오류")

    for column in ["age", "required_time"]:
        numbers = pd.to_numeric(df[column])
        if not (numbers % 1 == 0).all():
            raise ValueError(column + " 정수 입력 오류")

    if (df["age"] < 0).any():
        raise ValueError("나이 데이터 오류")

    if not df["required_time"].between(1, 5).all():
        raise ValueError("돌봄 시간 데이터 오류")

    # Dog 객체 리스트 생성
    dogs = []

    for _, row in df.iterrows():
        dog = Dog(
            dog_id=row["dog_id"],
            name=row["name"],
            age=int(row["age"]),
            size=row["size"],
            activity=row["activity"],
            personality=row["personality"],
            difficulty=row["difficulty"],
            housing=row["housing"],
            required_time=int(row["required_time"]),
            image=row["image"],
            available=row["available"] == "True"
        )
        dogs.append(dog)

    return dogs


# 실행 테스트
if __name__ == "__main__":
    dogs = load_dogs()

    print("전체 강아지 수:", len(dogs))
    print("데이터 오류 및 누락 검사 완료")

    for size in ["소형", "중형", "대형"]:
        count = 0
        for dog in dogs:
            if dog.size == size:
                count += 1
        print(size, ":", count)

    print("첫 번째 강아지 정보:", dogs[0])