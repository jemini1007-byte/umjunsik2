import streamlit as st
import random 
import datetime # 시간 기록을 위해 datetime 모듈 추가

# 계절별 옷차림 옵션 정의 (랜덤 조합을 위해)
clothing_options = {
    "봄/가을": {
        "상의": ["후드티", "맨투맨", "긴팔 티셔츠", "셔츠"],
        "하의": ["청바지", "면바지", "레깅스", "트레이닝 바지"],
        "외투": ["가디건", "얇은 점퍼", "후드 집업", "청재킷"]
    },
    "여름": {
        "상의": ["시원한 반팔 티셔츠", "민소매 상의", "통풍 잘되는 린넨 셔츠", "반팔 블라우스"],
        "하의": ["시원한 반바지", "통 넓은 바지", "치마 레깅스", "스커트"],
        "외투": ["얇은 가디건 (자외선 차단용)", "없음 (실내 에어컨 대비용 바람막이)"]
    },
    "겨울": {
        "상의": ["두꺼운 맨투맨", "기모 티셔츠", "따뜻한 니트 스웨터"],
        "하의": ["기모 청바지/면바지", "두꺼운 레깅스", "히트텍 내의"],
        "외투": ["패딩 점퍼", "두꺼운 코트", "롱패딩", "무스탕/플리스 자켓"]
    }
}

# Streamlit 애플리케이션의 설정과 제목을 설정합니다.
st.set_page_config(layout="wide", page_title="엄준식 (엄빠가 준비한 상식) - 생활 능력 도우미")

# --- 내비게이션 상태 및 로그 초기화 ---

# Session State를 사용하여 현재 페이지 상태 및 로그를 추적합니다.
if 'current_function' not in st.session_state:
    st.session_state['current_function'] = "Home"
if 'child_profile' not in st.session_state:
    # 5세 기준 기본값 설정
    st.session_state['child_profile'] = {'age': 6, 'gender': '선택 안함'} 
if 'safety_log' not in st.session_state:
    st.session_state['safety_log'] = [] # 안전 대처 알림 로그
if 'counseling_log' not in st.session_state:
    st.session_state['counseling_log'] = [] # 상담 내용 로그

# 버튼 클릭 시 페이지를 변경하는 함수
def set_function(function_name):
    st.session_state['current_function'] = function_name

# 각 기능 페이지에 홈 버튼을 표시하는 함수
def display_home_button():
    st.sidebar.button("🏠 홈으로 돌아가기", on_click=set_function, args=("Home",))
    st.markdown("---") # 구분선

# 안전 대처 이벤트 로그 함수
def log_safety_event(scenario):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"{scenario}: 문 열지 않고 안전하게 대처 완료 및 부모님 알림"
    st.session_state['safety_log'].append({'time': now, 'message': message})
    st.toast(f"✅ 부모님께 알림 전송 완료: {scenario}")

# 앱 내부의 메인 제목을 '엄준식'으로 변경합니다.
st.title("📚 엄준식 (엄빠가 준비한 상식)")
st.markdown("아이들의 성장과 일상생활에 필요한 **의(衣), 식(食), 주(住), 학업, 인간관계** 다섯 가지 핵심 정보를 제공하는 통합 앱입니다. (제공: 보스베이비 주식회사)")

# ------------------------------------------------
# 앱 콘텐츠 표시 (Session State 기반)
# ------------------------------------------------

current_page = st.session_state['current_function']

if current_page == "Home":
    # --- 홈 화면: 버튼 표시 ---
    st.header("무엇을 도와드릴까요? (5가지 핵심 상식)")
    st.markdown("아이콘을 클릭하여 필요한 기능으로 바로 이동해 보세요.")
    
    # 컬럼을 사용하여 버튼을 5개 나란히 표시합니다. (UX 개선: use_container_width 적용)
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.button("👕 의: 옷 코디", help="성장 체형에 맞는 옷 코디 추천", on_click=set_function, args=("의: 옷 코디",), use_container_width=True)
        
    with col2:
        st.button("🍳 식: 간단 요리", help="혼자서도 안전하게 만드는 요리법", on_click=set_function, args=("식: 간단 요리",), use_container_width=True)
        
    with col3:
        st.button("🏠 주: 안전 대처", help="낯선 사람 방문 시 대처법", on_click=set_function, args=("주: 안전 대처",), use_container_width=True)

    with col4:
        st.button("📝 학업: 기초 학습", help="한글, 숫자 등 기초 상식 학습", on_click=set_function, args=("학업: 기초 학습",), use_container_width=True)

    with col5:
        st.button("💖 인간관계: 마음 상담", help="인간관계 고민 상담 및 조언", on_click=set_function, args=("인간관계: 마음 상담",), use_container_width=True)
        
    st.markdown("---")
    st.subheader("앱 소개")
    st.markdown("""
    이 앱은 어린이와 청소년의 건강하고 행복한 일상생활을 돕기 위해 설계되었습니다.
    버튼을 클릭하여 원하는 생활 분야의 상식을 얻어보세요.
    """)

elif current_page == "의: 옷 코디":
    display_home_button()
    
    st.header("👕 의: 성장 맞춤 코디네이션")
    st.markdown("아이의 성장 단계, 예산, 그리고 계절에 맞는 적절한 옷 코디를 **랜덤으로 조합**하여 추천해 드립니다.")
    
    # 사용자 입력: 사이드바 프로필 사용
    child_age = st.session_state['child_profile']['age']
    child_gender = st.session_state['child_profile']['gender']
    
    st.info(f"💡 설정된 프로필: **나이 {child_age}세** ({child_gender})")
    
    season = st.selectbox("현재 계절을 선택하세요:", list(clothing_options.keys()))
    height = st.number_input("아이의 키 (cm):", 80, 200, 140)
    budget = st.selectbox("선호하는 가격대:", ["저가 (1만~3만 원대)", "중가 (3만~7만 원대)", "고가 (7만 원 이상)"])
    
    if st.button("추천 코디 랜덤 생성"):
        
        # 1. 계절별 랜덤 조합 생성
        selected_season_options = clothing_options[season]
        
        # 각 항목에서 하나씩 무작위로 선택
        random_top = random.choice(selected_season_options["상의"])
        random_bottom = random.choice(selected_season_options["하의"])
        random_outer = random.choice(selected_season_options["외투"])
        
        st.subheader(f"✨ {season}에 어울리는 엄준식 추천 코디")
        
        # 2. 가격대별 추가 조언
        budget_advice = {
            "저가 (1만~3만 원대)": "가성비 좋은 스파 브랜드나 온라인 쇼핑몰의 세일 상품을 활용하여 자주 세탁할 수 있는 기본템 위주로 구매하세요. 튼튼한 소재인지 꼭 확인! 👍",
            "중가 (3만~7만 원대)": "디자인과 품질을 모두 잡을 수 있는 가격대입니다. 유행을 타지 않고 다음 해에도 입을 수 있는 베이직 아이템에 투자하세요.",
            "고가 (7만 원 이상)": "브랜드의 기능성 의류나 특별한 디자인의 제품을 선택하여 아이의 개성을 살려보세요. 피부에 닿는 소재의 질이 특히 중요합니다."
        }
        
        # 3. 체형/성장 단계별 조언 (사이드바 나이 사용)
        if height > 160 and child_age > 12:
            st.info("현재 성장 속도가 빠르네요! 너무 딱 맞는 핏보다는 약간 여유 있는 핏을 선택해야 더 오래 입을 수 있습니다. 디자인은 아이의 취향을 존중하는 세련된 스타일을 추천합니다.")
        elif height < 120 and child_age < 8:
            st.info("활동성이 중요합니다. 넘어지거나 뛰어놀 때 불편하지 않은, 신축성이 좋은 소재를 선택하세요. 밝고 눈에 띄는 색상으로 안전을 확보하는 것도 좋습니다.")
        
        # 4. 최종 추천 결과 출력
        st.success(f"""
        **오늘의 랜덤 조합 코디 (가격대: {budget})**
        
        * **[상의]**: **{random_top}** (활동하기 편한 핏으로 선택)
        * **[하의]**: **{random_bottom}** (색상은 상의와 조화되게 선택)
        * **[외투]**: **{random_outer}** ({season} 날씨에 따라 필요하면 걸치세요)
        
        **💸 가격대별 코디 Tip:** {budget_advice[budget]}
        """)

elif current_page == "식: 간단 요리":
    display_home_button()
    
    st.header("🍳 식: 혼자서도 척척! 간단 요리법")
    st.markdown("스스로 식사를 해결하지 못하는 아이들을 위해 불을 사용하지 않거나 최소한의 도구만 사용하는 안전한 레시피를 알려줍니다.")
    
    recipe_options = ["토스트와 계란 스크램블 (전자레인지)", "간단 샌드위치", "참치 마요네즈 크래커 (노-쿡)", "시리얼과 우유 (간단 식사)", "과일 꼬치 (영양 간식)"]
    selected_recipe = st.radio("배우고 싶은 요리:", recipe_options)
    
    if selected_recipe == "토스트와 계란 스크램블 (전자레인지)":
        st.subheader("토스트와 계란 스크램블 레시피 (전자레인지 활용)")
        st.markdown("""
        **재료:** 식빵 2장, 계란 1개, 소금 조금, 버터/잼 (선택)
        
        **순서:**
        1.  **계란 준비:** 그릇에 계란을 풀고 소금을 넣은 후 잘 섞습니다.
        2.  **스크램블:** 전자레인지에 넣고 30초 돌립니다. 꺼내서 포크로 살짝 섞어주고, 다시 10~20초 더 돌립니다. (완전히 익을 때까지)
        3.  **토스트:** 식빵을 토스트기에 굽거나 (없다면 그냥 먹습니다).
        4.  구워진 식빵 위에 버터나 잼을 바르고, 스크램블을 올려 맛있게 먹습니다! 🍽️ 
        
        **🚨 안전 Tip:** 계란을 돌릴 때는 터지지 않도록 포크로 구멍을 내거나 뚜껑을 살짝만 덮으세요.
        """)
        
    elif selected_recipe == "간단 샌드위치":
        st.subheader("간단 샌드위치 레시피 (노-컷팅)")
        st.markdown("""
        **재료:** 식빵 2장, 슬라이스 햄, 슬라이스 치즈, 마요네즈/케첩
        
        **순서:**
        1.  **식빵 바르기:** 식빵 한 쪽에 마요네즈나 케첩을 얇게 바릅니다.
        2.  **재료 쌓기:** 그 위에 슬라이스 햄과 치즈를 차례로 올립니다.
        3.  **덮기:** 나머지 식빵으로 덮으면 간단한 샌드위치 완성!
        4.  (선택) 전자레인지에 15초 정도 돌리면 치즈가 살짝 녹아 더 맛있어요! 😋
        
        **📌 영양 Tip:** 상추나 오이 슬라이스를 추가하면 더욱 신선하고 건강하게 즐길 수 있습니다.
        """)
        
    elif selected_recipe == "참치 마요네즈 크래커 (노-쿡)":
        st.subheader("참치 마요네즈 크래커 레시피 (불 없이 만드는 영양 간식)")
        st.markdown("""
        **재료:** 참치캔 (작은 것), 마요네즈 2큰술, 크래커 (참*롱 등), 후추 약간
        
        **순서:**
        1.  **참치 기름 제거:** 참치캔의 뚜껑을 살짝 열고 기울여서 기름을 완전히 따라 버립니다. (가장 중요!)
        2.  **섞기:** 볼에 기름을 뺀 참치와 마요네즈, 후추를 넣고 포크로 잘 섞어줍니다.
        3.  **올리기:** 크래커 위에 섞은 참치 마요네즈를 적당량 올립니다.
        4.  **완성:** 예쁘게 플레이팅하여 맛있게 먹습니다! 🥳
        
        **🐟 꿀 Tip:** 다진 양파나 옥수수 콘을 조금 넣어 섞으면 식감이 더욱 좋아집니다.
        """)

    elif selected_recipe == "시리얼과 우유 (간단 식사)":
        st.subheader("시리얼과 우유 레시피")
        st.markdown("""
        **재료:** 좋아하는 시리얼, 우유 (또는 두유), 그릇
        
        **순서:**
        1.  **시리얼 담기:** 그릇에 시리얼을 먹고 싶은 만큼 담습니다.
        2.  **우유 붓기:** 우유를 시리얼이 살짝 잠길 정도로 붓습니다.
        3.  **먹기:** 우유에 시리얼이 눅눅해지기 전에 빨리 먹습니다. 🥛
        
        **🍎 추가:** 바나나, 딸기 등 과일을 잘라서 넣으면 더 맛있고 영양도 많아요!
        """)
    
    elif selected_recipe == "과일 꼬치 (영양 간식)":
        st.subheader("과일 꼬치 레시피")
        st.markdown("""
        **재료:** 좋아하는 과일 (딸기, 포도, 바나나, 방울토마토 등), 나무 꼬치 또는 포크
        
        **순서:**
        1.  **과일 씻기:** 과일을 깨끗하게 물에 씻고, 물기를 닦아냅니다.
        2.  **자르기:** 바나나처럼 큰 과일은 먹기 좋은 크기로 자릅니다. (칼 사용 시 부모님께 도움 요청!)
        3.  **꼬치 만들기:** 나무 꼬치에 준비된 과일을 하나씩 조심스럽게 꽂습니다.
        4.  **즐기기:** 알록달록한 과일 꼬치를 맛있게 먹습니다! 🌈
        
        **⚠️ 안전 Tip:** 나무 꼬치 끝은 뾰족하니 다치지 않도록 조심해서 다뤄야 합니다.
        """)

elif current_page == "주: 안전 대처":
    display_home_button()
    
    st.header("🏠 주: 낯선 사람 방문 시 대처법")
    st.markdown("아이 혼자 집에 있을 때 낯선 사람이 문을 두드리거나 전화를 걸어올 경우, 안전하게 대처하는 방법을 알려줍니다.")
    
    st.warning("🚨 **가장 중요한 규칙:** 혼자 있을 때는 절대 문을 열어주지 않고, 혼자 있다는 사실을 알리지 않습니다.")
    
    st.subheader("상황별 대처 시뮬레이션")
    scenario = st.radio(
        "어떤 상황에 대한 대처법을 알고 싶으세요?",
        ["1. 택배/배달 기사라고 할 때", "2. '엄마/아빠 친구' 또는 수리 기사라고 할 때", "3. 문 앞에서 시끄럽게 문을 두드릴 때"]
    )
    
    if scenario == "1. 택배/배달 기사라고 할 때":
        st.info("""
        **대처법:**
        -   **절대 문을 열지 마세요.** 인터폰으로만 대화합니다.
        -   "잠시만요" 또는 "부모님이 곧 오십니다. 문 앞에 놓고 가주세요" 라고만 말합니다.
        -   **부모님께 즉시 문자 메시지를 보내거나 전화를 걸어 상황을 알립니다.** (아래 버튼으로 알림을 보내세요)
        """)
        if st.button("부모님께 즉시 알림 보내기 (택배/배달)", key="alert_1"):
            log_safety_event(scenario)
            
    elif scenario == "2. '엄마/아빠 친구' 또는 수리 기사라고 할 때":
        st.info("""
        **대처법:**
        -   **절대 문을 열지 마세요.**
        -   **"부모님께 전화로 연락하셨나요?"** 라고 물어보고, 부모님이 직접 허락하기 전까지는 열어주지 않습니다.
        -   **부모님께 바로 전화해서 사실 여부를 확인합니다.** (아래 버튼으로 알림을 보내세요)
        """)
        if st.button("부모님께 즉시 알림 보내기 (친구/수리 기사)", key="alert_2"):
            log_safety_event(scenario)
            
    elif scenario == "3. 문 앞에서 시끄럽게 문을 두드릴 때":
        st.info("""
        **대처법:**
        -   **절대 소리를 내거나 반응하지 않습니다.** (집에 아무도 없는 것처럼)
        -   부모님께 문자로 상황을 알리고, 너무 무섭다면 **112에 신고할 준비**를 합니다.
        -   만약 인터폰으로 얼굴이 보인다면, **"지금 경찰서에 연락할게요"**라고 단호하게 말합니다. (아래 버튼으로 알림을 보내세요)
        """)
        if st.button("부모님께 즉시 알림 보내기 (시끄러운 방문객)", key="alert_3"):
            log_safety_event(scenario)

elif current_page == "학업: 기초 학습":
    display_home_button()
    
    st.header("📚 학업: 한글 & 숫자 기초 공부")
    st.markdown("충분한 학업적 도움을 받지 못하는 아이들을 위한 한글과 숫자 기초 학습을 돕습니다.")
    
    study_type = st.radio(
        "무엇을 공부하고 싶으세요?",
        ["한글 (자음/모음)", "숫자 (덧셈/뺄셈 연습)"]
    )
    
    if study_type == "한글 (자음/모음)":
        st.subheader("한글 자음/모음 기초 익히기")
        st.markdown("""
        | 자음 | 이름 | 예시 단어 |
        |:---:|:---:|:---:|
        | **ㄱ** | 기역 | **가**방, **기**차 |
        | **ㄴ** | 니은 | **나**비, **나**무 |
        | **ㄷ** | 디귿 | **다**리, **도**로 |
        | **ㄹ** | 리을 | **라**면, **라**디오 |
        | **ㅁ** | 미음 | **마**음, **모**자 |
        
        | 모음 | 소리 | 예시 단어 |
        |:---:|:---:|:---:|
        | **ㅏ** | '아' | 아**이** |
        | **ㅑ** | '야' | **야**구 |
        | **ㅓ** | '어' | 어**머니** |
        | **ㅕ** | '여' | **여**우 |
        | **ㅗ** | '오' | 오**리** |
        
        **학습 Tip:** 자음과 모음을 합쳐서 '가, 나, 다, 라' 소리를 내어보세요. (예: ㄱ + ㅏ = 가) 
        """)
    
    elif study_type == "숫자 (덧셈/뺄셈 연습)":
        st.subheader("간단한 덧셈과 뺄셈 연습")
        st.markdown("주어진 문제를 풀어보세요. 정답은 버튼을 누르면 확인할 수 있습니다.")
        
        # 문제 1: 덧셈
        q1 = st.number_input("문제 1: 5 + 3 = ?", min_value=0, max_value=20, key="q1_input")
        if st.button("문제 1 정답 확인"):
            if q1 == 8:
                st.success("정답입니다! 👏")
            else:
                st.error("다시 시도해 보세요. (힌트: 5 다음 3번 더 세어보세요!)")
                
        # 문제 2: 뺄셈
        q2 = st.number_input("문제 2: 9 - 4 = ?", min_value=0, max_value=10, key="q2_input")
        if st.button("문제 2 정답 확인", key="q2_check"): # 키 중복 방지
            if q2 == 5:
                st.success("정답입니다! 👏")
            else:
                st.error("다시 시도해 보세요. (힌트: 9에서 4를 빼면?)")

elif current_page == "인간관계: 마음 상담":
    display_home_button()
    
    st.header("🤝 인간관계: 마음 상담소")
    st.markdown("친구, 가족, 선생님과의 관계에서 오는 어려움이나 고민을 털어놓고 대응 방안을 상담해 드립니다.")
    
    st.info("여기에 당신의 고민을 익명으로 적어주세요. 마음을 열고 조심스럽게 조언을 드릴게요.")
    
    # 상담 내용을 입력받는 텍스트 영역
    counseling_text = st.text_area("당신의 고민을 자세히 적어주세요:", height=200)
    
    if st.button("조언 받기"):
        if counseling_text:
            st.subheader("💡 저희의 조언입니다.")
            
            advice = ""
            # 간단한 키워드 기반의 상담 응답 흉내
            if "친구" in counseling_text and "싸웠" in counseling_text:
                advice = "친구와의 다툼으로 힘드시군요. 싸웠을 때는 잠시 시간을 갖고 감정을 가라앉히는 것이 중요해요. 그 후 친구에게 **'나는 네가 그럴 때 서운했어'**처럼 '나'의 감정을 전달하는 방식으로 대화해 보세요. 진심 어린 사과나 대화는 관계를 회복시키는 가장 좋은 방법입니다."
            elif "공부" in counseling_text and "스트레스" in counseling_text:
                advice = "학업 스트레스가 심할 때는 잠시 좋아하는 취미 활동(음악 감상, 그림 그리기 등)을 하면서 재충전하는 시간을 갖는 것이 좋습니다. **스트레스가 심하다고 스스로를 비난하지 마세요.** 작은 목표를 세워 하나씩 달성하면서 성취감을 느끼는 것도 중요."
            elif "가족" in counseling_text and ("대화" in counseling_text or "이해" in counseling_text):
                advice = "가족 관계에 대한 고민이시군요. 가족 구성원끼리 서로의 마음을 이해하는 것은 매우 중요합니다. 혹시 대화가 어렵다면, 편지를 써서 자신의 마음을 전달해 보는 것도 좋은 방법이에요. 가족은 언제나 당신의 가장 든든한 지원군입니다."
            else:
                advice = "힘든 고민을 털어놓아 주셔서 감사합니다. 지금 당신이 겪는 어려움은 결코 혼자만의 문제가 아닙니다. 가장 믿을 수 있는 어른(부모님, 선생님, 상담사)에게 이 고민을 이야기하고 도움을 청하는 **용기**를 내주세요. 당신의 마음을 응원합니다! 💖"

            st.markdown(advice)

            # NEW: 상담 기록 로그 저장
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            st.session_state['counseling_log'].append({
                'time': now, 
                'query': counseling_text, 
                'advice': advice
            })
            st.toast("✅ 상담 기록이 부모님 대시보드에 저장되었습니다.")
        else:
            st.warning("고민 내용을 먼저 입력해 주세요.")

# ------------------------------------------------
# 사이드바 (정보 섹션 및 대시보드)
# ------------------------------------------------

# --- 사이드바 로고 및 회사 이름 (이전 버전 복구) ---
st.sidebar.markdown("""
<div style="text-align: center; padding: 10px; background-color: #f0f2f6; border-radius: 10px;">
    <span style="font-size: 36px; display: block; margin-bottom: 5px;">👨‍👧‍👦</span>
    <p style="font-weight: bold; font-size: 16px; margin: 0; color: #333;">보스베이비 주식회사</p>
</div>
""", unsafe_allow_html=True)
st.sidebar.markdown("---")
# --- END 복구 ---


st.sidebar.header("👶 아이 프로필 설정")

# 아이 나이대 선택
age_group_options = {
    "5-7세 (유아)": 6,
    "8-10세 (초등 저학년)": 9,
    "11-13세 (초등 고학년)": 12,
    "14-16세 (중학생)": 15
}
selected_age_label = st.sidebar.selectbox(
    "아이의 나이대 선택:", 
    list(age_group_options.keys()), 
    index=list(age_group_options.values()).index(st.session_state['child_profile']['age']) if st.session_state['child_profile']['age'] in age_group_options.values() else 0 # 5-7세 기본 선택
)
st.session_state['child_profile']['age'] = age_group_options[selected_age_label]

# 아이 성별 선택
selected_gender = st.sidebar.radio(
    "성별:", 
    ["선택 안함", "남자", "여자"], 
    key="gender_radio"
)
st.session_state['child_profile']['gender'] = selected_gender

st.sidebar.markdown("---")

st.sidebar.header("👨‍👩‍👧‍👦 부모님 대시보드 (알림)")

# 안전 알림 기록 표시
if st.session_state['safety_log']:
    st.sidebar.subheader("🚨 안전 알림 기록")
    for i, log in enumerate(reversed(st.session_state['safety_log'])):
        st.sidebar.markdown(f"**[{i+1}번째]** {log['time']} - {log['message']}")
else:
    st.sidebar.caption("안전 알림 기록이 없습니다.")

st.sidebar.markdown("---")

# 상담 기록 표시
if st.session_state['counseling_log']:
    st.sidebar.subheader("💖 상담 기록")
    for i, log in enumerate(reversed(st.session_state['counseling_log'])):
        # expnder를 사용하여 공간 절약
        with st.sidebar.expander(f"**[{i+1}번째]** {log['time']}"):
             st.markdown(f"**아이 고민:** {log['query'][:50]}...")
             st.markdown(f"**제공 조언:** {log['advice'][:50]}...")
else:
    st.sidebar.caption("마음 상담 기록이 없습니다.")
    
st.sidebar.markdown("---")

st.sidebar.header("앱 정보")
st.sidebar.markdown("""
**앱 이름:** 엄준식 (엄빠가 준비한 상식)
\n이 앱은 Python과 Streamlit을 사용하여 만들어졌습니다.
지속적으로 기능이 업데이트될 예정입니다.
""")
