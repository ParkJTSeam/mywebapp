import streamlit as st

# 페이지 기본 설정 (Wide 모드)
st.set_page_config(
    page_title="🧸 MBTI 직업 탐색 다이어리",
    page_icon="🐾",
    layout="wide"
)

# ----------------------------------------------------
# 0. 커스텀 CSS (브라운 톤 + 레트로 디지털 / 학생 친화적 디자인)
# ----------------------------------------------------
st.markdown("""
<style>
    /* Google Fonts import (귀여운 레트로/디지털 느낌의 폰트) */
    @import url('https://fonts.googleapis.com/css2?family=DungGeunMo&family=Gaegu:wght@400;700&display=swap');

    /* 전체 배경 및 기본 폰트 설정 */
    .stApp {
        background-color: #FDFBF7;
        font-family: 'Gaegu', 'DungGeunMo', sans-serif;
        color: #4A3525;
    }

    /* 제목 스타일링 (레트로 브라운 디지털 헤더) */
    h1 {
        font-family: 'DungGeunMo', monospace !important;
        color: #5C3D2E !important;
        text-align: center;
        padding: 15px;
        background-color: #EFE3D3;
        border: 3px dashed #B85C38;
        border-radius: 20px;
        box-shadow: 4px 4px 0px #8C4A32;
        margin-bottom: 25px !important;
    }

    h2, h3 {
        font-family: 'DungGeunMo', monospace !important;
        color: #5C3D2E !important;
    }

    /* Selectbox (드롭다운) 귀엽게 스타일링 */
    div[data-baseweb="select"] > div {
        background-color: #FFFDF9 !important;
        border: 2px solid #8C4A32 !important;
        border-radius: 12px !important;
        color: #4A3525 !important;
        font-weight: bold;
        box-shadow: 2px 2px 0px #8C4A32;
    }

    /* 카드 컨테이너 (st.container border=True) 커스텀 */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFF9F2 !important;
        border: 2px solid #A8763E !important;
        border-radius: 20px !important;
        box-shadow: 4px 4px 0px #8C4A32 !important;
        padding: 15px !important;
    }

    /* 구분선 스타일 */
    hr {
        border-top: 2px dashed #C8A27C !important;
        margin: 25px 0 !important;
    }

    /* 프로그레스 바 (직업 분포) 브라운 테마 커스텀 */
    div[data-testid="stProgressBar"] > div {
        background-color: #E8D3C3 !important;
        border-radius: 10px;
        height: 14px !important;
        border: 1px solid #8C4A32;
    }
    div[data-testid="stProgressBar"] > div > div {
        background-color: #B85C38 !important; /* 브라운 톤 게이지 */
        border-radius: 10px;
    }

    /* 이미지 테두리 스타일링 */
    div[data-testid="stImage"] img {
        border: 3px solid #8C4A32 !important;
        border-radius: 18px !important;
        box-shadow: 3px 3px 0px #A8763E;
    }

    /* 텍스트 캡션 스타일 */
    .stCaption {
        color: #7A5C43 !important;
        font-size: 0.95rem !important;
    }
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------
# 1. MBTI 데이터 정의
# ----------------------------------------------------
mbti_data = {
    "INTJ": {
        "title": "👾 용감한 전략가 (INTJ)",
        "image_url": "https://via.placeholder.com/600x400/E8D3C3/5C3D2E?text=INTJ+Digital+Character",
        "description": """
        **INTJ**는 상상력이 풍부하면서도 결단력이 있으며, 나만의 완벽한 시스템을 만들어 나가는 조용한 전략가 학생이에요! 🧠
        
        * **✨ 대표 성향:** 독창적, 논리적, 전략적 사고, 만렙 분석력
        * **🎮 추천 학습 환경:** 혼자 집중할 수 있는 나만의 아지트, 원리를 파헤치는 과목
        """,
        "distribution": [
            {"job": "소프트웨어 아키텍트", "ratio": 35},
            {"job": "전략 기획자", "ratio": 25},
            {"job": "데이터 과학자", "ratio": 20},
            {"job": "연구원 및 교수", "ratio": 15},
            {"job": "기타 분야", "ratio": 5}
        ],
        "recommended_jobs": [
            {"job": "💻 소프트웨어 엔지니어 / 아키텍트", "desc": "멋진 프로그램의 뼈대와 규칙을 설계해!"},
            {"job": "📊 경영 전략 컨설턴트", "desc": "기업의 문제를 정밀하게 진단하고 해결책 제공!"},
            {"job": "🔬 데이터 과학자", "desc": "수많은 정보 속에서 보물 같은 인사이트 찾기!"},
            {"job": "📈 금융 / 투자 분석가", "desc": "시장 흐름을 예측하고 스마트한 투자 전략 수립!"},
            {"job": "🎓 연구원 및 교수", "desc": "궁금한 분야를 깊게 파고들어 학문을 탐구!"}
        ]
    },
    "ENFP": {
        "title": "🎨 열정 가득 활동가 (ENFP)",
        "image_url": "https://via.placeholder.com/600x400/E8D3C3/5C3D2E?text=ENFP+Digital+Character",
        "description": """
        **ENFP**는 아이디어가 통통 튀고 열정이 넘치며, 친구들과 함께 새로운 도전을 즐기는 아이디어 왕이에요! 🎈
        
        * **✨ 대표 성향:** 뿜어져 나오는 창의력, 풍부한 공감 능력, 에너자이저
        * **🎮 추천 학습 환경:** 자유롭게 의견을 나누는 모둠 활동, 창의적인 과제 수행
        """,
        "distribution": [
            {"job": "마케팅 크리에이터", "ratio": 30},
            {"job": "콘텐츠 기획자", "ratio": 25},
            {"job": "심리 상담사", "ratio": 20},
            {"job": "이벤트 기획자", "ratio": 15},
            {"job": "기타 분야", "ratio": 10}
        ],
        "recommended_jobs": [
            {"job": "📢 마케터 / 브랜드 기획자", "desc": "통통 튀는 아이디어로 매력적인 브랜딩 기획!"},
            {"job": "🎬 콘텐츠 크리에이터", "desc": "영상, 글 등 재미있고 다채로운 콘텐츠 제작!"},
            {"job": "🧸 심리 상담사 / 코치", "desc": "친구들의 고민을 따뜻하게 들어주고 성장을 도와줘!"},
            {"job": "🎉 이벤트 / 행사 디렉터", "desc": "모두가 즐거워하는 특별한 축제를 디자인!"},
            {"job": "🤝 HR / 조직문화 담당자", "desc": "팀 분위기를 밝게 만들고 소통을 책임져!"}
        ]
    }
}

mbti_list = [
    "ISTJ", "ISFJ", "INFJ", "INTJ",
    "ISTP", "ISFP", "INFP", "INTP",
    "ESTP", "ESFP", "ENFP", "ENTP",
    "ESTJ", "ESFJ", "ENFJ", "ENTJ"
]

# ----------------------------------------------------
# 2. 메인 Header & MBTI 선택
# ----------------------------------------------------
st.title("🐾 MBTI 직업 탐색 픽셀 다이어리 🎮")
selected_mbti = st.selectbox("👉 당신의 MBTI를 선택해 주세요!", mbti_list, index=3)

st.markdown("---")

# 기본 선택 데이터 로드
data = mbti_data.get(
    selected_mbti, 
    {
        "title": f"✨ {selected_mbti} 유형",
        "image_url": "https://via.placeholder.com/600x400/E8D3C3/5C3D2E?text=MBTI+Character",
        "description": f"현재 {selected_mbti} 유형의 귀여운 상세 정보 카드를 준비 중이에요! 🛠️",
        "distribution": [
            {"job": "탐색 중 분야 A", "ratio": 40},
            {"job": "탐색 중 분야 B", "ratio": 30},
            {"job": "탐색 중 분야 C", "ratio": 30}
        ],
        "recommended_jobs": [
            {"job": "🧩 추천 직업 A", "desc": "해당 직업에 대한 상세 설명이 표시돼요."},
            {"job": "🧩 추천 직업 B", "desc": "해당 직업에 대한 상세 설명이 표시돼요."},
            {"job": "🧩 추천 직업 C", "desc": "해당 직업에 대한 상세 설명이 표시돼요."}
        ]
    }
)

# ----------------------------------------------------
# 3. 상단 영역 (Wide 50% / 50%)
# ----------------------------------------------------
col_top_left, col_top_right = st.columns([1, 1])

with col_top_left:
    st.subheader("🖼️ 캐릭터 카드")
    st.image(data["image_url"], caption=f"{data['title']} 캐릭터 스냅샷", use_container_width=True)

with col_top_right:
    st.subheader("📜 성격 스탯 및 특징")
    st.markdown(data["description"])

st.markdown("---")

# ----------------------------------------------------
# 4. 하단 영역 (Wide 100% 통일된 카드 레이아웃)
# ----------------------------------------------------
st.subheader("👾 직업 분석 및 추천 데이터")

col_bot_left, col_bot_right = st.columns([1, 1])

# [하단 좌측] 직업 분포 (프로그레스 바 형태)
with col_bot_left:
    with st.container(border=True):
        st.markdown("### 📊 선호 직업군 분포 (%)")
        st.write("")
        for item in data["distribution"]:
            st.write(f"**{item['job']}** (`{item['ratio']}%`)")
            st.progress(item['ratio'] / 100)

# [하단 우측] 직업 목록 (동일한 테두리 및 카드 스타일)
with col_bot_right:
    with st.container(border=True):
        st.markdown("### 💼 찰떡궁합 추천 직업")
        st.write("")
        for item in data["recommended_jobs"]:
            st.markdown(f"**{item['job']}**")
            st.caption(f"&nbsp;&nbsp;└ {item['desc']}")
            st.write("")
