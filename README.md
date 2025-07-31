# Tainex 活動爬蟲專案

## 檔案結構

-   `tainex.py`：使用 Selenium 與 BeautifulSoup 擷取 [tainex.com.tw](https://www.tainex.com.tw/event) 活動資訊。
-   `test.py`：使用 requests 與 BeautifulSoup 測試網頁 HTML 內容。
-   `chromedriver.exe`：Selenium 所需的 ChromeDriver 執行檔。

## 使用方式

### 1. 安裝必要套件

```sh
pip install selenium beautifulsoup4 requests
```

### 2. 執行主程式

確保 `chromedriver.exe` 與 `tainex.py` 在同一資料夾，執行：

```sh
python tainex.py
```

程式會自動以無頭模式開啟瀏覽器，等待 JS 渲染後擷取活動資訊並印出。

### 3. 測試 requests 抓取

執行：

```sh
python test.py
```

可檢查 requests 取得的 HTML 內容。

## 注意事項

-   `chromedriver.exe` 版本需與本機 Chrome 瀏覽器相符。
-   若在伺服器或虛擬環境執行，建議使用無頭模式與禁用 GPU。

## 參考

-   [Selenium 官方文件](https://www.selenium.dev/documentation/)
-   [BeautifulSoup 文件](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
