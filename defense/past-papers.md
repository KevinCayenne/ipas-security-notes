# 考古題：資訊安全防護實務

[← 回目錄](../README.md)

這裡整理每一題的**考點、答案和理由**，不轉貼原題。建議先用下面的連結自己做一次，再回來對答案。

## 題目連結

| 梯次 | 題目 |
| --- | --- |
| 115 年第二次 | [官方 PDF](https://www.ipas.org.tw/api/proxy/uploads/certification_resource/f7ae889e26b0417fb041f79e2b21cc13/115-2%E5%85%AC%E5%91%8A%E8%A9%A6%E9%A1%8C_I22-5101%20%E8%B3%87%E8%A8%8A%E5%AE%89%E5%85%A8%E9%98%B2%E8%AD%B7%E5%AF%A6%E5%8B%99_20260904145255.pdf)、[線上題庫](https://forms.gle/hMrSDtVZMm3sVVeS8) |
| 115 年第一次 | [題庫 1](https://forms.gle/PwNpRVBBgevK7Enu6)、[題庫 2](https://forms.gle/CRWYZsGJiQuhwBGTA) |
| 114 年第二次 | [線上題庫](https://forms.gle/Vo4R742eVBXWVzGD9) |
| 114 年第一次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLScMbsIl-6BdvkuIwtMD9-Hm2GFkPYAoVEwJRa5ccoeKoP1V3w/viewform?usp=header) |
| 113 年第二次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLScMWyZGvu_mnrHm0zbEMbVyZeVMbo74dtOfJ3QPjNBrCPnexg/viewform?usp=header) |
| 113 年第一次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSeB6mNIsMp77t6s2oDJiUDL5SOHmX2MqKzm8KKcOxnEQjqHRA/viewform?usp=header) |
| 112 年第二次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSfnY7owfX454Y-xa28sRzwpM919J4p2_INdRA-IXtp5jMkL-w/viewform?usp=header) |
| 112 年第一次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSfpn6AakYSHrpu4by_Z9S84gg1C_LANU93hMtiO2X3bwoJPRw/viewform?usp=header) |

官方網站只放最近一次的試題和答案。更早的線上題庫由考生整理，內容沒有逐一核對，有疑問以官方為準。108 到 111 年在[題庫總頁](https://cybersecurity-exam.blogspot.com/2025/02/?m=0)，年代較舊，法規和標準可能已經改版。

## 115 年第二次（官方答案）

答案來自官方公告試題。官方沒有附解析，理由是整理時寫的說明。

| 題號 | 題型 | 考點 | 答案 | 為什麼 | 講義 |
| --- | --- | --- | --- | --- | --- |
| 1 | 單選 | 哪個屬於橫向移動 | A | 內部魚叉式釣魚在 ATT&CK 屬於橫向移動；LLMNR 下毒屬於憑證存取 | [9](09-attacks-malware-analysis.md) |
| 2 | 單選 | XSS 偷 Cookie 屬於哪類威脅 | C | 盜用登入狀態等於冒充他人 | [8](08-web-api-vulnerabilities.md) |
| 3 | 單選 | IDOR 的修法 | A | 伺服器端逐物件檢查權限；WAF 只是緩解 | [8](08-web-api-vulnerabilities.md) |
| 4 | 複選 | SSRF 的特性 | A、C | 參數可觸發內部請求，也能用其他協定；它可以掃內網和本機 | [8](08-web-api-vulnerabilities.md) |
| 5 | 單選 | 第三方元件沒修補（情境） | D | 沒有盤點和追蹤是根本原因 | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 6 | 單選 | 基底映像檔被污染（情境） | C | 供應鏈攻擊 | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 7 | 單選 | 容器感染後恢復（情境） | B | 終止感染實例，用乾淨映像檔經 CI/CD 重新部署 | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 8 | 複選 | 強化容器防護（情境） | B、C、D | 掃描簽章、出口過濾、零信任隔離 | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 9 | 單選 | JNDI 注入但不能升級 | C | 用 WAF 過濾；只封 80 埠無效 | [8](08-web-api-vulnerabilities.md) |
| 10 | 單選 | 零時差漏洞還沒有修補 | A | WAF 或 IPS 虛擬修補 | [7](07-network-system-operations.md) |
| 11 | 單選 | BIA 數值哪裡矛盾 | A | RTO 比 MTD 還長 | [3](../planning/03-risk-and-continuity.md) |
| 12 | 單選 | 採購契約的安全維運 | B | 把設備更新責任寫進維護契約 | [7](07-network-system-operations.md) |
| 13 | 單選 | 廠商維護帳號被盜 | A | 改用動態權限；MFA 本來就有了 | [7](07-network-system-operations.md) |
| 14 | 單選 | TLP:AMBER 怎麼用 | B | 只給需要知道的人用於防護 | [6](../planning/06-monitoring-incident-response.md) |
| 15 | 複選 | 7 層 HTTP 洪水 | A、C、D | CDN、速率限制、人機驗證；封 UDP 無效 | [7](07-network-system-operations.md) |
| 16 | 複選 | 老舊 OT 的補償性控制 | A、B、D | 分段、隨身碟管控、被動監控；不能直接連網 | [10](10-ot-ics-security.md) |
| 17 | 單選 | AI 服務被大量查詢（情境） | C | AI Gateway 偵測並封鎖可疑 token | [4](../planning/04-ai-security.md) |
| 18 | 單選 | 應變動作的組合（情境） | D | 需對照官方附圖 | [6](../planning/06-monitoring-incident-response.md) |
| 19 | 單選 | 疑似 AI 資料外洩（情境） | C | 先當成疑似外洩並啟動調查；HTTPS 不代表行為正常 | [4](../planning/04-ai-security.md) |
| 20 | 複選 | 依警訊判斷攻擊（情境） | B、C | 模型竊取與提示詞注入，需對照附圖 | [4](../planning/04-ai-security.md) |
| 21 | 單選 | 網域控制站的 LSASS 被存取 | D | 憑證傾印 | [9](09-attacks-malware-analysis.md) |
| 22 | 單選 | 對抗中間人釣魚 | A | FIDO2 實體金鑰綁定網域 | [9](09-attacks-malware-analysis.md) |
| 23 | 單選 | AI 代理事件的關鍵證據 | D | 完整的互動與工具呼叫紀錄 | [4](../planning/04-ai-security.md) |
| 24 | 複選 | 誘捕系統的類型 | B、C、D | 完整真實系統成本高，不適合大量部署 | [6](../planning/06-monitoring-incident-response.md) |
| 25 | 單選 | 445、135 掃描與 NTLM 失敗（情境） | B | SMB 漏洞加憑證工具的橫向移動 | [9](09-attacks-malware-analysis.md) |
| 26 | 單選 | Modbus 功能碼 90（情境） | B | Schneider Unity 私有指令，可能影響控制 | [10](10-ot-ics-security.md) |
| 27 | 單選 | HMI 記憶體採證（情境） | D | 離線輕量工具並監控資源 | [10](10-ot-ics-security.md) |
| 28 | 複選 | IT 與 OT 邊界的技術防護（情境） | A、B、D | 單向閘道、埠隔離、協定檢測；規章制度不是技術措施 | [10](10-ot-ics-security.md) |
| 29 | 單選 | EchoLeak 用了什麼技術 | B | 間接提示詞注入；資料外洩是結果 | [4](../planning/04-ai-security.md) |
| 30 | 單選 | 哪個不是反彈 shell | C | curl 下載後交給 bash 是下載執行 | [9](09-attacks-malware-analysis.md) |
| 31 | 單選 | Android 注入與掛鉤的權限 | B | 需要 Root | [9](09-attacks-malware-analysis.md) |
| 32 | 複選 | OT 滲透測試原則 | B、C | 被動監聽；停機或測試環境才主動測 | [10](10-ot-ics-security.md) |
| 33 | 單選 | 程序樹的初始鏈（情境） | A | Word 到 PowerShell 再到 rundll32 | [9](09-attacks-malware-analysis.md) |
| 34 | 單選 | update.dat 是什麼（情境） | D | 實際是帶惡意行為的 DLL | [9](09-attacks-malware-analysis.md) |
| 35 | 單選 | 程序注入的直接證據（情境） | D | malfind 找到 RWX 記憶體區段 | [9](09-attacks-malware-analysis.md) |
| 36 | 複選 | 不恰當的判斷（情境） | A、C、D | 合法起點、封鎖網域、走 443 都不能證明安全 | [9](09-attacks-malware-analysis.md) |
| 37 | 單選 | 盤點開源相依與惡意套件（情境） | C | SCA 並產出 SBOM | [11](11-pentest-code-review-health-check.md) |
| 38 | 單選 | 硬編碼金鑰的左移（情境） | D | 在 pre-commit 與 CI 阻擋 | [11](11-pentest-code-review-health-check.md) |
| 39 | 單選 | 執行期的 IDOR（情境） | B | DAST 加滲透測試 | [11](11-pentest-code-review-health-check.md) |
| 40 | 複選 | AI 產生的晶片設計有木馬（情境） | B、C | 供應鏈評估加 RTL 形式化驗證；SAST 看不懂硬體 | [11](11-pentest-code-review-health-check.md) |

## 115 年第一次（推定答案）

官網已經沒有這一次的試題，公開題庫也沒有附答案。下面是依觀念推定的，**不是官方答案**；資訊不足的題目標「不推定」。

| 題號 | 題型 | 考點 | 答案 | 為什麼 | 講義 |
| --- | --- | --- | --- | --- | --- |
| 1 | 單選 | 分析 AD 權限關係的工具 | A | BloodHound 這一類，紅藍隊都會用 | [9](09-attacks-malware-analysis.md) |
| 2 | 單選 | 憑證存取的技術 | D | 作業系統憑證傾印 | [9](09-attacks-malware-analysis.md) |
| 3 | 單選 | APT 找錯的 | B | APT 是長期潛伏，不會 24 小時內結束 | [9](09-attacks-malware-analysis.md) |
| 4 | 複選 | 可以遠端攻擊網頁伺服器 | A、C | 慢速連線、SQL 注入；藍牙和假基地台要在附近 | [9](09-attacks-malware-analysis.md) |
| 5 | 單選 | Received 標頭出現內網 IP | B | 真正來源可能被隱藏 | [7](07-network-system-operations.md) |
| 6 | 單選 | 信件沒有 DKIM 簽章 | B | 進一步驗證來源，不直接信任或刪除 | [7](07-network-system-operations.md) |
| 7 | 單選 | 網址被多家標記惡意 | A | 封鎖並通知同仁 | [7](07-network-system-operations.md) |
| 8 | 複選 | 驗證網址安全 | A、B、C | 查註冊、比對官網、用檢測工具；不能只看網域結尾 | [7](07-network-system-operations.md) |
| 9 | 單選 | 資安工具描述找錯的 | C | SIEM 主要收集內部日誌，不是只收外部情資 | [6](../planning/06-monitoring-incident-response.md) |
| 10 | 單選 | 降低橫向移動 | B | 依身分的動態群組，預設拒絕 | [7](07-network-system-operations.md) |
| 11 | 單選 | 還原到最接近災前的時間點 | B | RPO | [3](../planning/03-risk-and-continuity.md) |
| 12 | 單選 | PowerShell 行為對應的技術 | 不推定 | 列舉是 T1083，外傳是 T1041，要看題幹問哪個動作 | [9](09-attacks-malware-analysis.md) |
| 13 | 單選 | 現代 DLP 的核心 | B | 依內容和情境判斷 | [7](07-network-system-operations.md) |
| 14 | 單選 | 自動修正雲端設定錯誤 | A | CSPM | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 15 | 複選 | 遏制、根除與復原階段 | A、C、D | 決定通報屬於偵測與分析 | [6](../planning/06-monitoring-incident-response.md) |
| 16 | 複選 | 因應 AI 驅動的攻擊 | A、B、C | 行為分析、訓練、AI 過濾；每季更新黑名單不夠 | [4](../planning/04-ai-security.md) |
| 17 | 單選 | 哪個不是優先的治理標準 | C | ISO 27006 是給驗證機構用的 | [4](../planning/04-ai-security.md) |
| 18 | 單選 | 工廠資安維護 | 不推定 | 需要附圖 | [10](10-ot-ics-security.md) |
| 19 | 複選 | Zone 與 Conduit 的目的 | B、C | 降低橫向移動、設定區域安全等級 | [10](10-ot-ics-security.md) |
| 20 | 單選 | Conduit 的防火牆政策 | 不推定 | 需要附圖 | [10](10-ot-ics-security.md) |
| 21 | 單選 | 日誌的完整性與不可否認 | B | 遠端集中加簽章或雜湊鏈 | [6](../planning/06-monitoring-incident-response.md) |
| 22 | 單選 | 降低勒索軟體衝擊 | D | 離線備份 | [7](07-network-system-operations.md) |
| 23 | 單選 | 修補順序 | C | 對外可利用的高風險先修 | [7](07-network-system-operations.md) |
| 24 | 複選 | 勒索後安全復原 | A、C、D | 驗證備份、找根因、重設特權帳密 | [6](../planning/06-monitoring-incident-response.md) |
| 25 | 單選 | 疑似外流的第一步 | C | 依計畫隔離 | [6](../planning/06-monitoring-incident-response.md) |
| 26 | 單選 | 軟體供應鏈實務 | B | SBOM 加 CI/CD 的 SAST、DAST | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 27 | 單選 | 哪個無法解決雲端到地端的橫向移動 | C | 共用同一套帳密只會更糟 | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 28 | 複選 | 強化 ISMS | A、B、D | 紅隊演練、AI 規範、PAM 與 JIT；不能全部外包就不管 | [2](../planning/02-law-and-iso27001.md) |
| 29 | 單選 | 盲注的特性 | A | 靠網站的反應推斷資料 | [8](08-web-api-vulnerabilities.md) |
| 30 | 單選 | 程式混淆的作用 | B | 增加理解難度，不是無法逆向 | [9](09-attacks-malware-analysis.md) |
| 31 | 單選 | 提高檢測覆蓋率 | B | 威脅建模後人工測高風險模組 | [11](11-pentest-code-review-health-check.md) |
| 32 | 複選 | 三種檢測的定位 | A、C | 健診是技術檢查；源碼檢測不能取代其他 | [11](11-pentest-code-review-health-check.md) |
| 33 | 單選 | 改訂單編號看別人資料（情境） | C | 存取控制失效 | [8](08-web-api-vulnerabilities.md) |
| 34 | 單選 | 上題的解法（情境） | D，有爭議 | 選項裡沒有伺服器端授權檢查，這個最接近 | [8](08-web-api-vulnerabilities.md) |
| 35 | 單選 | 這個漏洞不會造成什麼（情境） | C | 不會讓整個資料庫結構外洩 | [8](08-web-api-vulnerabilities.md) |
| 36 | 複選 | Authorization 標頭與 JWT | A、B、C 較確定 | D 要看題幹怎麼描述 alg none | [8](08-web-api-vulnerabilities.md) |
| 37 | 單選 | 確認 SQL 注入的測試 | B | 真值條件 | [8](08-web-api-vulnerabilities.md) |
| 38 | 單選 | SQL 注入測試的錯誤觀念 | A | 萬用語法可能改到大量資料 | [8](08-web-api-vulnerabilities.md) |
| 39 | 單選 | 最不適切的 SQL 注入防護 | C | 限制長度擋不住 | [8](08-web-api-vulnerabilities.md) |
| 40 | 複選 | 最不可能繞過 WAF | B、D | 換 IP 和 ARP 欺騙都沒有改變請求內容 | [8](08-web-api-vulnerabilities.md) |
