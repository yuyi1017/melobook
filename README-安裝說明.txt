★Melobook★ PWA・Iteration-01
================================

這是 iPhone 可加入主畫面的網頁 App，資料與照片只存在你的裝置。

正式安裝到 iPhone
1. 將整個資料夾部署到有 HTTPS 的靜態網站（GitHub Pages、Cloudflare Pages 等）。
2. 用 iPhone 的 Safari 開啟該網址。
3. 點 Safari 的「分享」按鈕。
4. 選「加入主畫面」，名稱保留為 Melobook。
5. 往後都從主畫面的 ★Melobook★ 圖示開啟。

Windows 本機試用
1. 雙擊 start-server-windows.bat。
2. 電腦瀏覽器開啟 http://127.0.0.1:8080/。
3. 同一 Wi-Fi 的手機可開啟視窗顯示的區域網路網址。
注意：區域網路的 http 網址只適合試畫面，iPhone 正式安裝與離線功能需要 HTTPS。

資料安全
- 每週到「資料」頁匯出完整 JSON 備份，存進 iCloud Drive。
- 備份包含品項、套裝、交易與照片。
- 近半年週結算是顯示範圍；更舊的原始交易不會被自動刪除。
- 清除 Safari 網站資料或刪除主畫面 App 前，一定要先備份。

相容匯入
- ★Melobook★ PWA 備份
- 舊衣本帳網頁版備份
- ★Melobook★ Windows Iteration-10 data.json

版本：Melobook-PWA-Iteration-01
