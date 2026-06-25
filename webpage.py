import streamlit as st
import pandas as pd
from datetime import datetime #datetime모듈(도구상자)에서 datetime클래스 사용

today = datetime.now()

# 레이아웃(st.columns 사용)하여 돼지저금통, 제목, 오늘의 날짜을 위치
c1, c2, c3 = st.columns([2, 8, 3])         # 돼지는 왼쪽, 제목은 가운데, 날짜는 오른쪽

with c1 :                                # with을 써서 columns 1에는 이미지 삽입
    st.image('pig.png', width = 180)
    
with c2 :
    st.header('오늘은 얼마 썼지?? 🤔❓')           # 가계부 제목
    st.caption('"하루하루 똑똑하게 소비 관리하기"')     # 부제목

with c3 :                                       # 오른쪽 상단에 오늘 날짜 넣기
    # caption은 작은회색 설명글 출력(부가설명), write는 일반글자출력(본문)               
    # strftime()은 매서드로 시간을 원하는 형식의 문자열(str)로 바꿔주는 함수
    st.caption(today.strftime("📅 TODAY %Y. %m. %d")) 
    
    
# 위젯 함수을 사용하여 '오늘의 지출' 입력창 만들기
with st.container(border = True):           #  입력창을 박스처럼 보이게하기
    st.subheader("오늘의 지출 내역")

    category = st.selectbox(
        "🏷️ 항목을 선택하세요", ["🍚 식비", "☕ 커피/간식비", 
                         "🛒 생필품", "🏠 생활비"])

# st.number_input을 사용하여 지출 금액을 기입
# st.number_input은 숫자만 입력할 수 있는 입력창(위젯)
    money = st.number_input("💸 금액을 입력하세요",   
                        min_value = 0, 
                        step = 1000)

    memo = st.text_input("📝 메모를 입력하세요")


# session_state를 사용하여 지출 내역을 저장할 공간 만들기
if 'expenses' not in st.session_state:      # session_state에 'expenses'라는 항목이 없으면
        st.session_state.expenses = []    # 빈 리스트[]를 만들어서 저장.
    
# 추가하기 버튼을 눌렀을 때 저장
if st.button("💚 추가하기"): 
             st.session_state.expenses.append({
                 '항목': category,
                 '금액': money,
                 '메모': memo,
                 '날짜': today.strftime("%Y년 %m월 %d일") 
             })
             st.success('지출 내역이 추가되었습니다!')      # 성공 메시지 표시

st.divider()                            # 구분선 넣기
             
# 오늘 입력한 내역 보여주기
st.header('📋 오늘 입력한 내역')

if len(st.session_state.expenses) == 0:
    st.write('아직 입력한 지출 내역이 없어요')
else:
    expense_df = pd.DataFrame(st.session_state.expenses)  # 지출내역을 행렬(표)로 변환
    st.dataframe(expense_df)
    
    st.dataframe(expense_df, use_container_width = True)   # 표를 넓게 보이게 하기

st.divider() 
    
# 오늘은 얼마나 썼을까?
total_money = 0        # 총 지출을 저장할 변수 만들기 

for item in st.session_state.expenses:   # 저장한 지출내역 하나씩 꺼내기(총 지출계산)
    total_money += item['금액']

with st.container(border = True):    
    st.subheader("💸 오늘은 얼마나 썼을까?")

    st.metric(label = '💰 오늘 총 지출',
          value = f'{total_money:,}원')
    
    if total_money < 20000 :
        st.success("🌱 오늘은 정말 알뜰한 하루였어요!")
        
    elif total_money < 50000 :
        st.success("🐷 계획적인 소비를 했어요!")
        
    else :
        st.warning("🛍️ 오늘은 조금 많이 썼네요! 내일 다시 도전!")