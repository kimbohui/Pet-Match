# 기본 틀
import streamlit as st
from dog_data import load_dogs
from user_input import get_user_preferences
from recommendation import recommend_dogs
from result_output import show_results

def main():
    st.set_page_config(page_title="PetMatch - 맞춤형 보호견 추천", page_icon="🐶")
    st.title("🐶 PetMatch – 나에게 맞는 보호견 찾기")

    user = get_user_preferences()
    if user:
        dogs = load_dogs()
        results = recommend_dogs(user, dogs)
        show_results(results)

if __name__ == "__main__":
    main()