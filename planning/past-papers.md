# 考古題：資訊安全規劃實務

[← 回目錄](../README.md)

這裡整理每一題的**考點、答案和理由**，不轉貼原題。建議先用下面的連結自己做一次，再回來對答案。

## 題目連結

| 梯次 | 題目 |
| --- | --- |
| 115 年第二次 | [官方 PDF](https://www.ipas.org.tw/api/proxy/uploads/certification_resource/f7ae889e26b0417fb041f79e2b21cc13/115-2%E5%85%AC%E5%91%8A%E8%A9%A6%E9%A1%8C_I21-5101%20%E8%B3%87%E8%A8%8A%E5%AE%89%E5%85%A8%E8%A6%8F%E5%8A%83%E5%AF%A6%E5%8B%99_20260904145219.pdf)、[線上題庫](https://forms.gle/mp5gk8JwS4QEAf8n9) |
| 115 年第一次 | [題庫 1](https://forms.gle/EokssxeuTvkq15kK7)、[題庫 2](https://forms.gle/9UWqyCDToubAStA19) |
| 114 年第二次 | [線上題庫](https://forms.gle/TYoxToo2We9jv9bY9) |
| 114 年第一次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSdRJY49-fr-yrBLa-o4zIOO-ygIH8uMwwmihdXy8F3ogFmfwA/viewform?usp=header) |
| 113 年第二次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSfrpT4hUn0D0UcahEYJhmqeMvGDChJdlv1KhirZQ-wpOg84Jg/viewform?usp=header) |
| 113 年第一次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSdttXxHthcWrzPfSqQFOKqgx87K5l8Z4Om2M-UBQ17pChGF9A/viewform?usp=header) |
| 112 年第二次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSf9hpUYHhuLnnUNAHFOOl9YBxgj_D9gRVBFedFdEHSGAO0i1Q/viewform?usp=header) |
| 112 年第一次 | [線上題庫](https://docs.google.com/forms/d/e/1FAIpQLSf0B9MSemkteMPY1P8xtVSyMBwbMUXL9pQAylMGhA5rMRpAyg/viewform?usp=header) |

官方網站只放最近一次的試題和答案。更早的線上題庫由考生整理，內容沒有逐一核對，有疑問以官方為準。108 到 111 年在[題庫總頁](https://cybersecurity-exam.blogspot.com/2025/02/?m=0)，年代較舊，法規和標準可能已經改版。

## 115 年第二次（官方答案）

答案來自官方公告試題。官方沒有附解析，理由是整理時寫的說明。

| 題號 | 題型 | 考點 | 答案 | 為什麼 | 講義 |
| --- | --- | --- | --- | --- | --- |
| 1 | 單選 | 威脅情資怎樣才有用 | B | 自動整合進防火牆與端點防護；存檔或做報告擋不了攻擊 | [2](02-law-and-iso27001.md) |
| 2 | 單選 | 衡量身分鑑別被繞過的改善 | D | 看 MFA 部署覆蓋率；訓練時數、攔截數量和這個風險沒有直接關係 | [1](01-access-control-zero-trust.md) |
| 3 | 單選 | 上雲前先確認什麼 | C | 共同責任模型；證書不能免責，全面禁止上雲太極端 | [5](05-supply-chain-cloud-crypto.md) |
| 4 | 複選 | 供應鏈風險管理 | A、C、D | 合約責任、SBOM、外部攻擊面監測；大廠也不能免審 | [5](05-supply-chain-cloud-crypto.md) |
| 5 | 單選 | 導入生成式 AI 的步驟（情境） | B | 先識別資產、弱點、威脅並評估衝擊，再選控制 | [4](04-ai-security.md) |
| 6 | 單選 | 雲端責任怎麼落實（情境） | C | 寫進合約，並要求業者提供組態與稽核報告 | [5](05-supply-chain-cloud-crypto.md) |
| 7 | 單選 | 舊交易資料拿去訓練 AI（情境） | D | 超出原目的就要去識別化或重新取得同意 | [2](02-law-and-iso27001.md) |
| 8 | 複選 | 供應鏈勒索軟體的優先措施（情境） | A、B、C | 情資、資料防護、供應商變更管理；全面禁止遠端維護不切實際 | [5](05-supply-chain-cloud-crypto.md) |
| 9 | 單選 | 人資系統的存取控制 | A | 權限跟著職務走，用 RBAC | [1](01-access-control-zero-trust.md) |
| 10 | 單選 | 雲端管理員權限 | A | 申請核准後給臨時權限，用完收回 | [1](01-access-control-zero-trust.md) |
| 11 | 單選 | 敏感資料加網路准入（情境） | C | ABAC 搭配 NAC，依多種條件動態判斷 | [1](01-access-control-zero-trust.md) |
| 12 | 複選 | 面對國家級駭客 | C、D | 整合高品質情資，演練破壞性攻擊的復原；伺服器改名沒有用 | [6](06-monitoring-incident-response.md) |
| 13 | 單選 | 防止維運人員濫用權限（情境） | D | 執行、審查、核准由不同人負責 | [1](01-access-control-zero-trust.md) |
| 14 | 單選 | 最無法展現多層防護（情境） | A | 演練提升應變能力，但不是一層防線 | [6](06-monitoring-incident-response.md) |
| 15 | 單選 | NAC 的描述找錯的（情境） | B | NAC 不負責應用程式功能權限，也不負責加解密 | [1](01-access-control-zero-trust.md) |
| 16 | 複選 | 動態權限與金鑰管理（情境） | A、C | 多屬性授權；TLS 1.3 加 HSM；私鑰不能複製到多台 | [1](01-access-control-zero-trust.md) |
| 17 | 單選 | 零信任的動態最小權限 | D | ABAC 加即時風險評分；固定權限都不對 | [1](01-access-control-zero-trust.md) |
| 18 | 單選 | 改 ID 就看到別人資料 | B | BOLA，要比對請求者和資料擁有者 | [8](../defense/08-web-api-vulnerabilities.md) |
| 19 | 單選 | 訓練資料投毒 | B | 發生在訓練階段，要從資料來源與供應商管起 | [4](04-ai-security.md) |
| 20 | 複選 | 無密碼登入的方向 | A、C | FIDO2 與 Passkey；簡訊 OTP 會被攔截 | [1](01-access-control-zero-trust.md) |
| 21 | 單選 | SAST 為什麼抓不到，找錯的（情境） | C | SAST 本來就不在執行期運作 | [5](05-supply-chain-cloud-crypto.md) |
| 22 | 單選 | 建置前擋下惡意套件（情境） | A | 私有套件庫加隔離區與觀察期 | [5](05-supply-chain-cloud-crypto.md) |
| 23 | 單選 | 執行期異常對外連線（情境） | D | 白名單式網路政策，預設拒絕對外 | [5](05-supply-chain-cloud-crypto.md) |
| 24 | 複選 | 依 SLSA 保護建置（情境） | A、B、D | 隔離建置、簽章溯源、腳本版控 | [5](05-supply-chain-cloud-crypto.md) |
| 25 | 單選 | 邊緣運算最獨特的風險 | C | 節點分散，缺乏實體保護 | [5](05-supply-chain-cloud-crypto.md) |
| 26 | 單選 | SaaS 客戶的責任 | A | 身分存取和資料分級永遠是客戶的 | [5](05-supply-chain-cloud-crypto.md) |
| 27 | 單選 | AI 產生不安全的程式碼 | B | 視為供應鏈風險，在 CI/CD 加安全測試 | [4](04-ai-security.md) |
| 28 | 複選 | NIST RMF 的持續監控 | A、B、D | 持續查組態、定期審報告、自動告警；測一次不算 | [3](03-risk-and-continuity.md) |
| 29 | 單選 | 威脅、弱點、風險的關係（情境） | A | 威脅利用弱點造成損害，才是風險 | [3](03-risk-and-continuity.md) |
| 30 | 單選 | 風險等級由什麼組成（情境） | A | 可能性加衝擊程度 | [3](03-risk-and-continuity.md) |
| 31 | 單選 | 年度預期損失計算（情境） | B | 2,000 萬 × 30% × 0.5 = 300 萬 | [3](03-risk-and-continuity.md) |
| 32 | 複選 | 四種風險處理（情境） | A、B | 取消導入是避免；控制後剩下的是殘餘風險；保險是移轉 | [3](03-risk-and-continuity.md) |
| 33 | 單選 | 資安人力不足 | C | MDR 同時補人力和監控 | [6](06-monitoring-incident-response.md) |
| 34 | 單選 | 舊系統不能換 | D | 網路微分段是最好的補償性控制 | [3](03-risk-and-continuity.md) |
| 35 | 單選 | SBOM 強化哪個階段 | B | 識別，快速定位受影響的資產 | [5](05-supply-chain-cloud-crypto.md) |
| 36 | 複選 | 特權帳號的長期改善 | A、B、C | 最小權限、行為分析、全程側錄；共用帳號無法追責 | [1](01-access-control-zero-trust.md) |
| 37 | 單選 | 用線上 LLM，找不適切的（情境） | A | 不能把個資直接送到線上 API | [4](04-ai-security.md) |
| 38 | 單選 | 地端 LLM，找不適切的（情境） | D | 編譯成執行檔仍可能被逆向 | [4](04-ai-security.md) |
| 39 | 單選 | 多語言或編碼繞過，找不適當的（情境） | D | 網路防火牆擋不了提示詞攻擊 | [4](04-ai-security.md) |
| 40 | 複選 | 系統提示詞洩漏（情境） | A、C | 可能含機密；沒直接印出來也能被推測 | [4](04-ai-security.md) |

## 115 年第一次（推定答案）

官網已經沒有這一次的試題，公開題庫也沒有附答案。下面是依觀念推定的，**不是官方答案**；資訊不足的題目標「不推定」。

| 題號 | 題型 | 考點 | 答案 | 為什麼 | 講義 |
| --- | --- | --- | --- | --- | --- |
| 1 | 單選 | 哪個事件不必發重大訊息 | C | 備份供應商故障，資料沒遺失也沒外洩 | [2](02-law-and-iso27001.md) |
| 2 | 單選 | 個資法與 ISMS | B | 要在法定時限內處理；有證書也不能免責 | [2](02-law-and-iso27001.md) |
| 3 | 單選 | 後量子密碼的過渡 | C | 傳統加後量子混合；RSA 加長不能解決 | [5](05-supply-chain-cloud-crypto.md) |
| 4 | 複選 | 要發重大訊息的事件 | A、C、D | 排定的維護停機不是資安事件 | [2](02-law-and-iso27001.md) |
| 5 | 複選 | ISO 27001 驗證範圍 | 不推定 | 範圍由組織自訂，要看題幹條件 | [2](02-law-and-iso27001.md) |
| 6 | 單選 | 適用性聲明內容 | 不推定 | 公開頁面缺選項；重點是選用與排除都要有理由 | [2](02-law-and-iso27001.md) |
| 7 | 單選 | 委外客製化系統的檢測責任 | 不推定 | 要看題幹的委託關係；對照施行細則第 7 條 | [2](02-law-and-iso27001.md) |
| 8 | 單選 | 適任性查核找錯的 | B | 是受懲戒或記過以上，不是警告以上 | [2](02-law-and-iso27001.md) |
| 9 | 單選 | 生物辨識找錯的 | C | 本人被拒絕是第一類錯誤，不是第二類 | [1](01-access-control-zero-trust.md) |
| 10 | 單選 | 多層防護原則 | B | 縱深防禦 | [6](06-monitoring-incident-response.md) |
| 11 | 單選 | 跨部門臨時專案 | C | 建立有到期日的臨時角色 | [1](01-access-control-zero-trust.md) |
| 12 | 複選 | 供應鏈攻擊後的控制 | A、B、D | 微分段、移除本機管理員、EDR；不能全開對外連線 | [6](06-monitoring-incident-response.md) |
| 13 | 單選 | 客服權限過大 | B | 客服只能申請，主管核准後才生效 | [1](01-access-control-zero-trust.md) |
| 14 | 單選 | ZTNA 的授權邏輯 | C | 身分、設備、情境一起判斷 | [1](01-access-control-zero-trust.md) |
| 15 | 單選 | ABAC 的環境屬性 | B | 時間與地點 | [1](01-access-control-zero-trust.md) |
| 16 | 複選 | IGA 的核心功能 | A、D；B 有爭議 | 權限審查、到職到離職管理；B 的角色探勘描述不清楚 | [1](01-access-control-zero-trust.md) |
| 17 | 單選 | 零信任五大支柱找錯的 | D | 稽核不是支柱 | [1](01-access-control-zero-trust.md) |
| 18 | 單選 | 工廠網路架構 | 不推定 | 需要附圖 | [10](../defense/10-ot-ics-security.md) |
| 19 | 單選 | 讓 SBOM 發揮作用 | B | 用 VEX 過濾用不到的漏洞 | [5](05-supply-chain-cloud-crypto.md) |
| 20 | 複選 | 降低勒索軟體損失 | B、C；D 有爭議 | 訓練、弱掃；一份線上備份不夠；保險屬於移轉 | [3](03-risk-and-continuity.md) |
| 21 | 單選 | 是不是同一次攻擊（情境） | A | 用 XDR 關聯端點與網路 | [6](06-monitoring-incident-response.md) |
| 22 | 單選 | 夜間安排找錯的（情境） | C | 不能全部留到上班處理 | [6](06-monitoring-incident-response.md) |
| 23 | 單選 | 最沒有效益的做法（情境） | B | 人工逐一看日誌太慢 | [6](06-monitoring-incident-response.md) |
| 24 | 複選 | 夜間即時降低風險（情境） | B、C | XDR 加 MDR；隔離端點並保留紀錄 | [6](06-monitoring-incident-response.md) |
| 25 | 單選 | 治理成熟度有幾級 | D | 0 到 5，共 6 級 | [2](02-law-and-iso27001.md) |
| 26 | 單選 | 風險分析找錯的 | C | 時間與波動性也要考慮 | [3](03-risk-and-continuity.md) |
| 27 | 單選 | 快速找到有漏洞的元件 | B | 建立並維護 SBOM | [5](05-supply-chain-cloud-crypto.md) |
| 28 | 複選 | 落實威脅情資 | B、C、D | 訂閱、分析關聯、調整防禦；只看自己的日誌不夠 | [2](02-law-and-iso27001.md) |
| 29 | 單選 | 深偽詐騙的最後防線 | B | 用第二管道確認 | [4](04-ai-security.md) |
| 30 | 單選 | 最沒有鑑別效果 | B | 來源白名單只是存取條件 | [1](01-access-control-zero-trust.md) |
| 31 | 單選 | AI 對風險機率的影響 | C | 攻擊成本降低，機率要調高 | [4](04-ai-security.md) |
| 32 | 複選 | 防深偽詐騙的策略 | A、B、C | 演練、雙人核准、偵測工具；全面禁用視訊不切實際 | [4](04-ai-security.md) |
| 33 | 單選 | 風險處理的正確描述 | B | 處理過程要持續監督審查 | [3](03-risk-and-continuity.md) |
| 34 | 單選 | 供電風險找不適切的 | B | 保險不能避免停電 | [3](03-risk-and-continuity.md) |
| 35 | 單選 | 用 AI 寫程式的風險降低 | A | 地端或私有雲，資料不落地 | [4](04-ai-security.md) |
| 36 | 複選 | OWASP LLM 找錯的 | B、C | 間接注入包含外部來源；不能共用 token | [4](04-ai-security.md) |
| 37 | 單選 | 防止 IT 威脅進到 OT | A | 建立工業 DMZ，終止直接連線 | [10](../defense/10-ot-ics-security.md) |
| 38 | 單選 | IT 與 OT 的優先順序 | A | IT 重機密性，OT 重人員安全與可用性 | [10](../defense/10-ot-ics-security.md) |
| 39 | 單選 | 老舊 PLC 的虛擬修補 | B | 工控入侵防禦設備 | [10](../defense/10-ot-ics-security.md) |
| 40 | 複選 | OT 可視性 | A、C | 鏡像埠與 TAP 都是被動方式 | [10](../defense/10-ot-ics-security.md) |
