# 確定性腳本管 AI 團隊（PTMT AI入門公開版）
方法：需要判斷的寫成 skill，確定性的變成腳本。變數（標題、關鍵詞、綁定編號、逾時）交給內容，流程交給腳本檢查，FAIL 就停、不即興。
## 腳本
- title_check.py：標題長度/鉤子/紅線篩選（不預測點閱）
- description_check.py：介紹鉤子問題/長度/關鍵詞
- publish_check.py：發布 manifest 驗證（標題三版、介紹、關鍵詞、AI揭露、核准人）
- binding_check.py：心跳/通知綁定驗證（投遞目標必須是當前串、逾時1-5分鐘）
- heartbeat_check.py：沉默逾時偵測（事件驅動，不定時巡房燒額度）
- public_release_check.py：公開包白名單＋去識別化掃描（email/密鑰/IP/UUID，FAIL 不公開）
## 原則
1. 固定 flow、變數綁對位置，綁定要驗證
2. 每站蓋章：程式章、非作者互審章、本人核准章
3. Shorts 導流長片，長片標題三版 A/B 看 watch time
4. 觸發靠事件與搭車窗口，不靠 LLM 定時 poll
授權：MIT。作者 PTMT 蔡俊逸物理治療師。
