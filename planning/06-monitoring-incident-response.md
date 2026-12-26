# 講義 6：資安監控與事件應變

[← 回目錄](../README.md)

> 整理日期：2026-12-26

讀完要能做到：分清楚各種偵測工具在看什麼；把事件應變的動作排對順序；看到人力不足的情境，選出務實的方案。

## 本章名詞

不用先背，讀到不懂的縮寫再回來查。內文第一次出現時可以點連結到[名詞總表](../glossary.md)。

| 名詞 | 全名與中文 | 白話說明 | 參考 |
| --- | --- | --- | --- |
| **NIST** | National Institute of Standards and Technology<br>美國國家標準與技術研究院 | 美國的標準機構，考題很常引用它的文件，編號多半是 SP 800 開頭 | [NIST](https://www.nist.gov/) |
| **UEBA** | User and Entity Behavior Analytics<br>使用者與實體行為分析 | 先學習平常的習慣，再找出不正常的行為 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/user_and_entity_behavior_analytics) |
| **SOC** | Security Operations Center<br>資安監控中心 | 一群人輪班看告警、處理事件的單位 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/security_operations_center) |
| **EDR** | Endpoint Detection and Response<br>端點偵測與回應 | 裝在電腦上看行為，有問題可以遠端隔離 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/endpoint_detection_and_response) |
| **CSF** | Cybersecurity Framework<br>網路安全框架 | NIST 出的六大功能框架，幫公司盤點資安做到哪裡 | [NIST CSF](https://www.nist.gov/cyberframework) |
| **SIEM** | Security Information and Event Management<br>資安資訊與事件管理 | 把所有系統的日誌收在一起，自動找出可疑的 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/security_information_and_event_management_tool) |
| **SOAR** | Security Orchestration, Automation and Response<br>資安協調、自動化與回應 | 把固定的處理步驟寫成劇本自動跑 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/security_orchestration_automation_and_response) |
| **NDR** | Network Detection and Response<br>網路偵測與回應 | 看網路流量找異常 | [NIST SP 800-94](https://csrc.nist.gov/pubs/sp/800/94/final) |
| **XDR** | Extended Detection and Response<br>延伸偵測與回應 | 把端點、網路、郵件、雲端的線索串成同一個事件 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/extended_detection_and_response) |
| **MDR** | Managed Detection and Response<br>託管偵測與回應 | 花錢請外面的專家 24 小時幫你看 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/managed_detection_and_response) |
| **TTP** | Tactics, Techniques, and Procedures<br>戰術、技術與程序 | 攻擊者的做事方法，比 IP 更難換掉 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/tactics_techniques_and_procedures) |
| **IOC** | Indicator of Compromise<br>入侵指標 | 被入侵的痕跡，例如惡意 IP、檔案雜湊值 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/indicator_of_compromise) |
| **TLP** | Traffic Light Protocol<br>燈號協定 | 用紅黃綠標示情資可以分享給誰 | [FIRST](https://www.first.org/tlp/) |
| **STIX** | Structured Threat Information eXpression<br>結構化威脅資訊表達 | 情資的共同寫法 | [OASIS](https://oasis-open.github.io/cti-documentation/) |
| **TAXII** | Trusted Automated eXchange of Intelligence Information<br>可信自動化情資交換 | 傳送情資的協定 | [OASIS](https://oasis-open.github.io/cti-documentation/) |
| **MTTD** | Mean Time to Detect<br>平均偵測時間 | 平均多久才發現被打 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/mean_time_to_detect) |
| **MTTR** | Mean Time to Respond / Recover<br>平均回應或修復時間 | 發現後平均多久處理好 | [NIST 詞彙表](https://csrc.nist.gov/glossary/term/mean_time_to_recovery) |
| **BAS** | Breach and Attack Simulation<br>入侵與攻擊模擬 | 用工具自動、安全地模擬攻擊，檢查防護有沒有效 | [MITRE ATT&CK](https://attack.mitre.org/) |

## 縱深防禦

縱深防禦是**一層失守，還有下一層**。不是買很多同類產品，而是每一層擋不同的東西。

| 層 | 例子 |
| --- | --- |
| 政策與人員 | 規範、訓練、背景查核 |
| 實體 | 門禁、監視器 |
| 邊界 | 防火牆、WAF、VPN 或零信任存取 |
| 網路 | 分段、入侵偵測 |
| 主機 | 修補、端點防護、強化設定 |
| 應用程式 | 輸入驗證、權限檢查 |
| 資料 | 加密、分級、備份 |

115 年第二次第 14 題問哪個「最無法展現多層防護」，答案是各種**演練**。演練能提高應變能力，但它本身不是一層擋攻擊的防線。

## 偵測工具：各自看什麼

| 工具 | 看哪裡 | 一句話 |
| --- | --- | --- |
| 防毒、EPP | 端點的檔案 | 擋已知的惡意程式 |
| [EDR](../glossary.md#t-edr) 端點偵測與回應 | 端點的**行為** | 程序、登錄檔、連線；可以遠端**隔離**主機 |
| [NDR](../glossary.md#t-ndr) 網路偵測與回應 | 網路流量 | 看橫向移動、異常連線，裝不了代理程式的設備也看得到 |
| [SIEM](../glossary.md#t-siem) 資安事件管理平台 | 所有系統的**日誌** | 收集、關聯、告警；重點在內部日誌，不只是外部情資 |
| [SOAR](../glossary.md#t-soar) 自動化應變 | 流程 | 把固定步驟寫成劇本自動執行 |
| [XDR](../glossary.md#t-xdr) 延伸偵測與回應 | 端點、網路、郵件、雲端 | 把多個來源**關聯成一個事件** |
| [MDR](../glossary.md#t-mdr) 託管偵測與回應 | 服務，不是產品 | **外面的專家**幫你 24 小時監看並處理 |
| [UEBA](../glossary.md#t-ueba) 使用者行為分析 | 人和設備的習慣 | 建立基準，找出不正常 |
| ITDR 身分威脅偵測 | 帳號和目錄服務 | 找帳號被盜、權限被濫用 |

題目常見的選擇：

- 端點和網路的告警要判斷是不是同一次攻擊 → **XDR** 關聯分析。
- 沒有夜班、人手不夠 → **MDR**，加上自動隔離。
- 只買設備沒有人看 → 不能解決問題。
- 半夜告警全部留到早上 → 錯，攻擊者幾小時就能完成加密。

### 警報的四種結果

| | 真的有攻擊 | 沒有攻擊 |
| --- | --- | --- |
| **有告警** | 真陽性 | 偽陽性（誤報） |
| **沒告警** | 偽陰性（**漏報，最危險**） | 真陰性 |

誤報太多會讓人麻痺，所以要持續調校規則。

### 日誌要怎麼存

- 送到**遠端集中**保存，本機日誌會被攻擊者刪掉。
- 用**簽章或雜湊鏈**，事後可以證明沒被改過。
- 所有系統**校時**（NTP），否則時間線拼不起來。
- 分析的人和管理系統的人要分開。
- 我國防護基準要求日誌保存至少 6 個月，保存期限以附表十原文為準。

## 威脅情資

### 四個層次

| 層次 | 給誰看 | 內容 |
| --- | --- | --- |
| 戰略 | 高層 | 趨勢、誰會攻擊我們這一行 |
| 作戰 | 資安主管 | 某個攻擊活動的動機和時間 |
| 戰術 | 防守人員 | 攻擊者的手法（[TTP](../glossary.md#t-ttp)） |
| 技術 | 設備、分析師 | IP、網域、雜湊值（[IOC](../glossary.md#t-ioc)） |

**痛苦金字塔**：雜湊值和 IP 很容易換，擋了對攻擊者沒什麼感覺；擋住他的**手法（TTP）**，他就得重新學，最痛。所以不能只靠黑名單。

情資要發揮價值，得**分析、關聯自己的環境，再自動送進防火牆和端點**。只存檔、只做月報都不算。

### 分享規則：TLP 2.0

| 燈號 | 可以給誰 |
| --- | --- |
| [TLP](../glossary.md#t-tlp):RED | 只有在場的個人，不能再傳 |
| TLP:AMBER+STRICT | 只限**自己的組織** |
| TLP:AMBER | 自己的組織和**客戶**，需要知道的人才給 |
| TLP:GREEN | 同一個社群，不能公開 |
| TLP:CLEAR | 沒有限制 |

交換格式是 **[STIX](../glossary.md#t-stix)**（內容怎麼寫），傳輸協定是 **[TAXII](../glossary.md#t-taxii)**（怎麼送）。

## 事件應變

### NIST 的兩個版本

| SP 800-61 Rev. 2（很多考題用這個） | Rev. 3（2025/4） |
| --- | --- |
| 四階段：**準備 → 偵測與分析 → 遏制、根除與復原 → 事後活動** | 改用 [CSF](../glossary.md#t-csf) 2.0 的六個功能來組織，不再把應變看成獨立的一條線 |

題目寫 Rev. 2，就用四階段回答。

### 每個階段做什麼

| 階段 | 動作 | 容易放錯的地方 |
| --- | --- | --- |
| 準備 | 計畫、聯絡清單、工具、演練、備份 | 事發當下才找人，就是沒準備 |
| 偵測與分析 | 判斷是不是事件、分級、決定通報 | 決定通報屬於這一階段 |
| 遏制 | 隔離主機、停用帳號、封鎖連線 | 先止血，再查原因 |
| 根除 | 移除惡意程式、關閉後門、修補 | 沒找到根因就復原，會再被打 |
| 復原 | 從乾淨備份還原、驗證、加強監控 | 先驗證備份沒有被感染 |
| 事後活動 | 檢討會議、改進、保存證據 | 沒開檢討會等於沒學到 |

### 看到疑似外洩，第一步

依**應變計畫隔離**受影響的系統，並保存證據。不是馬上重灌、不是先發新聞稿，也不是反擊對方的 IP。

直接關機會讓**記憶體裡的證據消失**。通常先斷網、保持開機，再擷取記憶體。

### 證據怎麼收

**揮發性順序**，先收最快消失的：

暫存器與快取 → **記憶體、連線、程序** → 暫存檔 → 硬碟 → 遠端日誌 → 備份與封存

**證物監管鏈**：記錄誰、何時、何地、怎麼取得、交給誰。分析用**複本**，原始證物不動，並用雜湊值證明一致。中間斷掉，證據在法庭上就可能不被採用。

### 勒索軟體的應變

1. 隔離受感染主機，保留記憶體。
2. 確認範圍：哪些主機、哪些帳號、有沒有外流。
3. 重設特權帳號密碼。攻擊者通常已經拿到管理員。
4. 找出入口並修補。
5. 驗證備份乾淨，再分批還原。
6. 加強監控，防止再來一次。

不建議付贖金：不保證拿得回資料，也可能違反制裁規定。台灣的法定通報時間見[講義 2](02-law-and-iso27001.md#事件通報把時間線背起來)。

### 兩個指標

- **[MTTD](../glossary.md#t-mttd)**：平均多久發現。
- **[MTTR](../glossary.md#t-mttr)**：平均多久回應或修復。

兩個都是越短越好。

## 欺騙技術

放假的東西引攻擊者上鉤。正常人不會去碰，所以只要有人碰，幾乎就是攻擊。

| 類型 | 做法 | 優缺點 |
| --- | --- | --- |
| 低互動誘捕系統 | 只模擬少量服務 | 便宜、安全，容易被識破 |
| 中互動 | 可以登入，模擬回應 | 居中 |
| 高互動 | 用真的系統，在隔離環境觀察 | 情報最多，成本和風險也最高 |
| 誘餌憑證（honeytoken） | 假帳號、假金鑰、假文件 | 一被使用就告警 |

完整的真實系統成本高，**不適合大量部署**，115 年第二次第 24 題的錯誤選項就是這個。

## 演練的種類

| 演練 | 重點 |
| --- | --- |
| 桌面演練 | 坐著討論流程，成本最低 |
| 社交工程演練 | 寄假釣魚信，測員工 |
| 紅隊演練 | 模擬真實攻擊者，測偵測和應變 |
| 藍隊 | 防守方 |
| 紫隊 | 紅藍一起合作，邊打邊改進 |
| 入侵與攻擊模擬（[BAS](../glossary.md#t-bas)） | 工具**自動、持續、安全地**模擬攻擊手法，驗證防護有沒有效；不是大量高頻的壓力測試 |

面對國家級駭客，有用的準備是整合高品質情資，以及演練**破壞性攻擊**後的復原。把伺服器改個代號不會讓它變安全。

## 真題對照

| 梯次與科目 | 題號 | 考點 | 答案 | 理由 |
| --- | --- | --- | --- | --- |
| 115-2 規劃 | 12 | 面對國家級駭客（複選） | C、D（官方） | 情資加上破壞性攻擊的復原演練 |
| 115-2 規劃 | 14 | 最無法展現多層防護 | A（官方） | 演練不是防護層 |
| 115-2 規劃 | 33 | 資安人力不足 | C（官方） | MDR |
| 115-2 防護 | 14 | TLP:AMBER | B（官方） | 限需要知道的人 |
| 115-2 防護 | 24 | 誘捕系統（複選） | B、C、D（官方） | 完整系統成本高，不易大量部署 |
| 115-1 規劃 | 10 | 多層防護原則 | B（推定） | 縱深防禦 |
| 115-1 規劃 | 12 | 供應鏈攻擊後的控制（複選） | A、B、D（推定） | 防火牆不能全開對外 |
| 115-1 規劃 | 21 | 是不是同一攻擊 | A（推定） | XDR 關聯 |
| 115-1 規劃 | 22 | 夜間安排找錯的 | C（推定） | 不能全部等上班 |
| 115-1 規劃 | 23 | 最沒幫助的做法 | B（推定） | 人工逐一看日誌太慢 |
| 115-1 規劃 | 24 | 夜間即時降險（複選） | B、C（推定） | XDR 加 MDR、隔離並保留紀錄 |
| 115-1 防護 | 9 | 工具描述找錯的 | C（推定） | SIEM 不是只收外部情資 |
| 115-1 防護 | 15 | 遏制、根除與復原（複選） | A、C、D（推定） | 決定通報屬於偵測與分析 |
| 115-1 防護 | 21 | 日誌不可否認 | B（推定） | 遠端集中加簽章或雜湊鏈 |
| 115-1 防護 | 24 | 勒索後安全復原（複選） | A、C、D（推定） | 不是付贖金 |
| 115-1 防護 | 25 | 疑似外流第一步 | C（推定） | 依計畫隔離 |

## 考前再看一次

- EDR 看端點，NDR 看網路，SIEM 看日誌，XDR 全部串起來，MDR 是請人幫你看。
- 先遏制，再根除，最後復原。
- 先收記憶體，再收硬碟。
- 漏報比誤報危險。
- TLP:AMBER 可以給客戶，AMBER+STRICT 只限自己組織。

## 學習資源

- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)：看它怎麼對應 CSF 2.0。
- [FIRST 的 TLP 2.0](https://www.first.org/tlp/)：有各國語言版本，一頁看完。
- [TWCERT/CC](https://www.twcert.org.tw/)：台灣的事件案例和情資，適合補時事。
