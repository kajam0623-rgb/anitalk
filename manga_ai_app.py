import streamlit as st
import google.generativeai as genai
import gems_config as gems
import os
from dotenv import load_dotenv

# ==========================================
# 1. 설정
# ==========================================
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=API_KEY)

# ==========================================
# 2. 화면 구성 (스타일링)
# ==========================================
st.set_page_config(page_title="코다리 만화 입시 연구소", page_icon="🎓", layout="wide")

# 왼쪽 사이드바: 5명의 교수진 선택
with st.sidebar:
    st.title("애니톡 만화학원")
    st.caption("by 애니톡 기획실")
    st.markdown("---")
    st.subheader("실기주제 생성기")
    
    selected_gem_key = st.radio(
        "출제 학교를 선택하세요:",
        ["GEM_1", "GEM_2", "GEM_3", "GEM_4", "GEM_5"],
        format_func=lambda x: getattr(gems, f"{x}_NAME")
    )
    
    st.markdown("---")
    
    # 난이도 선택 버튼 (입력 편의성)
    st.subheader("⚙️ 난이도 설정")
    difficulty = st.select_slider(
        "실기 난이도를 선택하세요:",
        options=["하 (기초반용)", "중 (연습용)", "최상 (실전 입시용)"],
        value="최상 (실전 입시용)"
    )
    
    if st.button("새로운 주제 생성하기 🎲", type="primary", use_container_width=True):
        # 버튼 누르면 바로 채팅창에 "난이도: [선택값]으로 주제 내줘" 입력효과
        st.session_state.trigger_prompt = f"난이도: {difficulty}으로 주제 출제해줘."

    st.markdown("---")
    if st.button("대화 기록 지우기 🗑️"):
        st.session_state.messages = []
        st.session_state.chat_session = None
        st.rerun()

# 메인 타이틀
st.title(f"📄 {getattr(gems, f'{selected_gem_key}_NAME')}")

# ==========================================
# 3. 모델 로드 & 세션 관리
# ==========================================
system_instruction = getattr(gems, f"{selected_gem_key}_INSTRUCTION")

# 멘토(Gem)가 바뀌면 채팅 초기화
if "current_gem" not in st.session_state:
    st.session_state.current_gem = selected_gem_key

if st.session_state.current_gem != selected_gem_key:
    st.session_state.messages = []
    st.session_state.chat_session = None
    st.session_state.current_gem = selected_gem_key
    # 멘토 바뀔 때 안내 메시지 하나 넣어주면 좋음
    st.toast(f"'{getattr(gems, f'{selected_gem_key}_NAME')}' 님을 모셔왔습니다.", icon="🎓")

# 모델 초기화
if "chat_session" not in st.session_state or st.session_state.chat_session is None:
    model = genai.GenerativeModel(
        model_name="gemini-flash-latest",
        system_instruction=system_instruction
    )
    st.session_state.chat_session = model.start_chat(history=[])

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================
# 4. 대화 처리 로직
# ==========================================

# 1) 트리거 프롬프트 처리 (사이드바 버튼 눌렀을 때)
if "trigger_prompt" in st.session_state:
    prompt = st.session_state.trigger_prompt
    del st.session_state.trigger_prompt # 한 번 쓰고 삭제
else:
    # 채팅 입력창 제거 (버튼으로만 동작)
    prompt = None

# 대화 내용 표시
for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    # avatar 제거
    with st.chat_message(role):
        st.markdown(content)

# 실제 동작
if prompt:
    # 사용자 메시지 추가
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI 응답
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("✍️ *출제 위원님이 문제를 작성 중입니다...*")
        
        try:
            response = st.session_state.chat_session.send_message(prompt)
            full_response = response.text
            
            message_placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            message_placeholder.error(f"⚠️ 에러 발생: {e}")
