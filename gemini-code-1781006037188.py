import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================================
# ⚙️ 全域核心控制變數（方便隨時修改數值）
# =========================================================================
# 1. 募資與財務變數
FUNDRAISING_GOAL = 50000000        # 總籌資目標（新台幣）
CURRENT_FUNDED = 36850000          # 當前已籌得金額
TOTAL_MARKETING_BUDGET = 15000000  # 總行銷預算（新台幣）

# 行銷預算精確比例分配（總和須為 1.0，即 100%）
MARKETING_PIE = {
    "數位與社群廣告 (Meta/Google/TikTok)": 0.35,
    "線下實體看板與台北捷運包車": 0.25,
    "角色AI互動網頁與數位體驗開發": 0.15,
    "KOL網紅聯名與口碑行銷": 0.15,
    "首映會與線下沉浸式快閃店": 0.10
}

# 2. 角色文本互動劇本資料
CHARACTER_SCRIPTS = {
    "K (記憶獵人)": {
        "intro": "活動於台北2088下層街區的私家偵探，專門潛入黑市大腦晶片提取關鍵記憶。",
        "dialogues": {
            "你是誰？為什麼在雨中跟著我？": "「在這座霓虹城市裡，知道太多記憶的人通常活不過霓虹燈熄滅的時候。我是K，有人出高價，要我買妳昨晚遺忘的那段記憶。」",
            "這座城市（台北2088）出了什麼問題？": "「巨型企業控制了上層大樓的陽光，而我們只能在下層街區吸著帶有重金屬的電子雨。每個人都想靠格式化大腦來逃避現實，這就是問題。」",
            "願意加入我們的反抗陣線嗎？": "「（點燃電子菸）加入妳們？那能幫我付下個月的晶片維護費嗎？不過...看在妳眼神像我妹妹的份上，訂金打八折。」"
        }
    },
    "明美 (賽博反抗軍領袖)": {
        "intro": "地下駭客組織『霓虹靈魂』創辦人，誓言奪回市民的記憶自主權。",
        "dialogues": {
            "妳的目標是什麼？": "「企業將人類靈魂商品化，販售虛假的幸福記憶。我們要駭進中央伺服器，把真正屬於台北市民的真實歷史還給他們！」",
            "目前的行動遇到什麼阻礙？": "「企業的數位獵殺部隊無處不在。我們需要更多的資金來升級量子黑客終端機，這也是這個籌資網站存在的意義。」",
            "如果我贊助這個計畫，我能得到什麼？": "「妳的名字將被永久加密刻在台北2088的自由紀念碑原始碼中。當新世界到來，妳就是造物主之一。」"
        }
    }
}

# =========================================================================
# 🎨 網頁前端與視覺美學設定
# =========================================================================
st.set_page_config(page_title="NEON SOULS: 台北 2088 官方籌備網", page_icon="⚡", layout="wide")

# 套用賽博朋克暗黑霓虹風 CSS
st.markdown("""
    <style>
    .main { background-color: #080b0e; color: #e2e8f0; }
    h1, h2, h3 { font-family: 'Noto Sans TC', sans-serif; color: #00ffcc; text-shadow: 0 0 10px #00ffcc; }
    .stProgress > div > div > div > div { background-image: linear-gradient(to right, #ff007f , #00ffcc); }
    .budget-table { background-color: #121820; border-radius: 8px; padding: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("⚡ NEON SOULS: 台北 2088 // 電影官方籌資與互動行銷矩陣")
st.caption("「記憶是商品，而靈魂是唯一的反抗。」— 數位出版期末專題作品")
st.write("---")

# =========================================================================
# 📊 第一區塊：群眾募資進度條與概念企劃
# =========================================================================
st.header("🪐 一、電影企劃與全球募資計畫")
col_info, col_progress = st.columns([1, 1])

with col_info:
    st.markdown("""
    ### 🎬 故事大綱
    在 **2088年的台北**，巨型企業『康普頓科技』透過壟斷大腦記憶晶片技術，完全控制了社會階級。
    下層街區常年下著電子酸雨，人們依靠黑市記憶過活。
    記憶獵人 **K** 在一次任務中意外發現了反抗軍領袖 **明美** 被洗去的關鍵記憶，
    這段記憶中隱藏著推翻企業極權的終極代碼...
    """)
    st.warning("✦ 預計開鏡時間：2026 年 Q4 | 上映時間：2027 年暑假檔期 ✦")

with col_progress:
    st.markdown("### 📈 實時籌資進度條")
    progress_percentage = CURRENT_FUNDED / FUNDRAISING_GOAL
    st.progress(min(progress_percentage, 1.0))
    
    c1, c2, c3 = st.columns(3)
    c1.metric("已籌金額", f"${CURRENT_FUNDED:,.0f} NTD")
    c2.metric("目標金額", f"${FUNDRAISING_GOAL:,.0f} NTD")
    c3.metric("達成率", f"{progress_percentage*100:.1f}%")
    
    st.info(f"💡 本項目尚需 **${(FUNDRAISING_GOAL - CURRENT_FUNDED):,.0f} NTD** 即可完成第一階段拍攝準備！")

st.write("---")

# =========================================================================
# 🎭 第二區塊：觀眾互動區 (角色文本互動)
# =========================================================================
st.header("👁️ 二、下層街區情報網：角色文本對話互動")
st.write("選擇一位電影關鍵角色，潛入他們的大腦晶片進行深度對話，解鎖隱藏劇情：")

selected_char = st.selectbox("請選擇通訊對象：", list(CHARACTER_SCRIPTS.keys()))

if selected_char:
    char_data = CHARACTER_SCRIPTS[selected_char]
    st.markdown(f"**角色背景簡介：** {char_data['intro']}")
    
    questions = list(char_data['dialogues'].keys())
    selected_q = st.selectbox("請選擇你想對他說的話或提問：", ["--- 請選擇提問 ---"] + questions)
    
    if selected_q != "--- 請選擇提問 ---":
        st.markdown(f"🗣️ **妳的提問：** `{selected_q}`")
        st.markdown(f"🤖 **{selected_char} 的回應：**")
        st.success(char_data['dialogues'][selected_q])

st.write("---")

# =========================================================================
# 💰 第三區塊：行銷企劃與預算精確比例分配
# =========================================================================
st.header("💸 三、電影全球行銷預算與分配架構")
st.write(f"本片總預算中，編列 **${TOTAL_MARKETING_BUDGET:,.0f} NTD** 作為全球一體化行銷經費。以下為精確預算比例：")

col_table, col_chart = st.columns([1, 1])

with col_table:
    budget_data = []
    for item, percent in MARKETING_PIE.items():
        allocated_amount = TOTAL_MARKETING_BUDGET * percent
        budget_data.append({
            "行銷項目類別": item,
            "預算佔比": f"{percent * 100:.0f}%",
            "分配金額": f"${allocated_amount:,.0f} 元"
        })
    df = pd.DataFrame(budget_data)
    st.table(df)

with col_chart:
    # 使用 Matplotlib 繪製精緻的網頁內建圓餅圖
    fig, ax = plt.subplots(figsize=(6, 4), facecolor='#080b0e')
    ax.set_facecolor('#080b0e')
    
    labels = [f"{k} ({v*100:.0f}%)" for k, v in MARKETING_PIE.items()]
    sizes = list(MARKETING_PIE.values())
    colors = ['#ff007f', '#00ffcc', '#0099ff', '#ffcc00', '#9933ff']
    
    wedges, texts = ax.pie(sizes, colors=colors, startangle=140, textprops=dict(color="w", size=8))
    ax.legend(wedges, labels, title="預算分配項目", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1), facecolor='#121820', labelcolor='w')
    ax.axis('equal')
    
    st.pyplot(fig)

# =========================================================================
# 🔒 學生版權宣告資訊
# =========================================================================
st.write("---")
col_f1, col_f2 = st.columns(2)
with col_f1:
    st.caption("© 2026 《NEON SOULS: TAIPEI 2088》 電影籌備委員會. All Rights Reserved.")
with col_f2:
    st.markdown("<p style='text-align: right; color:#94a3b8; font-size:12px;'>圖傳進二甲 Ｃ１１３０４０觀測 Ｃ１１３０４００４４ 陳誼芳 期末專題作品</p>", unsafe_allow_html=True)