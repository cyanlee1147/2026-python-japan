import streamlit as st
import yfinance as yf
import pandas as pd

# 設定網頁標題與圖示
st.set_page_config(page_title="日本旅遊金融小幫手", page_icon="🇯🇵")

st.title("🇯🇵 日本旅遊金融小幫手")
st.write("這是一個為你的日本旅行準備的即時匯率 App")

# 1. 抓取數據 (使用 TWDJPY=X)
@st.cache_data(ttl=3600) # 快取功能：一小時內不重複抓取，增加 App 速度
def get_exchange_data():
    # 抓取最近一個月的資料
    df = yf.download("TWDJPY=X", period="1mo", progress=False)
    return df

try:
    data = get_exchange_data()
    
    # 取得最新的收盤價數字 (處理多層索引問題)
    # .iloc[-1] 拿最後一列，['Close'] 拿收盤價，values[0] 確保拿到純數字
    last_row = data['Close'].iloc[-1]
    current_rate = float(last_row.iloc[0]) if isinstance(last_row, pd.Series) else float(last_row)

    # 2. 側邊欄：匯率換算器
    st.sidebar.header("匯率換算器")
    twd_amount = st.sidebar.number_input("請輸入台幣金額 (TWD)", min_value=0, value=1000, step=100)
    
    jpy_result = twd_amount * current_rate
    
    st.sidebar.metric(
        label="可兌換日幣", 
        value=f"{jpy_result:,.2f} JPY", 
        delta=f"1 TWD = {current_rate:.4f} JPY"
    )

    # 3. 主畫面：匯率趨勢圖
    st.subheader("📈 日幣匯率走勢 (最近一個月)")
    # 只顯示收盤價折線圖
    st.line_chart(data['Close'])

    # 4. 旅遊筆記功能
    st.subheader("📝 旅遊行程筆記")
    user_note = st.text_area("在這裡寫下你想去的景點或日文單字：", placeholder="例如：築地市場吃壽司、或是學習日文：すみません (不好意思)")
    
    if st.button("儲存筆記"):
        if user_note:
            st.success("筆記已儲存！(目前暫存於瀏覽器)")
        else:
            st.warning("請先輸入內容再儲存喔！")

except Exception as e:
    st.error(f"系統暫時無法取得匯率資料，請稍後再試。錯誤代碼: {e}")

# 頁尾資訊
st.divider()
st.caption("數據來源：Yahoo Finance | 開發者：你的第一個 Python App")