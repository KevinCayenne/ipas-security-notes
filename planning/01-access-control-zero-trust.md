# 講義 1：存取控制與零信任

[← 回目錄](../README.md)

> 整理日期：2026-12-26

115 年兩次規劃實務共 80 題，用得上這一章的有 18 題，是比例最高的主題。讀完要能做到：看一段公司情境，判斷缺的是鑑別、授權還是權限管理，再挑出最適合的做法。

| 考點 | 115 年第一次 | 115 年第二次 |
| --- | --- | --- |
| 身分鑑別 | 第 9、30 題 | 第 2、20 題 |
| 授權模型 | 第 15 題 | 第 9、11 題 |
| 權限管理 | 第 11、13、16 題 | 第 10、13、36 題 |
| 網路准入與 [ZTNA](../glossary.md#t-ztna) | 第 14 題 | 第 15 題 |
| 零信任 | 第 17 題 | 第 17 題 |
| 加密與金鑰 | 無 | 第 16 題 |

## 本章名詞

不用先背，讀到不懂的縮寫再回來查。內文第一次出現時可以點連結到[名詞總表](../glossary.md)。

| 名詞 | 全名與中文 | 白話說明 | 參考 |
| --- | --- | --- | --- |
| **NIST** | National Institute of Standards and Technology<br>美國國家標準與技術研究院 | 美國的標準機構，考題很常引用它的文件，編號多半是 SP 800 開頭 | [NIST](https://www.nist.gov/) |
| **FIDO2** | Fast IDentity Online 2<br>無密碼登入標準 | 像網站版的 SSH key：每個網站一對公私鑰，網站只存公鑰 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/entra/identity/authentication/concept-authentication-passwordless) |
| **WebAuthn** | Web Authentication<br>網頁鑑別標準 | FIDO2 的一部分，管瀏覽器和網站之間怎麼溝通 | [W3C](https://www.w3.org/TR/webauthn-3/) |
| **CTAP2** | Client to Authenticator Protocol 2<br>用戶端與鑑別器協定 | FIDO2 的另一部分，管瀏覽器和安全金鑰之間怎麼溝通 | [FIDO 規格](https://fidoalliance.org/specifications/) |
| **Passkey** | Passkey<br>通行密鑰 | 把 FIDO2 私鑰放在手機或電腦，用指紋、臉部或 PIN 解鎖來登入 | [FIDO 聯盟](https://fidoalliance.org/passkeys/) |
| **MFA** | Multi-Factor Authentication<br>多因子鑑別 | 用兩種以上「不同類」的方法證明身分，例如密碼加手機 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/multi_factor_authentication) |
| **OTP** | One-Time Password<br>一次性密碼 | 只能用一次的驗證碼，例如簡訊驗證碼 | [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) |
| **PIN** | Personal Identification Number<br>個人識別碼 | 一組短數字，屬於「你知道的」 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/personal_identification_number) |
| **AAL2** | Authenticator Assurance Level<br>鑑別保證等級 | NIST 把登入強度分成 AAL1、2、3，3 最高 | [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) |
| **FRR** | False Rejection Rate<br>錯誤拒絕率 | 本人被擋在門外的比例 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/false_reject_rate) |
| **FAR** | False Acceptance Rate<br>錯誤接受率 | 外人被放進來的比例 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/false_accept_rate) |
| **CER** | Crossover Error Rate<br>交叉錯誤率 | FRR 和 FAR 相等的點，越低代表越準；也叫 EER | [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html) |
| **DAC** | Discretionary Access Control<br>自主式存取控制 | 檔案主人自己決定給誰看 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/discretionary_access_control) |
| **MAC** | Mandatory Access Control<br>強制式存取控制 | 系統依機密等級決定，主人也不能改；注意它和網卡的 MAC 位址只是同縮寫 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/mandatory_access_control) |
| **RBAC** | Role-Based Access Control<br>角色型存取控制 | 權限給「職務」，人換職務權限就跟著換 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/role_based_access_control) |
| **ABAC** | Attribute-Based Access Control<br>屬性型存取控制 | 依當下的條件判斷，例如時間、地點、裝置 | [NIST SP 800-162](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) |
| **SoD** | Separation of Duties<br>職務區隔 | 一件事拆給不同人做，避免一個人就能舞弊；考題也寫 SOD | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/separation_of_duty) |
| **IAM** | Identity and Access Management<br>身分與存取管理 | 管理誰能登入、能用什麼 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/identity_and_access_management) |
| **PAM** | Privileged Access Management<br>特權存取管理 | 專門管理系統管理員這類高權限帳號 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/privileged_access_management) |
| **IGA** | Identity Governance and Administration<br>身分治理與管理 | 定期檢查大家的權限合不合理，從到職管到離職 | [NIST 身分管理專頁](https://www.nist.gov/identity-and-access-management) |
| **JIT** | Just-in-Time<br>即時授權 | 要用的時候才給權限，用完自動收回 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/just_in_time) |
| **NAC** | Network Access Control<br>網路准入控制 | 設備要接上公司網路前，先檢查身分和健康狀況 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/network_access_control) |
| **802.1X** | IEEE 802.1X<br>埠型網路存取控制 | 插上網路線或連 Wi-Fi 時要先通過身分驗證的標準 | [IEEE](https://1.ieee802.org/security/802-1x/) |
| **RADIUS** | Remote Authentication Dial-In User Service<br>遠端鑑別服務 | 集中負責判斷帳號能不能連網的伺服器協定 | [RFC 2865](https://www.rfc-editor.org/rfc/rfc2865) |
| **VLAN** | Virtual Local Area Network<br>虛擬區域網路 | 在同一台交換器上切出互不相通的網段 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/virtual_local_area_network) |
| **VPN** | Virtual Private Network<br>虛擬私人網路 | 從外面用加密通道連回公司內網 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/virtual_private_network) |
| **ZTNA** | Zero Trust Network Access<br>零信任網路存取 | 每次都檢查身分和設備，只開通到那一個應用程式 | [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) |
| **PDP** | Policy Decision Point<br>政策決策點 | 決定放不放行的大腦，由 PE 和 PA 組成 | [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) |
| **PEP** | Policy Enforcement Point<br>政策執行點 | 真正開門或關門的那一關 | [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) |
| **CISA** | Cybersecurity and Infrastructure Security Agency<br>美國網路安全暨基礎設施安全局 | 美國政府的資安機關，發布零信任成熟度模型和漏洞清單；和稽核證照 CISA 只是同縮寫 | [CISA](https://www.cisa.gov/) |
| **TPM** | Trusted Platform Module<br>信賴平台模組 | 主機板上保管金鑰的安全晶片 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/trusted_platform_module) |
| **HSM** | Hardware Security Module<br>硬體安全模組 | 專門保管金鑰的設備，金鑰只能在裡面用，拿不出來 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/hardware_security_module_hsm) |
| **TLS** | Transport Layer Security<br>傳輸層安全協定 | HTTPS 背後的加密協定，現在最新是 1.3 | [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) |
| **AES** | Advanced Encryption Standard<br>進階加密標準 | 目前最通用的對稱加密 | [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final) |
| **RSA** | Rivest–Shamir–Adleman<br>RSA 加密 | 老牌的非對稱加密，用三位發明人的姓命名 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/rsa) |
| **ECC** | Elliptic Curve Cryptography<br>橢圓曲線密碼學 | 比 RSA 短的金鑰就能有同樣強度 | [NIST](https://csrc.nist.gov/projects/elliptic-curve-cryptography) |
| **UEBA** | User and Entity Behavior Analytics<br>使用者與實體行為分析 | 先學習平常的習慣，再找出不正常的行為 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/user_and_entity_behavior_analytics) |

## 先分清楚四個步驟

一次登入其實有四個動作，題目常故意把它們混在一起：

1. **識別（Identification）**：你說你是誰。例：輸入帳號 kevin。
2. **鑑別（Authentication）**：證明你真的是他。例：插入安全金鑰。
3. **授權（Authorization）**：決定你能做什麼。例：可以看報表，不能刪除。
4. **可歸責（Accountability）**：事後查得到是誰做的。例：操作紀錄寫著 kevin。

共用帳號最大的問題出在第 4 步：紀錄只看得到帳號，查不到是哪個人。所以選項只要出現「共用帳號」，幾乎都是錯的。

## 身分鑑別

### 三種因素

| 因素 | 意思 | 例子 |
| --- | --- | --- |
| 所知 | 你知道的 | 密碼、[PIN](../glossary.md#t-pin) |
| 所持 | 你擁有的 | 安全金鑰、手機、晶片卡 |
| 所具 | 你本身的特徵 | 指紋、臉部、虹膜 |

多因子鑑別（[MFA](../glossary.md#t-mfa)）要用**兩種不同類**的因素。密碼加安全提問都是「所知」，不算 MFA。

### 哪一種比較強

判斷標準是**能不能擋釣魚**：使用者被騙到假網站時，這個方法會不會照樣把憑證交出去。

| 方法 | 擋得住釣魚嗎 | 要記的重點 |
| --- | --- | --- |
| 密碼 | 不行 | 輸入到假網站就外洩 |
| 電子郵件驗證連結 | 不行 | [NIST](../glossary.md#t-nist) 禁止用電子郵件做帶外鑑別 |
| 簡訊 [OTP](../glossary.md#t-otp) | 不行 | 有 SIM 卡被盜換的風險；NIST 列為受限制的鑑別方式 |
| 驗證器 App 的動態碼 | 不行 | 比簡訊好，但使用者仍可能把碼輸入假網站 |
| [FIDO2](../glossary.md#t-fido2) 安全金鑰 | 可以 | 私鑰不離開金鑰，等級最高 |
| 同步型 [Passkey](../glossary.md#t-passkey) | 可以 | 私鑰會同步到其他裝置，NIST 允許用到 [AAL2](../glossary.md#t-aal2)，不能用在最高的 AAL3 |
| 來源 IP 白名單 | 不是鑑別 | 這是存取條件，不能證明你是誰 |

資料來源：[NIST SP 800-63B-4 鑑別器章節](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)、[同步型鑑別器附錄](https://pages.nist.gov/800-63-4/sp800-63b/syncable)。驗證器 App 與白名單兩列是依同一判準整理的說明。

### FIDO2 為什麼擋得住釣魚

1. **註冊時**，金鑰替這個網站產生一對公私鑰。公鑰交給網站，私鑰留在金鑰裡。
2. **登入時**，網站送來一個隨機挑戰值，金鑰用私鑰簽章後送回去。
3. **瀏覽器會核對網域**。假網站的網域不同，找不到對應的金鑰，簽章就不會發生。

整個過程沒有密碼可以偷，網站被入侵也只外洩公鑰。FIDO2 由兩個規格組成：[WebAuthn](../glossary.md#t-webauthn) 管瀏覽器和網站之間，[CTAP2](../glossary.md#t-ctap2) 管瀏覽器和金鑰之間。

### 生物辨識的兩種誤判

| 誤判 | 白話 | 縮寫 | 類型 |
| --- | --- | --- | --- |
| 錯誤拒絕 | 本人被擋在門外 | [FRR](../glossary.md#t-frr) | 第一類（Type I） |
| 錯誤接受 | 外人被放進來 | [FAR](../glossary.md#t-far) | 第二類（Type II） |

- 第二類比較危險，因為外人進來了。
- 調嚴門檻：FAR 下降，FRR 上升。調鬆則相反。
- 兩條線交叉的點叫 [CER](../glossary.md#t-cer)（或 EER），**越低代表系統越準**。

115 年第一次第 9 題考的就是這個：選項把「本人被誤拒」說成第二類，所以那個選項是錯的。

### 密碼規則有兩套，看清楚題目問誰

| 規則 | NIST SP 800-63B-4 | 我國資通系統防護基準 |
| --- | --- | --- |
| 複雜度 | 不要求混合字元 | 要符合最低複雜度 |
| 定期更換 | 不強制，懷疑外洩才換 | 依效期變更，且不得與前三次相同 |
| 長度 | 單獨使用至少 15 字元；搭配 MFA 至少 8 字元 | 由機關訂定 |
| 登入失敗 | 要限制嘗試次數 | 失敗 5 次，至少鎖定 15 分鐘 |

我國的規定出自《資通安全責任等級分級辦法》附表十（[修正附表](https://www.mlses.mlc.edu.tw/wp-content/uploads/sites/55/2026/01/%E4%BF%AE%E6%AD%A3%E9%99%84%E8%A1%A8.pdf)）。題目寫「依防護基準」就照右欄答，寫「依 NIST」就照左欄答。

## 授權模型

四種模型的差別在於**誰決定權限、依什麼決定**：

| 模型 | 誰決定 | 依據 | 典型例子 | 題目常見字眼 |
| --- | --- | --- | --- | --- |
| [DAC](../glossary.md#t-dac) 自主式 | 資源擁有者 | 擁有者自己設定 | Google 文件分享給同事 | 擁有者自行授權 |
| [MAC](../glossary.md#t-mac) 強制式 | 系統，使用者改不了 | 機密等級標籤 | 軍方公文分密、機密、極機密 | 標籤、機密等級 |
| [RBAC](../glossary.md#t-rbac) 角色型 | 管理者 | 職務角色 | 人資主管可以審核新人資料 | 職務、部門、職級 |
| [ABAC](../glossary.md#t-abac) 屬性型 | 政策引擎即時計算 | 多種屬性的組合 | 上班時間、公司筆電、在台灣才能看 | 動態、裝置狀態、時間、地點 |

### RBAC 和 ABAC 怎麼選

同一份考卷可能兩個都考，答案卻不同：

- **115 年第二次第 9 題**：人資系統由主管審核資料，權限跟著職務走，答案是 RBAC。
- **115 年第二次第 11 題**：敏感資料要依裝置狀態和情境動態判斷，答案是 ABAC 搭配網路准入控制。

判斷方法是問自己：**同一個人、同一個職務，換了裝置或時間，權限要不要跟著變？** 不用變選 RBAC，要變選 ABAC。

RBAC 的缺點是角色爆炸：例外一多，就要不斷新增角色。ABAC 的缺點是政策複雜，設計和除錯都比較難。實務上常混用：先用角色給基本權限，再用屬性做即時限制。

### ABAC 的四類屬性

| 類別 | 例子 |
| --- | --- |
| 主體屬性 | 職稱、部門、受訓紀錄 |
| 資源屬性 | 資料的機密等級、擁有單位 |
| 操作屬性 | 讀取、修改、刪除 |
| 環境屬性 | 存取時間、來源地點、目前威脅等級 |

115 年第一次第 15 題問哪個是環境屬性，答案是時間與地點。記法：**環境屬性跟人無關、跟資料也無關，是當下的狀況。**

### 補充：兩個機密模型

- **Bell-LaPadula** 保護機密性：不能往上讀、不能往下寫。
- **Biba** 保護完整性：不能往下讀、不能往上寫。

這兩個在 115 年的考題沒出現，知道方向相反就夠了。

## 權限管理

### 三個原則

- **最小權限**：只給完成工作需要的權限，不多給。
- **職務區隔（[SoD](../glossary.md#t-sod)）**：一件高風險的事拆給不同人做，申請、核准、執行、審查分開。目的是讓一個人沒辦法獨自舞弊。
- **僅知必要**：就算職級夠高，工作上用不到的資料也不給看。

職務區隔最常考的陷阱是**事後補救**。事後抽查紀錄、簽切結書，都擋不住當下的濫用。正確答案通常是交易**生效之前**就要另一個人核准。

公司太小、真的分不開時，才用補償性控制，例如主管定期審查操作紀錄。

### 特權帳號怎麼管

特權帳號是系統管理員這類權限很大的帳號。管理重點是**平常不要有常駐權限**：

1. 需要時提出申請，說明用途。
2. 核准後給臨時權限，時間到自動收回。這叫即時授權（[JIT](../glossary.md#t-jit)）。
3. 使用期間要通過 MFA，操作全程側錄。
4. 事後審查紀錄，用行為分析（[UEBA](../glossary.md#t-ueba)）找異常。

把根帳號密碼拆成幾段分給不同人保管，是**緊急備援帳號**的做法，不能當作日常管理方式。

### IAM、PAM、IGA 的差別

| 系統 | 回答的問題 | 主要功能 |
| --- | --- | --- |
| [IAM](../glossary.md#t-iam) 身分與存取管理 | 這個人能不能登入、能用什麼 | 單一登入、MFA、一般授權 |
| [PAM](../glossary.md#t-pam) 特權存取管理 | 管理員的高權限怎麼管 | 密碼保險庫、即時授權、操作側錄 |
| [IGA](../glossary.md#t-iga) 身分治理 | 這些權限現在還合理嗎 | 到職到離職的權限流程、定期權限審查、角色探勘、職務區隔檢查 |

看到「員工調單位後，舊權限沒收回」，想到 IGA。看到「管理員權限太大或共用」，想到 PAM。

### 對應的 ISO 27001:2022 控制措施

| 編號 | 名稱 |
| --- | --- |
| 5.3 | 職務區隔 |
| 5.15 | 存取控制 |
| 5.16 | 身分管理 |
| 5.17 | 鑑別資訊 |
| 5.18 | 存取權限 |
| 8.2 | 特殊存取權限 |
| 8.3 | 資訊存取限制 |
| 8.4 | 對原始碼的存取 |
| 8.5 | 安全鑑別 |

記法：第 5 章是組織面的規定，第 8 章是技術面的做法。

### 我國防護基準的要求

- 不分系統等級，都要採最小權限，也都禁止共用帳號。
- 「高」等級的系統要採多因子鑑別，並監控帳號異常使用。
- 閒置帳號要停用，帳號要定期審核。

出處同上節的附表十。各項要求對應哪個等級，以附表原文為準。

## 網路准入：NAC、VPN、ZTNA

三者都在管連線，差別在**放行之後能碰到多大範圍**：

|  | [NAC](../glossary.md#t-nac) | 傳統 [VPN](../glossary.md#t-vpn) | ZTNA |
| --- | --- | --- | --- |
| 用在哪 | 公司內部網路的入口 | 從外面連回公司 | 內外部都適用 |
| 檢查什麼 | 身分、設備是否合規 | 通常只看帳號密碼 | 身分、設備健康、當下情境 |
| 放行後 | 進到指定的網段（[VLAN](../glossary.md#t-vlan)） | 進到內網，常能看到整個網段 | 只連到被允許的那個應用程式 |
| 之後還檢查嗎 | 可以持續監控合規狀態 | 通常不再檢查 | 持續評估，風險升高就切斷 |

### NAC 常考的內容

NAC 常用 [802.1X](../glossary.md#t-802-1x) 協定，有三個角色：

1. **請求者**：想連線的電腦。
2. **鑑別者**：交換器或無線基地台，負責擋在門口。
3. **鑑別伺服器**：通常是 [RADIUS](../glossary.md#t-radius)，負責判斷能不能進。

NAC 能做的是驗證身分、檢查設備合規、依角色分配網段、持續監控。它**不管**應用程式裡面的功能權限，也**不負責**資料加解密。115 年第二次第 15 題考的就是這條界線。

只用 MAC 位址或黑名單來管控設備不可靠，因為 MAC 位址很容易偽造。

### 為什麼 ZTNA 取代 VPN

VPN 的問題是連上之後就被當成自己人。攻擊者偷到一組 VPN 帳號，就能在內網到處移動。ZTNA 每次都看身分、設備和情境，而且只開一條通往特定應用程式的路，其他系統完全看不到。

選項如果只寫「驗證帳密」、「檢查來源 IP」或「加強防火牆」，都還是舊的邊界思維。

## 零信任架構

零信任的核心是**不因為你在公司網路裡面就信任你**。每次存取都要重新判斷，而且只給這一次需要的權限。標準文件是 [NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-207.pdf)。

### 核心元件

```mermaid
flowchart TB
  U["使用者與設備"] -->|"1 提出請求"| PEP["PEP 政策執行點"]
  PEP -->|"4 放行後才連得到"| R["應用程式與資料"]
  PEP -->|"2 詢問"| PDP
  D["參考資料<br/>身分、設備健康、威脅情資、紀錄"] --> PDP
  subgraph PDP["PDP 政策決策點"]
    PE["PE 政策引擎"] -->|"准或不准"| PA["PA 政策管理員"]
  end
  PDP -->|"3 開通或切斷"| PEP
```

圖的讀法：使用者的請求先被 [PEP](../glossary.md#t-pep) 攔下，PEP 去問 [PDP](../glossary.md#t-pdp)；PE 依參考資料做決定，PA 把決定變成指令，叫 PEP 開通或切斷。

| 元件 | 一句話 | 比喻成大樓 |
| --- | --- | --- |
| PE 政策引擎 | 決定准或不准 | 判斷要不要放人的保全主管 |
| PA 政策管理員 | 把決定變成指令 | 用對講機下指令的人 |
| PEP 政策執行點 | 實際開門或關門 | 門口的閘門 |
| PDP 政策決策點 | PE 加 PA 的合稱 | 整個保全室 |

最容易混的是 PE 和 PA：**PE 動腦，PA 動口，PEP 動手。**

### 七項原則

1. 所有資料、服務、設備都算資源。
2. 不管從哪裡連，通訊都要保護；在內網也不加分。
3. 每次連線單獨授權，能用 A 不代表能用 B。
4. 准不准由動態政策決定，看身分、設備狀態、行為和環境。
5. 持續監控所有設備的安全狀態，沒有任何設備預設可信。
6. 鑑別和授權是動態的，每次存取前都要嚴格執行。
7. 盡量收集資訊，用來改善安全政策。

### 三種做法

- **強化身分治理**：以身分為中心訂政策。
- **微分段**：用閘道或防火牆把資源切成小塊，各自保護，減少橫向移動。
- **軟體定義邊界（SDP）**：由控制器動態建立連線路徑，沒有授權就看不到資源。

### 信任演算法怎麼算

| 分法 | 選項 | 差別 |
| --- | --- | --- |
| 怎麼判斷 | 條件式 | 所有條件都符合才放行 |
| 怎麼判斷 | 分數式 | 加權算出分數，過門檻才放行；分數不夠也可以降權，例如只准讀 |
| 看多少 | 單次式 | 只看這一次請求，快但容易漏 |
| 看多少 | 情境式 | 參考過去的行為，較能抓到帳號被盜 |

### 零信任也有弱點

- PE 或 PA 被入侵或設錯，整套就失守，所以它們的設定變更要記錄和稽核。
- PEP 或 PDP 停擺，大家都連不上，所以要有備援。
- 帳號被偷，攻擊者仍能碰到該帳號有權限的資源；情境式演算法有助於發現異常。

## 成熟度模型與台灣的零信任

### CISA 零信任成熟度模型 2.0

這是美國 [CISA](../glossary.md#t-cisa) 在 2023 年 4 月發布的模型，用來衡量零信任做到什麼程度。考題問過哪一個不是五大支柱，答案是「稽核」。

**五大支柱**：身分、設備、網路、應用程式與工作負載、資料。

**三個貫穿能力**：可視性與分析、自動化與協作、治理。這三個橫跨所有支柱，常被拿來當錯誤選項，混進五大支柱裡。

| 階段 | 特徵 |
| --- | --- |
| 傳統 | 手動設定、政策固定、各支柱各做各的 |
| 初始 | 部分開始自動化，支柱之間開始整合 |
| 進階 | 大多自動化並集中管理，依風險調整權限 |
| 最佳 | 全面自動化、即時授權、政策動態調整、持續監控 |

資料來源：[CISA](https://www.cisa.gov/zero-trust-maturity-model)、[Microsoft Learn 整理](https://learn.microsoft.com/en-us/security/zero-trust/cisa-zero-trust-maturity-model-intro)。

### 台灣政府零信任架構

我國參考 NIST SP 800-207，分成三個核心機制，依序導入：

| 機制 | 做法 |
| --- | --- |
| 1. 身分鑑別 | 無密碼雙因子，例如 FIDO2 |
| 2. 設備鑑別 | 用 [TPM](../glossary.md#t-tpm) 或代理程式產生金鑰與憑證，並持續檢查設備健康 |
| 3. 信任推斷 | 綜合身分、設備、IP、登入時間算出信任分數，過門檻才放行 |

元件名稱和 NIST 不同，但可以對應：**存取閘道等於 PEP，決策引擎等於 PDP**。

設備健康看四項：作業系統更新、防毒更新、應用軟體更新、組態合規。

資料來源：[資安院政府零信任架構說明](https://download.nics.nat.gov.tw/UploadFile/zerotrust/%e6%94%bf%e5%ba%9c%e9%9b%b6%e4%bf%a1%e4%bb%bb%e6%9e%b6%e6%a7%8b%e8%aa%aa%e6%98%8e_V2.0_1120616.pdf)（112 年 6 月版）。

### 怎麼衡量做得好不好

指標要對準想解決的風險。115 年第二次第 2 題的風險是身分鑑別被繞過，所以答案是 MFA 的部署覆蓋率，不是教育訓練時數或攔截數量。

## 加密與金鑰管理

這一塊在 115 年第二次第 16 題和動態授權合在一起考，要記住四句話：

1. **私鑰不能複製、不能分發。** 看到把私鑰裝到每台終端的選項，直接刪掉。
2. **私鑰放在 [HSM](../glossary.md#t-hsm)。** 硬體安全模組讓私鑰在裡面運算，拿不出來。
3. **大量資料用對稱金鑰加密。** 非對稱加密很慢，只用來驗證身分和協商金鑰。
4. **[TLS](../glossary.md#t-tls) 1.3 每次連線都用臨時金鑰交換。** 就算以後私鑰外洩，過去錄下來的流量也解不開，這叫前向保密。

| 比較 | 對稱式 | 非對稱式 |
| --- | --- | --- |
| 金鑰 | 加解密用同一把 | 公鑰和私鑰一對 |
| 速度 | 快 | 慢 |
| 用途 | 加密資料本身 | 簽章、鑑別、協商金鑰 |
| 例子 | [AES](../glossary.md#t-aes)、ChaCha20 | [RSA](../glossary.md#t-rsa)、[ECC](../glossary.md#t-ecc) |

常見的錯誤敘述是「雙方各用自己的公鑰加解密傳輸資料」。實際上是先用非對稱式協商出一把對稱金鑰，後面的資料都用那把對稱金鑰加密。

密碼學的完整內容會放在後面的章節。

## 真題對照

建議先自己做題，再回來對這張表。115 年第二次是官方公布的答案；官方沒有附解析，理由是整理時寫的說明。

### 115 年第二次（官方答案）

| 題號 | 考點 | 答案 | 關鍵理由 |
| --- | --- | --- | --- |
| 2 | 零信任成效指標 | D | 風險是鑑別被繞過，所以看 MFA 覆蓋率 |
| 9 | 人資系統的存取控制 | A | 權限跟著職務走，用 RBAC |
| 10 | 雲端管理員權限 | A | 申請核准後給臨時權限，用完收回 |
| 11 | 敏感資料與網路准入 | C | ABAC 加 NAC，可以動態判斷 |
| 13 | 防止維運人員濫用 | D | 執行、審查、核准由不同角色負責 |
| 15 | NAC 敘述找錯的 | B | NAC 不管應用程式功能和資料加解密 |
| 16 | 動態權限與金鑰（複選） | A、C | 多屬性動態授權；TLS 1.3 搭配 HSM |
| 17 | 動態最小權限 | D | ABAC 加即時風險評分，其他選項都是固定權限 |
| 20 | 無密碼登入（複選） | A、C | FIDO2 和同步型 Passkey；簡訊 OTP 擋不住釣魚 |
| 36 | 特權帳號長期改善（複選） | A、B、C | 按需授權、行為分析、全程側錄；共用帳號一定錯 |

### 115 年第一次（推定答案）

官網已經沒有這一次的試題，線上題庫也沒列答案，以下是依觀念推定的。

| 題號 | 考點 | 推定答案 | 關鍵理由 |
| --- | --- | --- | --- |
| 9 | 生物辨識找錯的 | C | 本人被誤拒是第一類錯誤，不是第二類 |
| 11 | 跨部門臨時專案 | C | 建立有到期日的臨時角色 |
| 13 | 客服權限太大 | B | 客服只能申請，主管核准後才生效 |
| 14 | ZTNA 的判斷邏輯 | C | 看身分、設備、情境，只開應用層連線 |
| 15 | ABAC 環境屬性 | B | 時間與來源地點 |
| 16 | IGA 核心功能（複選） | A、D 確定，B 有爭議 | 權限審查、到職到離職流程；B 講角色探勘但描述怪怪的 |
| 17 | CISA 五大支柱找錯的 | D | 稽核不是支柱 |
| 30 | 最沒有鑑別效果 | B | 來源白名單只是存取條件 |

### 看到這些字，先想到這個

| 題目出現 | 先想到 |
| --- | --- |
| 共用帳號 | 選項幾乎一定錯 |
| 永久管理員、固定權限 | 違反最小權限 |
| 事後抽查、切結書 | 不算職務區隔 |
| 申請、核准、到期收回 | 即時授權，通常是正解 |
| 裝置狀態、情境、即時風險 | ABAC 或零信任，通常是正解 |
| 只看 IP、MAC 位址、白名單 | 容易偽造，通常是錯的 |

## 學習資源

有空只看一份的話，看 iThome 的 ZTA 101 第二章和第三章。下表依建議順序排列：

| 順序 | 資源 | 語言 | 看什麼 |
| --- | --- | --- | --- |
| 1 | iThome ZTA 101：[第二章](https://www.ithome.com.tw/tech/152242)、[第三章](https://www.ithome.com.tw/tech/152384) | 中文 | 七項原則、PE、PA、PEP 和信任演算法；[共七章](https://www.ithome.com.tw/zerotrust/zta101)，其他章有空再看 |
| 2 | [資安院政府零信任架構說明](https://download.nics.nat.gov.tw/UploadFile/zerotrust/%e6%94%bf%e5%ba%9c%e9%9b%b6%e4%bf%a1%e4%bb%bb%e6%9e%b6%e6%a7%8b%e8%aa%aa%e6%98%8e_V2.0_1120616.pdf) | 中文 | 簡報式，很快看完；台灣的三個核心機制 |
| 3 | [政府零信任推動現況](https://www.ithome.com.tw/news/163079) | 中文 | 2024 年 iThome 報導，補充信任推斷和鑑別等級 |
| 4 | Microsoft Learn：[安全性與合規性概念](https://learn.microsoft.com/zh-tw/training/modules/describe-security-concepts-methodologies/)、[身分識別概念](https://learn.microsoft.com/zh-tw/training/modules/describe-identity-principles-concepts/) | 中文（機器翻譯） | 共同責任、零信任、驗證與授權入門 |
| 5 | Professor Messer 免費影片（見下表） | 英文 | Security+ 課程，適合通勤時看 |
| 6 | [NIST SP 800-207 原文](https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-207.pdf) | 英文 | 不用整份讀，有疑問再查 2.1 節和第 3 章 |

### Professor Messer 影片

| 影片 | 長度 | 對應講義 |
| --- | --- | --- |
| [Authentication, Authorization, and Accounting](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/authentication-authorization-and-accounting-sy0-701/) | 9:03 | 先分清楚四個步驟 |
| [Zero Trust](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/zero-trust-sy0-701/) | 10:04 | 零信任架構 |
| [Identity and Access Management](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/identity-and-access-management-sy0-701/) | 12:46 | 權限管理 |
| [Access Controls](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/access-controls-sy0-701/) | 7:49 | 授權模型 |
| [Multifactor Authentication](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/multifactor-authentication-sy0-701/) | 4:29 | 身分鑑別 |
| [Port Security](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/port-security-sy0-701/) | 3:50 | NAC 與 802.1X |

全部約 48 分鐘。

譯名提醒：iThome 把 PA 譯成「政策管理者」、PEP 譯成「政策落實點」，和這份講義用的中文不同，認英文縮寫就不會混淆。
