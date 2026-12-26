# iPAS 資訊安全工程師（中級）學習筆記

準備 iPAS 資訊安全工程師（中級）的講義、考古題解析和模擬考，繁體中文，依考科分成兩區。

**看不懂縮寫？** 每章開頭都有「本章名詞」，也可以直接查[名詞總表](glossary.md)，有全名、中文、白話說明和參考連結。

## 考科一：資訊安全規劃實務

| 類別 | 內容 |
| --- | --- |
| 講義 1 | [存取控制與零信任](planning/01-access-control-zero-trust.md) |
| 講義 2 | [資安法規與 ISO 27001](planning/02-law-and-iso27001.md) |
| 講義 3 | [風險管理與營運持續](planning/03-risk-and-continuity.md) |
| 講義 4 | [AI 與大型語言模型安全](planning/04-ai-security.md) |
| 講義 5 | [供應鏈、雲端與密碼學](planning/05-supply-chain-cloud-crypto.md) |
| 講義 6 | [資安監控與事件應變](planning/06-monitoring-incident-response.md) |
| 考古題 | [各梯次連結，115 年兩次逐題解析](planning/past-papers.md) |
| 模擬考 | [模擬考一，40 題](planning/mock-exam-1.md)、[答案與詳解](planning/mock-exam-1-answers.md) |

## 考科二：資訊安全防護實務

| 類別 | 內容 |
| --- | --- |
| 講義 7 | [網路、系統防護與安全維運](defense/07-network-system-operations.md) |
| 講義 8 | [網頁與 API 弱點](defense/08-web-api-vulnerabilities.md) |
| 講義 9 | [攻擊手法與惡意程式分析](defense/09-attacks-malware-analysis.md) |
| 講義 10 | [工控 OT 安全](defense/10-ot-ics-security.md) |
| 講義 11 | [滲透測試、源碼檢測與資安健診](defense/11-pentest-code-review-health-check.md) |
| 考古題 | [各梯次連結，115 年兩次逐題解析](defense/past-papers.md) |
| 模擬考 | [模擬考一，40 題](defense/mock-exam-1.md)、[答案與詳解](defense/mock-exam-1-answers.md) |

兩科會互相考。例如工控和網頁弱點也會出現在規劃實務，所以兩區都要讀。

## 共用資料

- [名詞總表](glossary.md)
- [考試與報名資訊](notes/exam-info.md)
- [考試範圍重點](notes/exam-scope.md)
- [學習資源](notes/resources.md)

## 建議用法

1. 先看[考試範圍重點](notes/exam-scope.md)，知道兩科各考什麼。
2. 讀一章講義，看不懂的詞點連結查。
3. 做考古題，再用逐題解析檢討。
4. 全部讀完後，計時 90 分鐘做模擬考。

## 使用前請注意

- 這是個人學習筆記，由 AI 協助整理，不是 iPAS 官方教材，可能有錯。
- 考古題只提供連結、考點和理由，不轉貼原題。標「推定」的不是官方答案。
- 模擬考是自編的擬真題，不是歷屆考題。
- 法規、標準、考試日期和費用會變動，以官方最新公告為準。

發現錯誤歡迎開 issue。

<details>
<summary>維護方式</summary>

名詞都寫在 `tools/terms.txt`。改完名詞或講義後執行 `python3 tools/build_glossary.py`，會重新產生名詞總表、每章的「本章名詞」和內文連結。

</details>
