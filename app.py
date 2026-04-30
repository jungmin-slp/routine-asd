import streamlit as st
import google.generativeai as genai

# 앱 설정
st.set_page_config(page_title="아이루틴 - 시각적 스케줄러", layout="centered")

# CSS로 카드 디자인 예쁘게 만들기
st.markdown("""
    <style>
    .routine-card {
        background-color: #f0f8ff;
        border-radius: 15px;
        padding: 20px;
        border-left: 10px solid #4b9ced;
        margin-bottom: 10px;
    }
    .step-number { font-size: 20px; font-weight: bold; color: #4b9ced; }
    .step-title { font-size: 24px; font-weight: bold; }
    </style>
    """, unsafe_allow_stdio=True)

st.title("🧩 아이루틴: 시각적 스케줄러")
st.subheader("아동의 일과를 시각적 카드로 만들어보세요.")

# 사이드바 설정
with st.sidebar:
    st.header("⚙️ 설정")
    api_key = st.text_input("Gemini API Key를 입력하세요", type="password")
    child_name = st.text_input("아이 이름", "사랑이")
    voice_tone = st.selectbox("안내 멘트 말투", ["다정한 선생님", "차분한 엄마", "재미있는 캐릭터"])

# 루틴 입력 구간
st.info("오늘의 주요 일과를 순서대로 적어주세요 (쉼표로 구분)")
raw_routines = st.text_input("예: 등교하기, 간식 먹기, 언어치료 센터 가기, 양치하고 자기", "학교 가기, 점심 먹기, 놀이터 가기")

if st.button("시각적 스케줄 생성하기 ✨"):
    if not api_key:
        st.error("API Key가 필요합니다!")
    else:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        
        routine_list = [r.strip() for r in raw_routines.split(",")]
        
        st.write(f"### 📅 {child_name}의 오늘의 약속")
        
        for i, item in enumerate(routine_list):
            # AI에게 각 단계별 부드러운 안내 멘트 요청
            prompt = f"자폐 아동 {child_name}에게 '{item}' 일과를 안내하려고 해. {voice_tone} 말투로, 아동이 불안해하지 않게 아주 짧고 명확하게 한 문장으로 말해줘."
            
            try:
                response = model.generate_content(prompt)
                ai_comment = response.text
            except:
                ai_comment = f"이제 {item} 할 시간이야!"

            # 시각적 카드 출력
            st.markdown(f"""
                <div class="routine-card">
                    <span class="step-number">Step {i+1}</span><br>
                    <span class="step-title">{item}</span><br>
                    <p style="color: #555; margin-top:10px;">💬 {ai_comment}</p>
                </div>
                """, unsafe_allow_html=True)
            
        st.success("오늘 하루도 차근차근 잘 해낼 수 있어요!")