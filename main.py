import streamlit as st

# 페이지 기본 설정 (Wide 모드)
st.set_page_config(
    page_title="MBTI별 직업 분포 및 탐색",
    page_icon="🧩",
    layout="wide"
)

# ----------------------------------------------------
# 1. MBTI 데이터 정의
# ----------------------------------------------------
mbti_data = {
    "INTJ": {
        "title": "전략가 (INTJ)",
        "image_url": "https://via.placeholder.com/600x400.png?text=INTJ+Image",
        "description": """
        **INTJ**는 상상력이 풍부하면서도 결단력이 있으며, 완벽을 추구하는 전략가형입니다.
        
        * **주요 특징:** 독창적, 논리적, 전략적 사고, 높은 기준
        * **선호 환경:** 독립적인 작업 환경, 시스템 및 프로세스 개선 직무
        """,
        "distribution": [
            {"job": "소프트웨어 아키텍트", "ratio": 35},
            {"job": "전략 기획자", "ratio": 25},
            {"job": "데이터 과학자", "ratio": 20},
            {"job": "연구원 및 교수", "ratio": 15},
            {"job": "기타 분야", "ratio": 5}
        ],
        "recommended_jobs": [
            {"job": "소프트웨어 엔지니어 / 아키텍트", "desc": "시스템 구조 설계 및 개발"},
            {"job": "경영 전략 컨설턴트", "desc": "기업 문제 해결 및 비전 제안"},
            {"job": "데이터 분석가 및 과학자", "desc": "복잡한 데이터 분석 및 인사이트 도출"},
            {"job": "금융/투자 분석가", "desc": "시장 동향 예측 및 투자 전략 수립"},
            {"job": "연구원 및 교수", "desc": "전문 분야 지식 탐구 및 이론 구축"}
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
        "distribution": [
            {"job": "마케팅 크리에이터", "ratio": 30},
            {"job": "콘텐츠 기획자", "ratio": 25},
            {"job": "심리 상담사", "ratio": 20},
            {"job": "이벤트 기획자", "ratio": 15},
            {"job": "기타 분야", "ratio": 10}
        ],
        "recommended_jobs": [
            {"job": "마케터 / 브랜드 기획자", "desc": "창의적인 캠페인 및 브랜딩 기획"},
            {"job": "콘텐츠 크리에이터", "desc": "영상, 글 등 매력적인 콘텐츠 제작"},
            {"job": "심리 상담사 / 코치", "desc": "타인의 성장을 돕고 상담 제공"},
            {"job": "이벤트 / 행사 디렉터", "desc": "독창적인 이벤트 기획 및 운영"},
            {"job": "HR 조직문화 담당자", "desc": "사내 문화 개선 및 직원 소통 관리"}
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
st.title("🧩 MBTI별 직업 분포 및 특성 탐색")
selected_mbti = st.selectbox("MBTI 유형을 선택하세요:", mbti_list, index=3)

st.markdown("---")

# 기본 선택 데이터 로드
data = mbti_data.get(
    selected_mbti, 
    {
        "title": f"{selected_mbti} 유형",
        "image_url": "https://via.placeholder.com/600x400.png?text=MBTI+Image",
        "description": f"현재 {selected_mbti} 유형의 상세 설명 데이터 준비 중입니다.",
        "distribution": [
            {"job": "분야 A", "ratio": 40},
            {"job": "분야 B", "ratio": 30},
            {"job": "분야 C", "ratio": 30}
        ],
        "recommended_jobs": [
            {"job": "직업 A", "desc": "직업 A 상세 설명"},
            {"job": "직업 B", "desc": "직업 B 상세 설명"},
            {"job": "직업 C", "desc": "직업 C 상세 설명"}
        ]
    }
)

# ----------------------------------------------------
# 3. 상단 영역 (Wide 50% / 50%)
# ----------------------------------------------------
col_top_left, col_top_right = st.columns([1, 1])

with col_top_left:
    st.subheader("📷 MBTI 대표 이미지")
    st.image(data["image_url"], caption=f"{data['title']} 대표 이미지", use_container_width=True)

with col_top_right:
    st.subheader(f"💡 {data['title']} 특성")
    st.markdown(data["description"])

st.markdown("---")

# ----------------------------------------------------
# 4. 하단 영역 (Wide 100% 통일된 카드 레이아웃)
# ----------------------------------------------------
st.subheader("📊 직업 분포 및 💼 추천 직업 정보")

col_bot_left, col_bot_right = st.columns([1, 1])

# [하단 좌측] 직업 분포 (프로그레스 바 형태)
with col_bot_left:
    with st.container(border=True):
        st.markdown("### 📊 직업 분포 비율")
        st.write("")
        for item in data["distribution"]:
            st.write(f"**{item['job']}** ({item['ratio']}%)")
            st.progress(item['ratio'] / 100)

# [하단 우측] 직업 목록 (동일한 테두리 및 카드 스타일)
with col_bot_right:
    with st.container(border=True):
        st.markdown("### 💼 특성 연관 직업 목록")
        st.write("")
        for item in data["recommended_jobs"]:
            st.markdown(f"**• {item['job']}**")
            st.caption(f"&nbsp;&nbsp;&nbsp;&nbsp;{item['desc']}")
            st.write("")
```eof

### 주요 변경 사항
* **하단 레이아웃 통일**: `st.container(border=True)`를 사용하여 '직업 분포'와 '직업 목록' 섹션을 좌우 50%씩 동일한 박스 형태의 테두리로 구성했습니다.
* **직업 분포**: 직관적으로 비율을 파악할 수 있도록 Streamlit의 `st.progress` 바 형태로 바꿨습니다.
* **직업 목록**: 동일하게 깔끔한 리스트 형태와 부연 설명(`st.caption`)으로 가독성을 맞췄습니다.
