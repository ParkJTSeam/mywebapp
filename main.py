import streamlit as st

# 페이지 기본 설정 (Wide 모드 사용)
st.set_page_config(
    page_title="MBTI 직업 탐색 서비스",
    page_icon="🧩",
    layout="wide"
)

# ----------------------------------------------------
# 1. 샘플 데이터 정의 (필요에 따라 데이터 추가 가능)
# ----------------------------------------------------
mbti_data = {
    "INTJ": {
        "title": "전략가 (INTJ)",
        "image_url": "https://via.placeholder.com/600x400.png?text=INTJ+Image",
        "description": """
        **INTJ**는 상상력이 풍부하면서도 결단력이 있으며, 야망이 있지만 외부로 잘 드러내지 않는 완벽주의자형입니다.
        
        * **주요 특징:** 독창적, 논리적, 전략적 사고, 높은 기준
        * **선호 환경:** 독립적으로 작업할 수 있는 환경, 시스템이나 프로세스를 개선할 수 있는 구조
        """,
        "distribution": {"소프트웨어 아키텍트": "35%", "전략 기획자": "25%", "데이터 과학자": "20%", "연구원": "15%", "기타": "5%"},
        "recommended_jobs": [
            "소프트웨어 엔지니어 / 아키텍트",
            "경영 전략 컨설턴트",
            "데이터 분석가 및 과학자",
            "금융 분석가",
            "연구원 및 교수"
        ]
    },
    "ENFP": {
        "title": "활동가 (ENFP)",
        "image_url": "https://via.placeholder.com/600x400.png?text=ENFP+Image",
        "description": """
        **ENFP**는 창의적이고 열정적이며, 사람들과 어울리기를 좋아하는 자유로운 영혼의 소유자입니다.
        
        * **주요 특징:** 창의성, 공감 능력, 열정적, 뛰어난 직관력
        * **선호 환경:** 유연하고 변화무쌍한 환경, 사람들과 깊게 소통할 수 있는 직무
        """,
        "distribution": {"마케팅 크리에이터": "30%", "콘텐츠 기획자": "25%", "심리 상담사": "20%", "이벤트 기획자": "15%", "기타": "10%"},
        "recommended_jobs": [
            "마케팅 / 브랜드 기획자",
            "콘텐츠 크리에이터 및 에디터",
            "심리 상담사 및 코치",
            "이벤트 및 행사 기획자",
            "HR / 조직문화 담당자"
        ]
    }
    # 필요에 따라 다른 MBTI 유형 데이터를 동일한 구조로 추가할 수 있습니다.
}

mbti_list = [
    "ISTJ", "ISFJ", "INFJ", "INTJ",
    "ISTP", "ISFP", "INFP", "INTP",
    "ESTP", "ESFP", "ENFP", "ENTP",
    "ESTJ", "ESFJ", "ENFJ", "ENTJ"
]

# ----------------------------------------------------
# 2. 메인 화면 UI 구성
# ----------------------------------------------------
st.title("🧩 MBTI별 직업 분포 및 특성 탐색")
st.write("본인의 MBTI를 선택하여 어울리는 직업과 상세 분포를 확인해 보세요.")

# MBTI 선택 드롭다운 (기본 선택)
selected_mbti = st.selectbox("MBTI 유형을 선택하세요:", mbti_list, index=3) # 기본값 INTJ

st.markdown("---")

# 선택한 MBTI 데이터 가져오기 (데이터가 없는 유형일 경우 예외 처리)
data = mbti_data.get(
    selected_mbti, 
    {
        "title": f"{selected_mbti} 유형",
        "image_url": "https://via.placeholder.com/600x400.png?text=MBTI+Image",
        "description": f"현재 {selected_mbti} 유형의 상세 설명 데이터 준비 중입니다.",
        "distribution": {"분야 A": "40%", "분야 B": "30%", "분야 C": "30%"},
        "recommended_jobs": ["직업 A", "직업 B", "직업 C"]
    }
)

# ----------------------------------------------------
# 3. 레이아웃 배치 (요청사항 반영)
# ----------------------------------------------------

# [상단 50% 영역] 왼쪽: 이미지 (Wide 50%), 오른쪽: 설명 (Wide 50%)
col_left, col_right = st.columns([1, 1])

with col_left:
    st.subheader("📷 유형 시각 자료")
    # use_container_width를 사용해 칼럼 너비(50%)에 맞게 채움
    st.image(data["image_url"], caption=f"{data['title']} 대표 이미지", use_container_width=True)

with col_right:
    st.subheader(f"💡 {data['title']} 특성")
    st.markdown(data["description"])
    
    st.write("---")
    st.markdown("**📊 직업군 분포 비율**")
    for job, ratio in data["distribution"].items():
        st.write(f"- **{job}**: {ratio}")

st.markdown("---")

# [하단 영역] MBTI 특성과 연관된 직업 표시 (Wide 100%)
st.subheader(f"💼 {selected_mbti} 추천 및 연관 직업 목록")

# 직업 카드 형태로 100% 폭 활용
job_cols = st.columns(len(data["recommended_jobs"]))
for idx, job_name in enumerate(data["recommended_jobs"]):
    with job_cols[idx % len(job_cols)]:
        st.info(f"**{job_name}**")

# 상세 리스트 설명 추가
st.write("")
st.markdown("> **참고:** 위 직업군은 해당 MBTI 유형의 주요 성향(선호 환경, 사고 방식 등)과 높은 적합성을 보이는 대표적인 직무들입니다.")
