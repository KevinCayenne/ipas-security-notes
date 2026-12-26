# 模擬考一：資訊安全防護實務 答案與詳解

[← 回到題目](mock-exam-1.md)

> 擬真題，詳解由 AI 編寫。發現錯誤歡迎開 issue。

## 快速對答案

| 題號 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 答案 | C | B | D | A | C | B | A | D | B | C |

| 題號 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 答案 | A | D | C | B | D | A、B、C | A、B、D | B、C、D | A、C、D | A、C |

| 題號 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 答案 | B | C | A | A、B、D | D | A | B | A、B、D | A | C |

| 題號 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 答案 | D | A、C、D | B | D | A | A、B、D | C | B | A | A、C、D |

## 詳解

| 題號 | 答案 | 說明 | 講義 |
| --- | --- | --- | --- |
| 1 | C | 這是應用層的 HTTP 洪水，走 TCP。A、B 擋的是別種洪水；D 攻擊會跟著網域過去。 | [7](07-network-system-operations.md) |
| 2 | B | none 是觀察模式。要擋信得設 quarantine 或 reject。 | [7](07-network-system-operations.md) |
| 3 | D | 已經有人在利用，又能從外面打到，風險最高。只看 CVSS 會誤選 A。 | [7](07-network-system-operations.md) |
| 4 | A | RDP 是 3389，LDAP 是 389，Syslog 是 514。445 常被用來橫向移動。 | [7](07-network-system-operations.md) |
| 5 | C | 這是授權問題，要在伺服器端逐筆檢查。A 只是比較難猜；B、D 都擋不住直接發送的請求。 | [8](08-web-api-vulnerabilities.md) |
| 6 | B | A 是錯誤型注入；C 是 XSS；D 可能是路徑穿越或 SSRF。 | [8](08-web-api-vulnerabilities.md) |
| 7 | A | 參數化讓輸入永遠只是資料。B、C 都有繞過方式；D 前端檢查可以直接略過。 | [8](08-web-api-vulnerabilities.md) |
| 8 | D | JWT 的內容只是 Base64URL 編碼，沒有加密。 | [8](08-web-api-vulnerabilities.md) |
| 9 | B | 內部魚叉式釣魚（T1534）歸在橫向移動，因為攻擊者已經在內部。從外部寄來的釣魚信才是初始存取。 | [9](09-attacks-malware-analysis.md) |
| 10 | C | RWX 又沒有對應檔案，是程序注入的典型跡象。 | [9](09-attacks-malware-analysis.md) |
| 11 | A | 要看檔頭，不看副檔名。PDF 開頭是 %PDF，ZIP 開頭是 PK。 | [9](09-attacks-malware-analysis.md) |
| 12 | D | OT 控制實體設備，出錯可能傷人或停產。 | [10](10-ot-ics-security.md) |
| 13 | C | 被動監聽不會送封包給設備。A 可能讓 PLC 當機；B 多半裝不了；D 會中斷生產。 | [10](10-ot-ics-security.md) |
| 14 | B | SCA 專門分析軟體組成。DAST 從外部測網站；WAF 是防護設備；BAS 模擬攻擊。 | [11](11-pentest-code-review-health-check.md) |
| 15 | D | 真實入侵要馬上進入事件應變。B 會破壞證據；C 可能違法。 | [11](11-pentest-code-review-health-check.md) |
| 16 | A、B、C | WPA3 是無線網路加密，和郵件無關。 | [7](07-network-system-operations.md) |
| 17 | A、B、D | C 是降低 XSS 偷 Cookie 的措施。 | [8](08-web-api-vulnerabilities.md) |
| 18 | B、C、D | A 讓高權限帳號到處登入，更容易在某台電腦被偷。 | [9](09-attacks-malware-analysis.md) |
| 19 | A、C、D | B 會大幅增加攻擊面，而且已停產的設備沒有更新可用。 | [10](10-ot-ics-security.md) |
| 20 | A、C | B 是 SAST 的長處。D 越權、業務邏輯問題仍需要人工判斷。 | [11](11-pentest-code-review-health-check.md) |
| 21 | B | 這是 Log4Shell 的特徵字串，會讓伺服器對外查詢並載入惡意內容。 | [8](08-web-api-vulnerabilities.md) |
| 22 | C | A 攻擊走的是 LDAP 等其他協定；B 漏洞還在；D 沒有處理伺服器端的問題。 | [8](08-web-api-vulnerabilities.md) |
| 23 | A | 被入侵的主機可能還有其他後門，重建比清理可靠。 | [6](../planning/06-monitoring-incident-response.md) |
| 24 | A、B、D | 先收容易消失的記憶體和連線。C 無法還原過程。 | [6](../planning/06-monitoring-incident-response.md) |
| 25 | D | 起點是郵件軟體開啟 Word 附件。 | [9](09-attacks-malware-analysis.md) |
| 26 | A | 這是就地取材（LOLBins）的手法。D 刪除系統工具不切實際，也沒解決問題。 | [9](09-attacks-malware-analysis.md) |
| 27 | B | 攻擊者用偷來的憑證或 SMB 漏洞嘗試進入其他主機。 | [9](09-attacks-malware-analysis.md) |
| 28 | A、B、D | C 可能還有其他中繼站或後門。 | [9](09-attacks-malware-analysis.md) |
| 29 | A | S7 是 102，DNP3 是 20000，OPC UA 是 4840。 | [10](10-ot-ics-security.md) |
| 30 | C | 功能碼 90 是 Schneider 的 Unity 私有指令，不該由一般電腦送出。 | [10](10-ot-ics-security.md) |
| 31 | D | A 記憶體會消失；B、C 可能讓產線停擺。 | [10](10-ot-ics-security.md) |
| 32 | A、C、D | B 是管理措施，不是技術控制。 | [10](10-ot-ics-security.md) |
| 33 | B | 金鑰可能已經被複製走。A、C 都沒有讓舊金鑰失效，歷史紀錄裡也還看得到。 | [11](11-pentest-code-review-health-check.md) |
| 34 | D | 越早攔越好。A、B 發現時金鑰已經外洩；C 和程式碼提交無關。 | [11](11-pentest-code-review-health-check.md) |
| 35 | A | 惡意版本多半很快就被發現下架，觀察期可以避開。C 反而會第一時間裝到。 | [5](../planning/05-supply-chain-cloud-crypto.md) |
| 36 | A、B、D | C 能編譯不代表安全。 | [4](../planning/04-ai-security.md) |
| 37 | C | 給了部分資訊（一般帳號），所以是灰箱。 | [11](11-pentest-code-review-health-check.md) |
| 38 | B | A 級每年 1 次；B、C 級每 2 年 1 次。 | [2](../planning/02-law-and-iso27001.md) |
| 39 | A | 證明存在就好，不要擴大影響。B、D 可能造成損害或違反個資法。 | [11](11-pentest-code-review-health-check.md) |
| 40 | A、C、D | B 和資安無關。另外兩項是網路惡意活動檢視、伺服器主機惡意活動檢視。 | [11](11-pentest-code-review-health-check.md) |

## 錯題怎麼用

錯的題目先看「講義」欄，回去讀那一章的對應段落，隔兩天再做一次。同一章錯三題以上，就把整章重讀。
