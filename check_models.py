import google.generativeai as genai
import os

API_KEY = "AIzaSyCfK9rdtWHke02zKqXH25mgxSsEytjU4Eo"
genai.configure(api_key=API_KEY)

print("🔍 사용 가능한 모델 목록 조회 중...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
except Exception as e:
    print(f"에러 발생: {e}")
