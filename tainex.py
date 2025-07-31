# 匯入 selenium 所需要的元件
from selenium import webdriver  # 控制瀏覽器
from selenium.webdriver.chrome.service import Service  # 指定 ChromeDriver 路徑
from selenium.webdriver.chrome.options import Options  # 設定瀏覽器參數

# BeautifulSoup 用來解析 HTML
from bs4 import BeautifulSoup

# time 模組，用來強制等網頁載入完成
import time

# -------- 瀏覽器設定 --------
# 建立一個 Chrome 的設定物件
chrome_options = Options()

# 開啟「無頭模式」，不會跳出瀏覽器視窗（但背景仍然會跑 Chrome）
chrome_options.add_argument('--headless')

# 禁用 GPU，確保在一些虛擬環境或伺服器上更穩定
chrome_options.add_argument('--disable-gpu')


# -------- 建立 ChromeDriver 服務物件 --------
# 指定你的 chromedriver 路徑，這裡假設放在此 .py 檔案同個資料夾
service = Service('./chromedriver.exe')


# -------- 建立瀏覽器物件 --------
# 這樣就能用 selenium 操控 Chrome
driver = webdriver.Chrome(service=service, options=chrome_options)


# -------- 請求目標網址 --------
# 瀏覽器打開網址（這會像你手動在電腦打網址一樣）
driver.get('https://www.tainex.com.tw/event')


# -------- 等待 JS 動態渲染完成 --------
# JS 動態渲染可能需要幾秒，這裡用 sleep 強制等 5 秒（更穩定的方法可以用 WebDriverWait）
time.sleep(5)


# -------- 取得當前網頁的完整 HTML --------
# 等到 JS 渲染完，這裡取得的是完整的瀏覽器 DOM 結果
soup = BeautifulSoup(driver.page_source, 'html.parser')


# -------- 用 BeautifulSoup 擷取資料 --------
# 使用 CSS Selector 選出所有活動區塊
event_boxes = soup.select('.event_box')

# 印出找到的活動數量，確認是否成功
print('找到活動數量：', len(event_boxes))


# -------- 逐一擷取每個活動資訊 --------
for event in event_boxes:
    # 抓取活動日期區塊
    date_tag = event.select_one('.event_date')

    # 抓取活動標題區塊
    title_tag = event.select_one('.event_title')

    # 取出文字，並用 strip() 去掉多餘空白，若沒找到就顯示 '無日期' 或 '無標題'
    date = date_tag.get_text(strip=True) if date_tag else '無日期'
    title = title_tag.get_text(strip=True) if title_tag else '無標題'

    # 印出結果
    print(f'活動日期：{date}')
    print(f'活動標題：{title}')
    print('---')


# -------- 關閉瀏覽器 --------
# 結束這次 selenium 任務，釋放資源
driver.quit()
