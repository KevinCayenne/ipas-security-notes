# 講義 7：網路、系統防護與安全維運

[← 回目錄](../README.md)

> 整理日期：2026-12-26

讀完要能做到：看到埠號知道是什麼服務；看到攻擊描述知道在哪一層、該用什麼設備擋；看到一堆漏洞，排得出修補順序。

## 本章名詞

不用先背，讀到不懂的縮寫再回來查。內文第一次出現時可以點連結到[名詞總表](../glossary.md)。

| 名詞 | 全名與中文 | 白話說明 | 參考 |
| --- | --- | --- | --- |
| **MFA** | Multi-Factor Authentication<br>多因子鑑別 | 用兩種以上「不同類」的方法證明身分，例如密碼加手機 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/multi_factor_authentication) |
| **802.1X** | IEEE 802.1X<br>埠型網路存取控制 | 插上網路線或連 Wi-Fi 時要先通過身分驗證的標準 | [IEEE](https://1.ieee802.org/security/802-1x/) |
| **RADIUS** | Remote Authentication Dial-In User Service<br>遠端鑑別服務 | 集中負責判斷帳號能不能連網的伺服器協定 | [RFC 2865](https://www.rfc-editor.org/rfc/rfc2865) |
| **VLAN** | Virtual Local Area Network<br>虛擬區域網路 | 在同一台交換器上切出互不相通的網段 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/virtual_local_area_network) |
| **CISA** | Cybersecurity and Infrastructure Security Agency<br>美國網路安全暨基礎設施安全局 | 美國政府的資安機關，發布零信任成熟度模型和漏洞清單；和稽核證照 CISA 只是同縮寫 | [CISA](https://www.cisa.gov/) |
| **TLS** | Transport Layer Security<br>傳輸層安全協定 | HTTPS 背後的加密協定，現在最新是 1.3 | [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) |
| **DLP** | Data Loss Prevention<br>資料外洩防護 | 看內容，擋下機密資料被傳出去 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/data_loss_prevention) |
| **DDoS** | Distributed Denial of Service<br>分散式阻斷服務攻擊 | 用很多台機器同時灌爆你的網站 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/distributed_denial_of_service) |
| **WAF** | Web Application Firewall<br>網頁應用防火牆 | 看懂 HTTP 內容，擋 SQL 注入和 XSS | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/web_application_firewall) |
| **IDS** | Intrusion Detection System<br>入侵偵測系統 | 發現攻擊會告警，但不會擋 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/intrusion_detection_system) |
| **IPS** | Intrusion Prevention System<br>入侵防禦系統 | 發現攻擊會直接擋下 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/intrusion_prevention_system) |
| **DMZ** | Demilitarized Zone<br>非軍事區、隔離區 | 放對外服務的緩衝網段 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/demilitarized_zone) |
| **CDN** | Content Delivery Network<br>內容傳遞網路 | 把內容放在各地的節點，也能分散攻擊流量 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/content_delivery_networks) |
| **SMB** | Server Message Block<br>伺服器訊息區塊協定 | Windows 檔案分享用的協定，走 445 埠 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/windows-server/storage/file-server/file-server-smb-overview) |
| **RDP** | Remote Desktop Protocol<br>遠端桌面協定 | 遠端操作 Windows 畫面，走 3389 埠 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/windows/win32/termserv/remote-desktop-protocol) |
| **SPF** | Sender Policy Framework<br>寄件者政策框架 | 公告哪些 IP 可以替這個網域寄信 | [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208) |
| **DKIM** | DomainKeys Identified Mail<br>網域金鑰識別郵件 | 在信上簽章，證明內容沒被改 | [RFC 6376](https://www.rfc-editor.org/rfc/rfc6376) |
| **DMARC** | Domain-based Message Authentication, Reporting and Conformance<br>網域郵件鑑別政策 | 規定 SPF、DKIM 沒過的信要怎麼處理 | [dmarc.org](https://dmarc.org/) |
| **CVE** | Common Vulnerabilities and Exposures<br>通用漏洞揭露編號 | 每個公開漏洞的身分證字號 | [CVE](https://www.cve.org/) |
| **CWE** | Common Weakness Enumeration<br>通用弱點列舉 | 弱點的分類，例如 CWE-89 是 SQL 注入 | [CWE](https://cwe.mitre.org/) |
| **CVSS** | Common Vulnerability Scoring System<br>通用漏洞評分系統 | 漏洞嚴重度，0 到 10 分 | [FIRST](https://www.first.org/cvss/) |
| **EPSS** | Exploit Prediction Scoring System<br>漏洞利用預測評分 | 未來 30 天內被拿來攻擊的機率 | [FIRST](https://www.first.org/epss/) |
| **KEV** | Known Exploited Vulnerabilities<br>已知被利用漏洞清單 | 已經有人拿來攻擊的漏洞，要先修 | [CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| **GCB** | Government Configuration Baseline<br>政府組態基準 | 我國政府電腦的統一安全設定 | [資安院](https://www.nics.nat.gov.tw/core_business/cybersecurity_defense/GCB/) |
| **LAPS** | Local Administrator Password Solution<br>本機管理員密碼解決方案 | 讓每台 Windows 的管理員密碼都不同並自動更換 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/windows-server/identity/laps/laps-overview) |
| **XSS** | Cross-Site Scripting<br>跨站腳本攻擊 | 讓別人的瀏覽器執行攻擊者的 JavaScript | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) |
| **Kerberos** | Kerberos<br>票證式鑑別協定 | 登入後拿一張「票」，之後用票換服務，不必一直輸入密碼 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/windows-server/security/kerberos/kerberos-authentication-overview) |

## 網路七層與對應的攻擊

| 層 | 名稱 | 協定例子 | 常見攻擊 | 防護 |
| --- | --- | --- | --- | --- |
| 7 | 應用層 | HTTP、DNS、SMTP | SQL 注入、HTTP 洪水、釣魚 | [WAF](../glossary.md#t-waf)、郵件閘道 |
| 6、5 | 表現層、會談層 | [TLS](../glossary.md#t-tls)、會談管理 | 降級攻擊、會談劫持 | TLS 1.2 以上、安全的 Cookie |
| 4 | 傳輸層 | TCP、UDP | SYN 洪水、埠掃描 | 防火牆、SYN Cookie |
| 3 | 網路層 | IP、ICMP | IP 偽造、ICMP 洪水 | 路由過濾、[IPS](../glossary.md#t-ips) |
| 2 | 資料連結層 | 乙太網路、ARP | ARP 欺騙、MAC 洪水、[VLAN](../glossary.md#t-vlan) 跳躍 | 動態 ARP 檢查、[802.1X](../glossary.md#t-802-1x) |
| 1 | 實體層 | 網路線、無線電 | 竊聽、剪線 | 門禁、管線保護 |

判斷技巧：先看攻擊動到哪一層的東西。ARP 欺騙只在**同一個區域網路**有效，所以它不可能拿來繞過遠端網站的 WAF。

## 必背埠號

| 埠 | 服務 | 要注意什麼 |
| --- | --- | --- |
| 20、21 | FTP | 明文傳輸，改用 SFTP（22）或 FTPS |
| 22 | SSH | 用金鑰登入，不開放 root 直接登入 |
| 23 | Telnet | 明文，應停用 |
| 25 | SMTP | 伺服器之間寄信 |
| 53 | DNS | 查詢用 UDP，區域傳送用 TCP；可能被拿來偷傳資料 |
| 67、68 | DHCP | 偽冒 DHCP 伺服器 |
| 80、443 | HTTP、HTTPS | |
| 88 | [Kerberos](../glossary.md#t-kerberos) | 網域鑑別 |
| 110、143 | POP3、IMAP | 加密版是 995、993 |
| 123 | NTP | 校時，曾被用來放大 [DDoS](../glossary.md#t-ddos) |
| 135 | RPC | Windows 遠端程序呼叫 |
| 137–139、**445** | NetBIOS、**[SMB](../glossary.md#t-smb)** | 檔案分享，**橫向移動和勒索軟體最愛** |
| 161、162 | SNMP | v3 才有加密和鑑別 |
| 389、636 | LDAP、LDAPS | 目錄查詢 |
| 514 | Syslog | 日誌傳送，預設明文 |
| 587 | 郵件提交 | 使用者寄信用 |
| 1433、3306、5432 | SQL Server、MySQL、PostgreSQL | 不該對外開放 |
| 1812、1813 | [RADIUS](../glossary.md#t-radius) | 鑑別、計費 |
| **3389** | [RDP](../glossary.md#t-rdp) | 遠端桌面，**不可直接對外** |
| 5985、5986 | WinRM | Windows 遠端管理 |

工控埠號在[講義 10](10-ot-ics-security.md#工控協定與埠號)。

## 邊界與分段

### 防火牆的種類

| 類型 | 看什麼 |
| --- | --- |
| 封包過濾 | 來源、目的 IP 和埠 |
| 狀態檢測 | 加上連線狀態，知道這是不是回應封包 |
| 次世代防火牆（NGFW） | 加上應用程式、使用者身分、入侵防禦 |
| 網頁應用防火牆（WAF） | HTTP 內容，擋 SQL 注入、[XSS](../glossary.md#t-xss) |

規則原則：**預設拒絕，只開需要的**。規則由上往下比對，寬鬆的規則放太前面，後面的就失效。

### IDS 和 IPS

| | [IDS](../glossary.md#t-ids) 入侵偵測 | IPS 入侵防禦 |
| --- | --- | --- |
| 位置 | 旁邊聽（鏡像） | 串在線路中間 |
| 動作 | 告警 | **直接擋** |
| 風險 | 擋不住 | 誤判會擋到正常流量 |

偵測方式：**特徵比對**準確但抓不到新攻擊；**異常偵測**能抓到新攻擊但誤報多。

### 分段

- **[DMZ](../glossary.md#t-dmz)**：對外服務放在外網和內網中間，被攻破也進不了內網。
- **VLAN**：在同一台交換器切出不同網段。它是邏輯切割，**單靠它不足以擋橫向移動**。
- **微分段**：細到每台主機或每個服務，依**身分**控制，預設拒絕。這是降低橫向移動最有效的做法。

## 阻斷服務攻擊

| 類型 | 例子 | 消耗什麼 | 防護 |
| --- | --- | --- | --- |
| 流量型（3、4 層） | UDP 洪水、DNS 或 NTP 放大 | 頻寬 | 上游清洗、[CDN](../glossary.md#t-cdn) |
| 協定型（4 層） | SYN 洪水 | 連線表 | SYN Cookie、防火牆 |
| 應用型（7 層） | HTTP 洪水、Slowloris | CPU、資料庫、連線數 | WAF、速率限制、人機驗證、CDN 快取 |

- **放大攻擊**：偽造受害者的 IP 去問公開伺服器，讓大量回應打到受害者。
- **Slowloris**：用很少的流量，慢慢送不完整的請求，把連線占滿。
- 7 層的 HTTP 洪水看起來像正常瀏覽，**封鎖 UDP 沒有用**。

## 郵件安全

### 三個 DNS 紀錄

| 機制 | 檢查什麼 | 白話 |
| --- | --- | --- |
| [SPF](../glossary.md#t-spf) | 寄信的 **IP** 是不是網域授權的 | 這台伺服器可以替這家公司寄信嗎 |
| [DKIM](../glossary.md#t-dkim) | 信件的**簽章** | 內容和寄件網域有沒有被改 |
| [DMARC](../glossary.md#t-dmarc) | SPF、DKIM 是否通過，**且和寄件人網域一致** | 沒過要怎麼辦：放行、隔離、拒收 |

- DMARC 的政策有 `none`（只觀察）、`quarantine`（隔離）、`reject`（拒收）。只設 `none` 等於沒擋。
- 信件沒有 DKIM 簽章，不代表一定是惡意，要**進一步驗證來源**，不是直接信任，也不是直接刪掉。
- 三者都擋不了「長得很像的網域」，例如把 l 換成 1。那個網域是攻擊者自己的，它的 SPF 和 DKIM 都會通過。

### 看信件標頭

- `Received` 由下往上看，最下面最接近寄件端。
- 攻擊者可以偽造自己經過的那幾行，所以只相信**自己信任的伺服器**加上去的那幾行。
- 出現內網 IP，代表真正的來源可能被隱藏了，不能直接當成寄件者。

### 檢查可疑連結

可以查網域註冊時間、和官網比對、丟到網址檢測服務。**不能**用公司電腦直接點開，也不能只看網域結尾（例如 .com.tw）就判定安全。多個引擎標記為惡意時，應該封鎖並通知同仁。

## 系統強化

- 移除不需要的服務、帳號和軟體，關閉不用的埠。
- 改掉預設密碼，限制管理介面的來源。
- 套用安全基準：我國政府用 **[GCB](../glossary.md#t-gcb)（政府組態基準）**，民間常用 **CIS Benchmarks**。
- 持續比對有沒有偏離基準。
- 每台電腦的本機管理員密碼要不同，用 **[LAPS](../glossary.md#t-laps)** 自動輪替。否則一台被破，全部都破。
- 應用程式白名單只允許核准的程式執行，比黑名單可靠。

## 弱點與修補管理

### 名詞先分開

| 縮寫 | 是什麼 | 例子 |
| --- | --- | --- |
| [CVE](../glossary.md#t-cve) | 某個漏洞的**編號** | CVE-2021-44228 |
| [CWE](../glossary.md#t-cwe) | 弱點的**種類** | CWE-89 SQL 注入 |
| [CVSS](../glossary.md#t-cvss) | **嚴重度**分數，0 到 10 | 9.8 |
| [EPSS](../glossary.md#t-epss) | 未來 30 天**被利用的機率** | 0.94 |
| [KEV](../glossary.md#t-kev) | [CISA](../glossary.md#t-cisa) 整理的**已經被利用**漏洞清單 | 在清單上就要先修 |

### CVSS 怎麼看

| 分數 | 等級 |
| --- | --- |
| 0.1–3.9 | 低 |
| 4.0–6.9 | 中 |
| 7.0–8.9 | 高 |
| 9.0–10.0 | 重大 |

- **基本分數**看漏洞本身，不會因為你的環境改變。
- 4.0 版的四組指標：基本、威脅、環境、補充。
- 向量例子：`AV:N` 是可以從網路攻擊，`PR:N` 是不需要權限，`UI:N` 是不需要使用者動作。三個都是 N 就很危險。

### 修補順序

**不要只看 CVSS。** 依序問：

1. 是不是**已經被利用**（KEV）？
2. 能不能**從外面打到**？
3. 這台系統有多重要？
4. 分數和被利用的機率多高？

對外開放、已有人攻擊的 7.5 分，要比內網隔離、沒人利用的 9.8 分先修。先修數量最多的，或先修低風險的，都不對。

### 還沒有修補程式怎麼辦

**虛擬修補**：在 WAF 或 IPS 加規則，先擋下攻擊特徵。它是暫時措施，正式修補出來還是要裝。其他緩解：關閉有問題的功能、限制來源、加強監控。放著不管或整批換廠牌，都不是合理的第一步。

### 修補流程

盤點 → 評估 → **測試環境先測** → 安排時間 → 備份 → 部署 → 驗證 → 記錄。直接裝到正式環境，或沒有回復計畫，都是錯的。

## 廠商與採購

- 採購合約就要寫明**安全更新的責任、期限和支援終止日**，不能等出事才談。
- 廠商維護帳號不要給長期權限。即使已經有 [MFA](../glossary.md#t-mfa)，帳號還是可能被盜，所以要改成**需要時才開、用完收回**，並限制來源和側錄。

## 資料外洩防護

現代 [DLP](../glossary.md#t-dlp) 的核心是**看內容和情境**：誰、把什麼等級的資料、傳到哪裡、用什麼方式。全面禁用 USB 和雲端只是一種粗糙的規則，會逼員工找漏洞。

| 位置 | 監控什麼 |
| --- | --- |
| 端點 | USB、列印、複製貼上 |
| 網路 | 郵件、網頁上傳 |
| 雲端 | 公開分享、外部協作 |

## 無線網路

| 項目 | 重點 |
| --- | --- |
| WEP、WPA | 已被破解，不可用 |
| WPA2 | 個人版怕離線猜密碼 |
| WPA3 | 用 SAE 交握，擋離線猜測 |
| 企業版 | 802.1X 加 RADIUS，每人用自己的帳號 |
| 雙胞胎基地台 | 架一個同名的假 Wi-Fi 騙人連上，要**在附近**才做得到 |

## 真題對照

| 梯次 | 題號 | 考點 | 答案 | 理由 |
| --- | --- | --- | --- | --- |
| 115-2 | 10 | 還沒有修補程式 | A（官方） | 用 WAF 或 IPS 虛擬修補 |
| 115-2 | 12 | 採購契約的安全維運 | B（官方） | 把更新責任寫進維護契約 |
| 115-2 | 13 | 廠商維護帳號被盜 | A（官方） | 改用動態權限；MFA 已經有了 |
| 115-2 | 15 | 7 層 HTTP 洪水（複選） | A、C、D（官方） | 封鎖 UDP 無效 |
| 115-1 | 5 | 標頭出現內網 IP | B（推定） | 真實來源可能被隱藏 |
| 115-1 | 6 | 沒有 DKIM 簽章 | B（推定） | 進一步驗證 |
| 115-1 | 7 | 網址被標記為惡意 | A（推定） | 封鎖並通知 |
| 115-1 | 8 | 驗證網址安全（複選） | A、B、C（推定） | 不能只看網域結尾 |
| 115-1 | 10 | 降低橫向移動 | B（推定） | 依身分的動態群組，預設拒絕 |
| 115-1 | 13 | DLP 的核心 | B（推定） | 內容加情境 |
| 115-1 | 22 | 降低勒索軟體衝擊 | D（推定） | 離線備份 |
| 115-1 | 23 | 修補順序 | C（推定） | 對外可利用的高風險先修 |

第 12 題的另一個選項「把產品生命週期納入採購」看起來也合理，做題時要回到題幹，看它缺的是哪一塊。

## 考前再看一次

- 445 是 SMB，3389 是 RDP，兩個都不能對外開。
- SPF 看 IP，DKIM 看簽章，DMARC 決定怎麼處理。
- 修補先看有沒有被利用、能不能從外面打到。
- 虛擬修補是暫時的。
- IDS 只告警，IPS 會擋。

## 學習資源

- [CISA 已知被利用漏洞清單（KEV）](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)：看幾筆就知道什麼叫「已被利用」。
- [FIRST 的 CVSS 4.0](https://www.first.org/cvss/v4.0/)：有線上計算機，自己點一次最快懂。
- [dmarc.org](https://dmarc.org/)：SPF、DKIM、DMARC 的關係圖。
