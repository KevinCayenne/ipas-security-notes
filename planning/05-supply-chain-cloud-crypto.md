# 講義 5：供應鏈、雲端與密碼學

[← 回目錄](../README.md)

> 整理日期：2026-12-26

讀完要能做到：分清楚軟體物料清單、漏洞說明、建置溯源各解決什麼問題；看到雲端服務類型，知道哪些事是你的責任；看到加密情境，選對演算法和金鑰管理方式。

## 本章名詞

不用先背，讀到不懂的縮寫再回來查。內文第一次出現時可以點連結到[名詞總表](../glossary.md)。

| 名詞 | 全名與中文 | 白話說明 | 參考 |
| --- | --- | --- | --- |
| **RBAC** | Role-Based Access Control<br>角色型存取控制 | 權限給「職務」，人換職務權限就跟著換 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/role_based_access_control) |
| **HSM** | Hardware Security Module<br>硬體安全模組 | 專門保管金鑰的設備，金鑰只能在裡面用，拿不出來 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/hardware_security_module_hsm) |
| **TLS** | Transport Layer Security<br>傳輸層安全協定 | HTTPS 背後的加密協定，現在最新是 1.3 | [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446) |
| **AES** | Advanced Encryption Standard<br>進階加密標準 | 目前最通用的對稱加密 | [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final) |
| **RSA** | Rivest–Shamir–Adleman<br>RSA 加密 | 老牌的非對稱加密，用三位發明人的姓命名 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/rsa) |
| **ECC** | Elliptic Curve Cryptography<br>橢圓曲線密碼學 | 比 RSA 短的金鑰就能有同樣強度 | [NIST](https://csrc.nist.gov/projects/elliptic-curve-cryptography) |
| **SBOM** | Software Bill of Materials<br>軟體物料清單 | 軟體的成分表：用了哪些元件和版本 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/software_bill_of_materials) |
| **VEX** | Vulnerability Exploitability eXchange<br>漏洞可利用性交換 | 說明某個漏洞對這個產品到底有沒有影響 | [CISA SBOM](https://www.cisa.gov/sbom) |
| **SLSA** | Supply-chain Levels for Software Artifacts<br>軟體製品供應鏈等級 | 念 salsa，評估軟體的「產線」可不可信 | [SLSA](https://slsa.dev/) |
| **SCA** | Software Composition Analysis<br>軟體組成分析 | 掃描用到的第三方套件有沒有漏洞 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/software_composition_analysis) |
| **CI/CD** | Continuous Integration / Continuous Delivery<br>持續整合與持續交付 | 程式碼提交後自動測試、打包、部署的流程 | [NIST SP 800-204D](https://csrc.nist.gov/pubs/sp/800/204/d/final) |
| **EASM** | External Attack Surface Management<br>外部攻擊面管理 | 從外面看，盤點公司有哪些東西暴露在網路上 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/azure/external-attack-surface-management/overview) |
| **SOC 2** | System and Organization Controls 2<br>服務組織控制報告 | 會計師出具的報告，說明雲端業者的控制有沒有落實；和監控中心 SOC 不同 | [AICPA](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services) |
| **IaaS** | Infrastructure as a Service<br>基礎設施即服務 | 租虛擬主機，例如 AWS EC2，作業系統自己管 | [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final) |
| **PaaS** | Platform as a Service<br>平台即服務 | 只管放程式，主機不用管，例如 Heroku | [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final) |
| **SaaS** | Software as a Service<br>軟體即服務 | 直接用現成軟體，例如 Gmail | [NIST SP 800-145](https://csrc.nist.gov/pubs/sp/800/145/final) |
| **CSPM** | Cloud Security Posture Management<br>雲端安全態勢管理 | 自動檢查雲端設定有沒有開錯 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/azure/defender-for-cloud/concept-cloud-security-posture-management) |
| **CWPP** | Cloud Workload Protection Platform<br>雲端工作負載保護平台 | 保護正在跑的主機和容器 | [Microsoft 中文說明](https://learn.microsoft.com/zh-tw/azure/defender-for-cloud/defender-for-cloud-introduction) |
| **CASB** | Cloud Access Security Broker<br>雲端存取安全代理 | 站在員工和雲端服務中間，管控上傳下載 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/cloud_access_security_broker) |
| **PKI** | Public Key Infrastructure<br>公開金鑰基礎建設 | 發憑證、驗憑證、撤銷憑證的整套制度 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/public_key_infrastructure) |
| **HMAC** | Hash-based Message Authentication Code<br>雜湊訊息鑑別碼 | 用共用密鑰算出來的防竄改碼 | [FIPS 198-1](https://csrc.nist.gov/pubs/fips/198-1/final) |
| **ML-KEM** | Module-Lattice-Based Key-Encapsulation Mechanism<br>後量子金鑰封裝 | 量子電腦也難破解的金鑰協商標準 | [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) |
| **SAST** | Static Application Security Testing<br>靜態應用程式安全測試 | 不執行程式，直接讀原始碼找問題 | [OWASP](https://community.owasp.org/Source_Code_Analysis_Tools) |

## 第一部分：供應鏈安全

### 供應鏈攻擊是什麼

攻擊者不直接打你，而是打**你信任的上游**：開源套件、更新伺服器、建置系統、維護廠商、映像檔。你照正常流程更新，就把惡意程式裝進來了。

| 手法 | 白話 |
| --- | --- |
| 惡意套件 | 正常套件的維護者帳號被盜，發布有毒的新版本 |
| 拼字搶註（typosquatting） | 套件名稱故意差一個字母，等人打錯 |
| 相依混淆（dependency confusion） | 在公開庫註冊和公司內部套件同名、版本更高的套件 |
| 建置系統入侵 | 程式碼沒問題，但打包時被塞東西 |
| 基底映像檔污染 | 容器用的底層映像檔有後門 |
| 廠商遠端維護帳號 | 廠商被駭，攻擊者用他的帳號連進來 |

### SBOM、VEX、SLSA 各做什麼

| 工具 | 像什麼 | 回答的問題 |
| --- | --- | --- |
| 軟體物料清單（[SBOM](../glossary.md#t-sbom)） | 食品成分表 | 這套軟體**用了哪些元件和版本** |
| 漏洞可利用性交換（[VEX](../glossary.md#t-vex)） | 「成分表有花生，但這款沒加」的說明 | 這個漏洞**對我們有沒有影響** |
| 軟體組成分析（[SCA](../glossary.md#t-sca)） | 掃描成分的機器 | 元件**有沒有已知漏洞或授權問題** |
| [SLSA](../glossary.md#t-slsa) | 工廠的品管等級 | 這個檔案**真的是從那份原始碼、用那條產線做出來的嗎** |
| 簽章與溯源（provenance） | 出廠證明 | **誰、何時、怎麼**建置的，有沒有被改過 |

重點：

- SBOM 的價值在**識別**：出現新漏洞時，馬上知道哪些系統用到，縮短曝險時間。它**不會**自動修補，也不能把責任轉給開源社群。
- 兩種主流格式：**SPDX** 和 **CycloneDX**。
- SBOM 要機器可讀、隨版本更新、和漏洞庫比對。交一份紙本就沒有意義。
- VEX 的四種狀態：不受影響、受影響、已修正、調查中。它可以過濾掉「有漏洞但用不到」的雜訊。

### SLSA 建置等級

| 等級 | 要求 |
| --- | --- |
| L0 | 沒有保證 |
| L1 | 有溯源資料，知道怎麼建置的 |
| L2 | 在代管平台上建置，溯源資料**有簽章** |
| L3 | 建置環境**隔離、用完即丟**，簽章金鑰不給建置步驟碰到 |

115 年第二次第 24 題的正確選項就是這些特徵：短暫隔離的建置環境、簽章的溯源、建置腳本納入版本控制。開放所有人改建置設定，當然不對。

### 從開發到執行的防線

| 階段 | 做法 | 擋什麼 |
| --- | --- | --- |
| 引入套件前 | 私有套件庫，加上**隔離區和觀察期** | 剛發布的惡意版本 |
| 寫程式時 | 鎖定版本、驗證雜湊值 | 版本被偷換 |
| 提交時 | 掃描機密、[SAST](../glossary.md#t-sast)、SCA | 金鑰外洩、已知漏洞 |
| 建置時 | 隔離環境、簽章、溯源 | 產線被動手腳 |
| 部署時 | 只准部署**有簽章**的映像檔 | 來路不明的映像檔 |
| 執行時 | 白名單對外連線，**預設拒絕** | 惡意套件連回攻擊者 |

SAST 看的是**你自己寫的程式碼模式**，通常看不出第三方套件裡的惡意行為，也看不到執行時才下載的東西。所以執行階段還是需要網路限制和行為偵測。

### 供應商管理

有效的做法：合約寫明資安責任、稽核權、事件通報時限；要求 SBOM；用外部攻擊面管理（[EASM](../glossary.md#t-easm)）看供應商暴露在外的弱點；定期看 [SOC 2](../glossary.md#t-soc-2) 或 ISO 27001 報告。

無效的做法：因為是大廠就免審查；拿了證書就不再檢查；一刀切禁止所有遠端維護。

## 第二部分：雲端安全

### 共同責任模型

租房子來想：[IaaS](../glossary.md#t-iaas) 像租空地自己蓋，[PaaS](../glossary.md#t-paas) 像租毛胚屋，[SaaS](../glossary.md#t-saas) 像住飯店。

| 項目 | 地端 | IaaS | PaaS | SaaS |
| --- | --- | --- | --- | --- |
| **資料、資料分類** | 你 | 你 | 你 | **你** |
| **身分與存取權限** | 你 | 你 | 你 | **你** |
| 應用程式 | 你 | 你 | 你 | 業者 |
| 作業系統修補 | 你 | **你** | 業者 | 業者 |
| 虛擬化、實體主機、機房 | 你 | 業者 | 業者 | 業者 |

- 不管哪一種，**資料和帳號權限永遠是你的責任**。
- IaaS 的作業系統要自己修補，這最常考。
- 業者有證書，不代表你的設定是安全的。大部分雲端外洩來自**客戶設定錯誤**，例如儲存空間設成公開。
- 責任邊界要寫進合約，並要求業者提供組態和稽核報告。

### 雲端資安工具

| 縮寫 | 全名 | 管什麼 | 題目關鍵字 |
| --- | --- | --- | --- |
| [CSPM](../glossary.md#t-cspm) | 雲端安全態勢管理 | **設定**有沒有錯 | 自動檢查、修正錯誤配置 |
| [CWPP](../glossary.md#t-cwpp) | 雲端工作負載保護 | 主機、容器、函式**執行時** | 惡意行為、漏洞 |
| CIEM | 雲端權限管理 | 權限有沒有給太多 | 過度授權 |
| CNAPP | 雲原生應用保護平台 | 把上面幾個整合 | 從程式碼到雲端 |
| [CASB](../glossary.md#t-casb) | 雲端存取安全代理 | 使用者和 SaaS 之間 | 影子 IT、上傳機密檔 |
| SSPM | SaaS 安全態勢管理 | SaaS 的設定 | 外部分享太開放 |

### 容器安全

| 層 | 風險 | 做法 |
| --- | --- | --- |
| 映像檔 | 漏洞、藏機密、來源不明 | 掃描、簽章、用精簡映像檔、不寫入金鑰 |
| 倉庫 | 被換成惡意映像檔 | 存取控制、只收簽章過的 |
| 編排（Kubernetes） | 權限過大、控制台外露 | [RBAC](../glossary.md#t-rbac)、網路政策、密鑰管理 |
| 執行期 | 逃逸、挖礦、對外連線 | 非 root、唯讀檔案系統、行為偵測 |

容器被入侵時，正確的恢復方式是：保存證據、終止受感染的實例、從**乾淨映像檔**經由 [CI/CD](../glossary.md#t-ci-cd) 重新部署。進去容器裡手動清除不可靠，因為容器本來就該用完即丟。

### 邊緣運算

邊緣節點放在門市、工廠、路邊，**最獨特的風險是分散而且缺乏實體保護**，可能被人拆走或動手腳。頻寬是效能問題，隱私風險到處都有，都不是最獨特的。對策：硬體信任根、安全開機、磁碟加密、裝置憑證、遠端撤銷。

## 第三部分：密碼學

### 四種工具，四種目的

| 工具 | 保護什麼 | 例子 | 記法 |
| --- | --- | --- | --- |
| 對稱加密 | 機密性 | [AES](../glossary.md#t-aes)、ChaCha20 | 同一把鑰匙，快 |
| 非對稱加密 | 協商金鑰、鑑別 | [RSA](../glossary.md#t-rsa)、[ECC](../glossary.md#t-ecc) | 公鑰、私鑰一對，慢 |
| 雜湊 | 完整性 | SHA-256、SHA-3 | 單向，沒有金鑰，不能還原 |
| 數位簽章 | 來源、完整性、**不可否認** | RSA-PSS、ECDSA、Ed25519 | 用自己的**私鑰簽**，別人用公鑰驗 |

- 加密給別人看：用**對方的公鑰**。
- 簽章證明是我：用**自己的私鑰**。
- 訊息鑑別碼（[HMAC](../glossary.md#t-hmac)）能證明內容沒被改、對方有同一把金鑰，但**不能**做到不可否認，因為雙方都有同一把。

Base64 是**編碼**，不是加密，任何人都能還原。

### 該避開的舊東西

| 淘汰 | 改用 |
| --- | --- |
| DES、3DES、RC4 | AES-128 以上 |
| MD5、SHA-1 | SHA-256 以上 |
| ECB 模式 | GCM 這類能同時驗證完整性的模式 |
| [TLS](../glossary.md#t-tls) 1.0、1.1 | TLS 1.2 以上，優先 1.3 |
| 直接用 SHA-256 存密碼 | Argon2id、bcrypt、scrypt、PBKDF2，並加鹽 |

- **加鹽（salt）**：每個人的密碼加上不同的隨機值，擋掉彩虹表。鹽不必保密。
- 存密碼要用**故意算很慢**的演算法，讓暴力破解變貴。
- ECB 模式會讓一樣的明文變成一樣的密文，看得出圖案。

### TLS 1.3 和前向保密

TLS 1.3 每次連線都用臨時金鑰協商。就算伺服器私鑰以後外洩，之前錄下來的流量也解不開，這叫**前向保密**。它也移除了舊的不安全演算法。

### 憑證與公開金鑰基礎建設（PKI）

- **憑證**：第三方背書「這把公鑰屬於這個網域」。
- **憑證機構（CA）**：發憑證的人。根 CA 通常離線保管。
- **撤銷**：用 CRL 清單或 OCSP 線上查詢，確認憑證有沒有作廢。
- 有鎖頭圖示只代表**連線加密**，不代表網站是好人。釣魚網站也能申請憑證。

### 金鑰管理

加密做得好不好，看的是金鑰怎麼管：

1. 產生：用夠好的亂數。
2. 保存：放硬體安全模組（[HSM](../glossary.md#t-hsm)）或雲端金鑰服務，**不和密文放一起**。
3. 使用：依用途分開，一把只做一件事。
4. 輪替：定期更換，懷疑外洩就馬上換。
5. 銷毀：確實刪除，並留紀錄。

私鑰不能複製給多台設備或寄給別人。把金鑰寫在程式碼裡，等於公開。

### 後量子密碼

量子電腦成熟後，**RSA 和 ECC 會被破解**。對稱加密和雜湊受影響較小，把長度加倍就好。

攻擊者現在就可以先把加密資料錄下來，等以後再解，稱為**先竊取、後解密**。所以需要長期保密的資料要先行動。

| NIST 標準 | 名稱 | 用途 |
| --- | --- | --- |
| FIPS 203 | [ML-KEM](../glossary.md#t-ml-kem) | 金鑰封裝（協商金鑰） |
| FIPS 204 | ML-DSA | 數位簽章，主力 |
| FIPS 205 | SLH-DSA | 數位簽章，以雜湊為基礎的備案 |

**加密敏捷性**：系統設計成能快速換演算法，不把演算法寫死。過渡期用**混合模式**，傳統加後量子一起用，其中一個被破，另一個還擋得住。把 RSA 加長到 4096 不能解決量子問題。

### 保護資料的其他方法

| 方法 | 白話 | 能還原嗎 |
| --- | --- | --- |
| 遮罩 | 王○明、末四碼 | 顯示的部分不行 |
| 代碼化（tokenization） | 換成沒有意義的代碼，對照表另外保管 | 有對照表就可以 |
| 假名化 | 換成代號，另有資料可以對回來 | 可以，**仍是個資** |
| 匿名化 | 無法再連到個人 | 不行 |

## 真題對照

| 梯次與科目 | 題號 | 考點 | 答案 | 理由 |
| --- | --- | --- | --- | --- |
| 115-2 規劃 | 3 | 上雲的前提 | C（官方） | 先釐清共同責任 |
| 115-2 規劃 | 4 | 供應鏈風險管理（複選） | A、C、D（官方） | 不能因為是大廠就免審 |
| 115-2 規劃 | 6 | 責任寫進合約 | C（官方） | 並要求提供組態和稽核報告 |
| 115-2 規劃 | 8 | 供應鏈勒索的優先措施（複選） | A、B、C（官方） | 全面禁止遠端維護不切實際 |
| 115-2 規劃 | 21 | SAST 的盲點，找錯的 | C（官方） | SAST 不在執行期運作 |
| 115-2 規劃 | 22 | 建置前擋惡意套件 | A（官方） | 私有套件庫加隔離區和觀察期 |
| 115-2 規劃 | 23 | 執行期異常連線 | D（官方） | 白名單，預設拒絕對外 |
| 115-2 規劃 | 24 | SLSA（複選） | A、B、D（官方） | 隔離建置、簽章溯源、腳本版控 |
| 115-2 規劃 | 25 | 邊緣運算的獨特風險 | C（官方） | 分散、缺乏實體保護 |
| 115-2 規劃 | 26 | SaaS 客戶的責任 | A（官方） | 身分與資料 |
| 115-2 規劃 | 35 | SBOM 強化哪個階段 | B（官方） | 識別，快速定位 |
| 115-2 防護 | 5 | 第三方元件沒修補 | D（官方） | 沒盤點是根本原因 |
| 115-2 防護 | 6 | 基底映像檔被污染 | C（官方） | 供應鏈攻擊 |
| 115-2 防護 | 7 | 容器感染後恢復 | B（官方） | 終止實例，用乾淨映像檔重新部署 |
| 115-2 防護 | 8 | 強化容器防護（複選） | B、C、D（官方） | 掃描簽章、出口過濾、零信任 |
| 115-1 規劃 | 3 | 後量子密碼 | C（推定） | 傳統加後量子混合 |
| 115-1 規劃 | 19 | 讓 SBOM 發揮作用 | B（推定） | 用 VEX 過濾不可利用的漏洞 |
| 115-1 規劃 | 27 | 快速找出有漏洞的元件 | B（推定） | 建立並維護 SBOM |
| 115-1 防護 | 14 | 雲端配置錯誤 | A（推定） | CSPM |
| 115-1 防護 | 26 | 軟體供應鏈實務 | B（推定） | SBOM 加 CI/CD 測試 |

## 考前再看一次

- SBOM 是清單，VEX 是說明，SLSA 是產線等級。
- SaaS 也要自己管**資料和帳號**；IaaS 要自己修補作業系統。
- 加密用對方公鑰，簽章用自己私鑰。
- 雜湊不能還原，Base64 不是加密。
- 後量子：混合模式加上加密敏捷性。

## 學習資源

- [SLSA 官方規格](https://slsa.dev/)：看 Build track 的等級表。
- [CISA 的 SBOM 專頁](https://www.cisa.gov/sbom)：SBOM 和 VEX 的入門文件。
- [AWS 共同責任模型](https://aws.amazon.com/compliance/shared-responsibility-model/)：圖很清楚，和考題觀念一致。
- [NIST 後量子密碼專案](https://csrc.nist.gov/projects/post-quantum-cryptography)：三個標準的官方頁面。
