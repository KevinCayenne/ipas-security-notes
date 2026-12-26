# 講義 8：網頁與 API 弱點

[← 回目錄](../README.md)

> 整理日期：2026-12-26。OWASP Top 10 已經換成 2025 版，舊筆記多半還是 2021 版。

這是防護實務出題最多的主題。讀完要能做到：看到一段請求或描述，說出弱點名稱；看到四個修法，挑出**從根本解決**的那個。

## 本章名詞

不用先背，讀到不懂的縮寫再回來查。內文第一次出現時可以點連結到[名詞總表](../glossary.md)。

| 名詞 | 全名與中文 | 白話說明 | 參考 |
| --- | --- | --- | --- |
| **OWASP** | Open Worldwide Application Security Project<br>開放全球應用程式安全計畫 | 非營利組織，最有名的是各種十大風險清單 | [OWASP](https://owasp.org/) |
| **WAF** | Web Application Firewall<br>網頁應用防火牆 | 看懂 HTTP 內容，擋 SQL 注入和 XSS | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/web_application_firewall) |
| **IDOR** | Insecure Direct Object Reference<br>不安全的直接物件參考 | 改網址裡的編號就看到別人的資料 | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) |
| **BOLA** | Broken Object Level Authorization<br>物件層級授權失效 | API 版的 IDOR | [OWASP API](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) |
| **SSRF** | Server-Side Request Forgery<br>伺服器端請求偽造 | 騙伺服器替你去連內部網址 | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html) |
| **CSRF** | Cross-Site Request Forgery<br>跨站請求偽造 | 騙使用者的瀏覽器送出他不知情的請求 | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) |
| **XSS** | Cross-Site Scripting<br>跨站腳本攻擊 | 讓別人的瀏覽器執行攻擊者的 JavaScript | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) |
| **XXE** | XML External Entity<br>XML 外部實體攻擊 | 利用 XML 的功能讀伺服器檔案 | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html) |
| **CSP** | Content Security Policy<br>內容安全政策 | 告訴瀏覽器只准載入哪些來源的腳本 | [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) |
| **CORS** | Cross-Origin Resource Sharing<br>跨來源資源共享 | 允許別的網域讀你的 API，是放寬不是防護 | [MDN 中文說明](https://developer.mozilla.org/zh-TW/docs/Web/HTTP/Guides/CORS) |
| **JWT** | JSON Web Token<br>JSON 網頁權杖 | 登入後拿到的一串憑證，內容任何人都看得到 | [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519) |
| **JNDI** | Java Naming and Directory Interface<br>Java 命名與目錄介面 | Java 查詢外部資源的功能，Log4Shell 就是濫用它 | [CISA Log4j 指引](https://www.cisa.gov/news-events/news/apache-log4j-vulnerability-guidance) |
| **STRIDE** | Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege<br>六種威脅分類 | 微軟提出的威脅建模口訣，六個字母各代表一種威脅 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/azure/security/develop/threat-modeling-tool-threats) |

## 一個原則先記住

**前端做的檢查都不算數。** 使用者可以改瀏覽器送出的任何東西。驗證、授權、過濾都要在**伺服器端**做。選項只要寫「在前端加檢查」，幾乎都是錯的。

## OWASP Top 10：2025 版

| 排名 | 2025 版 | 白話 | 和 2021 版的差別 |
| --- | --- | --- | --- |
| A01 | Broken Access Control 存取控制失效 | 看得到、做得到不該碰的東西 | 仍是第 1；**[SSRF](../glossary.md#t-ssrf) 併進來** |
| A02 | Security Misconfiguration 安全設定錯誤 | 預設密碼、錯誤訊息太詳細 | 從第 5 升到第 2 |
| A03 | Software Supply Chain Failures 軟體供應鏈失效 | 套件、建置流程被動手腳 | 由「過時元件」擴大 |
| A04 | Cryptographic Failures 加密失效 | 沒加密、用舊演算法 | 從第 2 降到第 4 |
| A05 | Injection 注入 | SQL、指令、[XSS](../glossary.md#t-xss) | 從第 3 降到第 5 |
| A06 | Insecure Design 不安全的設計 | 設計時就沒想到 | 從第 4 降到第 6 |
| A07 | Authentication Failures 鑑別失效 | 弱密碼、會談沒過期 | 名稱變短 |
| A08 | Software or Data Integrity Failures 完整性失效 | 沒驗證就相信更新或資料 | 仍是第 8 |
| A09 | Security Logging and Alerting Failures 日誌與告警失效 | 被打了不知道 | 強調告警 |
| A10 | Mishandling of Exceptional Conditions 例外狀況處理不當 | 出錯時反而放行 | **全新** |

來源：[OWASP Top 10:2025](https://owasp.org/Top10/2025/)。

**XSS 屬於注入，SSRF 在 2025 版屬於存取控制失效。** 這兩個歸類最容易考。

## 存取控制失效

### IDOR 和 BOLA

情境：把網址的 `orderId=1001` 改成 `1002`，就看到別人的訂單。

- 網頁上叫 **[IDOR](../glossary.md#t-idor)**（不安全的直接物件參考）。
- API 上叫 **[BOLA](../glossary.md#t-bola)**（物件層級授權失效），是 [OWASP](../glossary.md#t-owasp) API 十大的第 1 名。

**根本修法**：伺服器每次都檢查「這個登入的人，是不是這筆資料的擁有者」。

| 選項 | 評價 |
| --- | --- |
| 伺服器端逐筆檢查擁有權 | 正解 |
| 把編號改成亂數 UUID | 只是比較難猜，**不是**授權 |
| 加上多因子鑑別 | 解決「你是誰」，不是「你能看什麼」 |
| 前端隱藏按鈕 | 沒用 |
| [WAF](../glossary.md#t-waf)、限流 | 只是緩解 |

| 類型 | 意思 |
| --- | --- |
| 水平越權 | 看到**同級**別人的資料 |
| 垂直越權 | 一般使用者用到**管理員**功能（API 稱 BFLA） |
| 大量指派（Mass Assignment） | 請求多塞一個 `"role":"admin"`，伺服器照單全收 |

### 伺服器端請求偽造（SSRF）

情境：網站有「輸入網址抓圖片」的功能，攻擊者輸入內部網址，讓**伺服器自己**去連。

- 可以碰到外面連不到的內網、`127.0.0.1`、掃描內部埠。
- 雲端最危險的是中繼資料服務 `169.254.169.254`，可能拿到雲端憑證。
- 不只 http，還可能用 `file://`、`gopher://` 等協定。

防護：目的地**白名單**、只准 http 和 https、擋內網位址並在解析 DNS 後再檢查一次、限制伺服器對外連線、雲端啟用 IMDSv2。

SSRF 和 [CSRF](../glossary.md#t-csrf) 差一個字：**SSRF 是騙伺服器，CSRF 是騙使用者的瀏覽器。**

## 注入

### SQL 注入

原因是把使用者輸入直接**串接**進 SQL 指令。

| 類型 | 怎麼拿到資料 |
| --- | --- |
| 錯誤型 | 從錯誤訊息看出內容 |
| 聯合查詢型 | 用 `UNION` 把別的資料表接到結果 |
| 布林盲注 | 畫面只有「有」或「沒有」，一題一題問 |
| 時間盲注 | 畫面完全一樣，看**回應有沒有變慢** |
| 頻外（out-of-band） | 讓資料庫連到攻擊者的伺服器 |

盲注的重點是**沒有直接顯示資料，靠行為推斷**。

**防護有主次**：

1. **參數化查詢**（預備敘述）是根本解法。
2. 資料庫帳號最小權限、關閉詳細錯誤訊息。
3. 輸入驗證、WAF 是輔助。

只限制輸入長度、只用黑名單過濾關鍵字，都擋不住。用 ORM 大多安全，但自己拼字串的原生查詢還是會有洞：

```python
# 有問題：把輸入接進字串
User.objects.raw(f"SELECT * FROM auth_user WHERE username = '{name}'")

# 正確：交給資料庫驅動處理參數
User.objects.raw("SELECT * FROM auth_user WHERE username = %s", [name])
```

測試時要小心：萬用真值條件用在 `UPDATE`、`DELETE` 可能**改掉或刪光整張表**。正式環境測試要有授權，並選影響最小的方法。

### 跨站腳本（XSS）

讓別人的瀏覽器執行攻擊者的 JavaScript。

| 類型 | 腳本在哪裡 |
| --- | --- |
| 儲存型 | 存在資料庫，每個看到的人都中（影響最大） |
| 反射型 | 在網址參數，要騙人點連結 |
| DOM 型 | 前端 JavaScript 自己處理不當，伺服器可能完全沒看到 |

- 偷到會談 Cookie 就能**冒充**那個人。115 年第二次第 2 題問威脅分類，答案是冒充（[STRIDE](../glossary.md#t-stride) 的 Spoofing）。
- 防護：依輸出位置做**編碼**、內容安全政策（[CSP](../glossary.md#t-csp)）、Cookie 加 `HttpOnly`。React、Django 樣板預設會編碼，但 `dangerouslySetInnerHTML` 和 `|safe` 會把保護關掉。

### 其他注入

| 弱點 | 特徵 | 防護 |
| --- | --- | --- |
| 指令注入 | 輸入裡夾帶 shell 的特殊符號，例如分號或直線 | 不呼叫 shell，用參數陣列 |
| [XXE](../glossary.md#t-xxe) 外部實體 | XML 裡有 `<!ENTITY ... SYSTEM "file://...">` | 關閉外部實體 |
| 樣板注入 SSTI | `{{7*7}}` 顯示 49 | 不把輸入當樣板 |
| 路徑穿越 | `../../etc/passwd` | 正規化路徑後比對根目錄 |
| [JNDI](../glossary.md#t-jndi) 注入（Log4Shell） | 日誌出現 `${jndi:ldap://...}` | 升級；來不及時用 WAF 過濾並限制對外連線 |

Log4Shell 走 LDAP 等協定**對外**連線下載惡意內容，所以只封 80 埠沒有用。

## 瀏覽器相關

### 跨站請求偽造（CSRF）

使用者登入銀行後，又開了惡意網頁，網頁偷偷送出轉帳請求，瀏覽器**自動帶上 Cookie**。

防護：CSRF Token、Cookie 設 `SameSite`、重要動作重新驗證。

### Cookie 三個屬性

| 屬性 | 作用 |
| --- | --- |
| `HttpOnly` | JavaScript 讀不到，降低 XSS 偷 Cookie |
| `Secure` | 只走 HTTPS |
| `SameSite` | 跨站請求不帶，降低 CSRF |

### 安全標頭

| 標頭 | 作用 |
| --- | --- |
| Content-Security-Policy | 限制可以載入和執行的來源 |
| Strict-Transport-Security | 強制 HTTPS |
| X-Frame-Options 或 CSP frame-ancestors | 防點擊劫持 |
| X-Content-Type-Options: nosniff | 不讓瀏覽器猜檔案類型 |

[CORS](../glossary.md#t-cors) 是**放寬**同源政策的機制，不是防護。設成允許所有來源又允許帶憑證，就是錯誤設定。

## 鑑別與會談

- **憑證填充**：拿別的網站外洩的帳密來試。防護是 MFA、比對外洩密碼、限制嘗試。
- **密碼噴灑**：用一個常見密碼試**很多帳號**，避開單一帳號鎖定。
- 登入後要**換新的會談 ID**，避免會談固定攻擊。
- 錯誤訊息不要說「帳號不存在」，否則可以拿來猜帳號。

### JWT 常考點

`Authorization: Bearer 標頭.內容.簽章`

- 三段是 **Base64URL 編碼，不是加密**，任何人都能看到內容，所以不能放機密。
- **HS256**：對稱，簽和驗用同一把密鑰。**RS256**：非對稱，私鑰簽、公鑰驗。
- 常見漏洞：接受 `alg: none`、把 RS256 的公鑰拿來當 HS256 的密鑰、密鑰太弱、沒檢查到期時間。
- 伺服器要**寫死**接受的演算法，不能相信 token 自己說的。

## API 十大風險（2023 版）

| 編號 | 名稱 | 白話 |
| --- | --- | --- |
| API1 | Broken Object Level Authorization | 改 ID 看別人資料 |
| API2 | Broken Authentication | 鑑別做不好 |
| API3 | Broken Object Property Level Authorization | 回傳太多欄位，或能改不該改的欄位 |
| API4 | Unrestricted Resource Consumption | 沒限流、沒分頁上限 |
| API5 | Broken Function Level Authorization | 一般人呼叫到管理功能 |
| API6 | Unrestricted Access to Sensitive Business Flows | 機器人搶票、大量註冊 |
| API7 | Server Side Request Forgery | SSRF |
| API8 | Security Misconfiguration | 設定錯誤 |
| API9 | Improper Inventory Management | 舊版 API 忘了關 |
| API10 | Unsafe Consumption of APIs | 太相信第三方 API 的回應 |

來源：[OWASP API Security Top 10](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)。

## 繞過 WAF

WAF 看的是請求內容，所以能繞過它的方法都是**改變內容的樣子**：編碼、大小寫混用、插入註解、拆開關鍵字。換 IP 只能躲掉封鎖名單或限流，改不了內容；ARP 欺騙只在區域網路有效。

結論：WAF 是緩解，**修程式才是根治**。

## 真題對照

| 梯次與科目 | 題號 | 考點 | 答案 | 理由 |
| --- | --- | --- | --- | --- |
| 115-2 防護 | 2 | XSS 偷 Cookie 的威脅分類 | C（官方） | 冒充他人身分 |
| 115-2 防護 | 3 | IDOR 修法 | A（官方） | 伺服器端逐物件檢查 |
| 115-2 防護 | 4 | SSRF（複選） | A、C（官方） | 可掃內網和本機，也能用其他協定 |
| 115-2 防護 | 9 | JNDI 注入但不能升級 | C（官方） | WAF 過濾；封 80 埠無效 |
| 115-2 規劃 | 18 | 改 ID 看別人資料 | B（官方） | BOLA，要比對擁有者 |
| 115-1 防護 | 29 | 盲注的特性 | A（推定） | 靠行為推斷 |
| 115-1 防護 | 33 | 改訂單編號 | C（推定） | 存取控制失效 |
| 115-1 防護 | 34 | 上題的解法 | D，有爭議（推定） | 選項裡沒有伺服器端授權，只剩這個讓編號不易竄改 |
| 115-1 防護 | 35 | 該漏洞不會造成 | C（推定） | 不會讓整個資料庫結構外洩 |
| 115-1 防護 | 36 | [JWT](../glossary.md#t-jwt)（複選） | A、B、C 較確定（推定） | D 要看題幹怎麼描述 alg none |
| 115-1 防護 | 37 | 確認 SQL 注入 | B（推定） | 真值條件 |
| 115-1 防護 | 38 | 測試的錯誤觀念 | A（推定） | 萬用語法可能影響大量資料 |
| 115-1 防護 | 39 | 最不適切的防護 | C（推定） | 限制長度擋不住 |
| 115-1 防護 | 40 | 不可能繞過 WAF（複選） | B、D（推定） | 沒有改變請求內容 |

## 考前再看一次

- 改 ID 看別人資料：IDOR 或 BOLA，解法是伺服器端檢查擁有權。
- SQL 注入：參數化查詢。XSS：輸出編碼。CSRF：Token 加 SameSite。SSRF：目的地白名單。
- JWT 是編碼，不是加密。
- 2025 版：設定錯誤第 2、供應鏈第 3、例外處理第 10。

## 學習資源

- [PortSwigger Web Security Academy](https://portswigger.net/web-security)：免費，有**合法的線上靶場**可以動手做，這一章最推薦。
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)：每種弱點的正確修法。
- [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)：可以裝在自己電腦上練習的有漏洞網站。
