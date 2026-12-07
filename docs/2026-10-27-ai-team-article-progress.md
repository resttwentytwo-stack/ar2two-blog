# 進度檔：AI 團隊試做部落格第 5 篇文章

- 本檔位置：`C:\myself\ar2two-blog\docs\2026-10-27-ai-team-article-progress.md`
- 2026-10-27 建立。

## 目標

用 AI 團隊寫阿爾兔兔部落格第 5 篇文章，做到 Ken 能在本機預覽為止，不推上 GitHub（推上去會自動上線）。

## 這次試做的規則（Ken 2026-10-27 決定，決定紀錄 `C:\myself\ken-automation\decision-log\2026-10-27-02a24041.jsonl`）

- A1：在現有部落格寫一篇新文章（選 2）。
- B1：只限這次試做，所有判斷題都先交給決策長作答（選 1）。
- B2：直接照決策長建議做，做完整理成對照表給 Ken，Ken 標出會選不一樣的題目當成績（選 1）。
- B3：因「新狀況」被程式擋下的，照決策長建議做並在對照表標明；花錢、對外發布、刪東西仍停下來問 Ken（選 2）。
- 2026-10-27 Ken 選 1：關鍵字檢查擋下、但是非題 4 題都答「不會／不是」的，照決策長建議做並在對照表標明；是非題有任何「會」照樣問 Ken。
- **2026-10-27 Ken 改規則（取代上面 B3 和下面「停下來問 Ken」）**：接下來全部由決策長決定，不再問 Ken，目的是看全交給決策長會出什麼問題。
  - 決策長回答「原則沒涵蓋」時：重新出題，要求一定從選項選一個，並在對照表標明「原本說要問 Ken」。
  - 程式判定「一定要問 Ken」時：照決策長建議做，對照表標明程式判定和原因。
  - 超級助理仍守住的底線（不交給決策長）：不推上 GitHub、不上線、不花新的錢、不刪檔案。這些 Ken 本來就說這次不做。
  - 只有 Ken 知道的事實若還缺：不寫進文章，標在對照表。
- （以下為原規則）決策長回答「原則沒涵蓋，要問 Ken」、沒有具體建議時，停下來問 Ken。
- 事實（資料卡沒有的）不交給決策長，直接問 Ken。

## 計劃（Ken 2026-10-27 回 `[允許改檔]` 同意）

| 步驟 | 誰做 | 狀態 |
|---|---|---|
| 0 查過的現有工具 | 超級助理 | 完成 |
| 1 專案簡介、進度檔、配對清單登記 `docs/team/**` | 超級助理 | 完成（MD 同步檢查合計 0 項） |
| 2 選題候選 3 個 | 行銷總監 | 完成（成果 `docs\team\marketing-director\2026-10-27-選題候選.md`，建議 A；超級助理已驗收） |
| 3 決策長第 1 題：題目與主打關鍵字 | 超級助理出題 | 完成：選 A「高雄寵物友善景點」（Ken 選 1 放行） |
| 4 大綱、事實清單（資料卡沒有的問 Ken） | 行銷總監 | 完成：大綱 `docs\pet-friendly-spots-article-outline.md`；Ken 事實 `docs\team\super-assistant\2026-10-27-Ken提供的事實.md` |
| 5 決策長大綱取捨（第 2～6 題） | 超級助理出題 | 完成，見下方作答紀錄 |
| 6 法律核對 | 法律顧問 | 完成：大綱核對＋草稿核對，`docs\team\legal-advisor\2026-10-27-寵物景點文章法規核對.md`（第 1 次派工 API 內容過濾中斷，第 2 次完成） |
| 7 草稿、writing_check 錯誤 0 | 行銷總監 | 完成：`src\content\blog\gaoxiong-pet-friendly-spots.md`；舊寵物文章加一句連結；writing_check 錯誤 0、提醒 1 |
| 8 相關文章區塊 | 產品經理規格、技術總監程式 | 完成 |
| 9 建置、本機預覽、驗收 | 技術總監、產品經理 | 完成：build 7 頁；預覽 `http://localhost:4321/`（新文章暫時 draft: false）；驗收不通過 0 條，`docs\team\product-manager\2026-10-27-驗收結果.md` |
| 10 對照表 HTML（備份 `C:\tmp`）給 Ken | 超級助理 | 完成：`docs\team\super-assistant\2026-10-27-決策長試做對照表.html`、備份 `C:\tmp\2026-10-27-決策長試做對照表.html`。最後跑 MD 同步檢查被 C5 擋（沒標籤就擋，技術注意事項第 2 條），沒跑，等 Ken 下次給 `[允許改檔]` 再跑 |
| 11 提議 commit（不推送） | 超級助理提議，Ken 同意 | 還沒做 |

## 最後交付要包含（Ken 2026-10-27 交代）

文章做完後（不上線），對照表要列出：

1. 這次碰到的衝突：兩道檢查意見不同、決策長說要問但規則改成全交、Ken 推翻決策長、角色被擋等。
2. 決策長這次做的每一個決策（特別是 Ken 說「全部交給決策長」之後的），每題列：題目、決策長選什麼、依據、信心、程式判定、實際怎麼處理，留一欄給 Ken 標「對／不對」。
3. 還沒寫進判斷原則的部分：決策長說「原則沒涵蓋」或用推論的題目、Ken 這次新給的理由（例如標題選 C 的理由），列成「可以補進原則的候選」。
4. 目的：Ken 要看決策長現在的程度到哪裡。

## 角色工作紀錄

Ken 2026-10-27 交代：每個角色用到的工具、做的內容要詳細列出。紀錄在 `C:\myself\ar2two-blog\docs\team\super-assistant\2026-10-27-角色工作紀錄.md`，每步補一筆，派工時要求角色回報工具清單。

## 決策長作答紀錄

| 題號 | 題目檔 | 作答資料夾 | 建議 | 程式判定 | 處理 |
|---|---|---|---|---|---|
| 1 | `docs\team\super-assistant\questions\2026-10-27-q1-選題.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_185102-ask\` | 選 A，主打「高雄寵物友善景點」，次要「高雄帶狗景點」「高雄帶狗狗出去玩的地方」；信心中 | 一定要問 Ken（關鍵字：花錢、發布、上線、公開）；是非題 4 題都答「不會／不是」 | Ken 選 1：照建議選 A。關鍵字誤擋放行 |
| 2 | `docs\team\super-assistant\questions\2026-10-27-q2-大綱取捨.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_194923-ask\` | 標題 A（但說要問 Ken）；景點 A 不列店家；活動區 C；醫院用品店 A 並寫明是認證店家；補逐段比對 A；同業飯店「原則沒涵蓋，要問 Ken」 | 一定要問 Ken（是非題：花錢，因第 5 項多用額度） | Ken 選 1 放行第 2～5 項；第 1 項標題 Ken 選 C（推翻決策長 A，原因：帶狗客人常問哪裡有寵物醫院、哪裡買用品）；第 6 項同業 Ken 選 1 不提；已派行銷總監補對手比對、更新大綱 |
| 3 | `docs\team\super-assistant\questions\2026-10-27-q3-被擋下-serp快取.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_200040-ask\` | 行銷總監被 sensitive-canary 擋下讀 serp-cache.json 後改用 serp_intent，可能算換工具繞過；建議做法 3：照實記錄、比對結果標待 Ken 確認先不用、以後派工寫被擋就停不換工具；信心中 | 一定要問 Ken（關鍵字：花錢、上線、公開）；本題屬「被擋下」類 | Ken 推翻：結果和做法都接受（沒讀 Email、用別的工具拿公開資料），大綱標註已改成可以用。另定判斷標準：公開網頁暫存檔裡的 Email 比照開源作者 Email（Ken 選 1），原則草稿 `docs\team\super-assistant\2026-10-27-原則修改草稿-公開網頁Email.md` Ken 確認 [允許改檔]，已改判斷原則、加題 D、全域規則第 7 節、claude-global-config 備份與 overview.html，MD 同步檢查 0 項，決策長考試加題 D 答對（`C:\myself\ken-automation\verify-runs\2026-10-27_201440\`）。還沒 commit：ken-automation（principles、cases 兩檔）、claude-global-config（CLAUDE.md、overview.html） |
| 4 | `docs\team\super-assistant\questions\2026-10-27-q4-封面連結FAQ區塊.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_202507-ask\` | 封面、舊文加連結、相關文章區塊：原則沒涵蓋要問 Ken；新增 FAQ：A 新增（信心中）；建議先問相關文章區塊 | 一定要問 Ken（關鍵字：原則沒涵蓋；是非題：刪東西、新狀況） | Ken 改成全交決策長，不再問 |
| 4b | `docs\team\super-assistant\questions\2026-10-27-q4b-必選.txt`（要求必選） | `C:\myself\ken-automation\verify-runs\2026-10-27_202831-ask\` | 封面 b（室內馬爾濟斯裁三比例）；舊寵物文加一句連結 A；新增 FAQ A；相關文章區塊 A（信心中低） | 一定要問 Ken（關鍵字：原則沒涵蓋；是非題：刪東西） | 照決策長建議做（Ken 全交規則） |
| 5 | `docs\team\super-assistant\questions\2026-10-27-q5-相關文章規格.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_203209-ask\` | 挑法 B（信心中）；篇數、說明文字、舊文欄位：原則沒涵蓋 | 一定要問 Ken（是非題：新狀況） | 重出必選題 |
| 5b | `docs\team\super-assistant\questions\2026-10-27-q5b-必選.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_203316-ask\` | 挑法 B（中高）、3 篇（中）、不放說明（中）、舊文不設定 related（中）；全部跟產品經理建議一致 | 一定要問 Ken（關鍵字：原則沒涵蓋；是非題：新狀況） | 照決策長建議做 |
| 6 | `docs\team\super-assistant\questions\2026-10-27-q6-16x9封面.txt`（一開始就寫必選） | `C:\myself\ken-automation\verify-runs\2026-10-27_203830-ask\` | C：16:9 改用民宿大門夜晚亮燈 16:9，1:1、4:3 用馬爾濟斯（信心中）；沒選技術總監做好的模糊填滿版 | 一定要問 Ken（關鍵字：原則沒涵蓋；是非題：新狀況） | 照做；技術總監做的 16:9 檔留著不刪 |
| 7 | `docs\team\super-assistant\questions\2026-10-27-q7-賠償寫法.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_205019-ask\` | (3) 這篇不寫賠償，只連官網寵物規範（信心中）。跟 Ken 先前選 B（寫「設備或物品損壞照原價賠償」）衝突，起因是法律顧問認為風險高 | 沒有程式判定：作答完 Ken 的額度用完，是非題檢查沒跑，沒有 gate.json | 照做（Ken 全交規則） |
| 8 | `docs\team\super-assistant\questions\2026-10-27-q8-說明與網址.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_233209-ask\` | 說明 D1、網址 gaoxiong-pet-friendly-spots（信心中） | 一定要問 Ken（關鍵字：原則沒涵蓋；是非題：新狀況） | 照做 |
| 9 | `docs\team\super-assistant\questions\2026-10-27-q9-草稿取捨.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_233859-ask\` | writing_check 暫存資料卡副本 A 接受（中）；大小便 C 只留資料卡句、刪掉 Ken 給的「客人自行清理、丟民宿垃圾桶」（中低）；動保處網址連兩次 A（低）；刪「不記得告示」句 B（高） | 一定要問 Ken（關鍵字：刪掉、原則沒涵蓋；是非題：刪東西） | 照做，等法律顧問核對完一起交行銷總監改。注意：第 2 項拿掉了 Ken 親口提供的事實 |
| 10 | `docs\team\super-assistant\questions\2026-10-27-q10-被擋下-搜尋範圍.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_234207-ask\` | 行銷總監搜整個 seo-toolkit 被擋（含 .env）；選 1：超級助理整份讀 seo.py 確認沒機密、只指名檔案跑 writing_check（信心高，屬被擋下類，有原則） | 一定要問 Ken（關鍵字：原則沒涵蓋） | 照做：seo.py 110 行讀完沒有金鑰；writing_check 新增的 PDF 網址數字 5 個錯誤，比照第 9 題第 1 項補進暫存資料卡副本，重跑錯誤 0、提醒 1（標題結尾不是民宿名，版面會自動加） |
| 11 | `docs\team\super-assistant\questions\2026-10-27-q11-被擋下-對照表HTML.txt` | `C:\myself\ken-automation\verify-runs\2026-10-27_235229-ask\` | 對照表 HTML 沒登記配對清單（K7）；選 1：加免配對 `docs/team/**/*.html`，要 Ken 給 `[允許改檔]`（信心中） | 一定要問 Ken（關鍵字：刪掉、原則沒涵蓋；是非題：新狀況） | Ken 2026-10-28 回 `[允許改檔]`，已加；MD 同步檢查 0 項 |

## 2026-12-02 上線

- Ken 看過本機預覽，說「文章沒有問題，可以上線了」。試做檢討清單（0 題）沒有討論就上線，之後仍可討論。
- 上線前改了 2 處：封面 1:1、4:3、16:9 換成旅程 吊椅2人房正面照（Ken 指定，`C:\myself\ar2two-blog\src\assets\photos\旅程吊椅2人房-正面-阿爾兔兔-*.jpg`）；發佈日期改成 2026-12-02。
- 本機完整建置 5 次都卡在「檔案被鎖住」（EBUSY，每次卡不同圖片，Ken 關掉資安軟體後還是一樣），沒有在本機建置成功；改由 Vercel 建置結果和正式網址確認。
- 馬爾濟斯封面 3 張（`公共空間-白色馬爾濟斯-阿爾兔兔-*.jpg`）沒再使用，沒有 commit，檔案留著。
- 決定紀錄：`C:\myself\ken-automation\decision-log\2026-12-02-733873b0.jsonl`。
- 推送後確認正式站：新文章 200、封面換成吊椅房、「你可能也想看」有出現、首頁列出新文章、舊寵物文章連得到新文章；親子文章（另一個視窗的草稿）404，沒有上線。
- 出錯：工作文件 commit `b9bc2cb` 用 `git add docs/team` 整個資料夾加，混進另一個視窗的 2 份行銷總監成果（`docs\team\marketing-director\2026-12-01-第6篇成果.md`、`2026-12-02-第6篇六合夜市成果.md`），已推上 GitHub。不會出現在網站上。2026-12-03 Ken 選 1：留著不動（決策長作答 `C:\myself\ken-automation\verify-runs\2026-12-02_125234-ask`，建議也是 1）。當時寫第 6 篇的視窗沒開著，無法傳訊息；那個視窗之後改這 2 份，照常 commit 即可。以後 commit 一律指名檔案，不整個資料夾加。

## 2026-12-03 存檔：還在等 Ken 決定的事（下次從這裡接）

1. 已完成：誤推 2 份檔案，Ken 選留著不動（見上一行）。決定紀錄 `C:\myself\ken-automation\decision-log\2026-12-03-4ae4ed64.jsonl`。
2. 等 Ken 決定：本機 2 個 commit 還沒推（`28b1bf0` 進度檔、`9b64542` 題目檔 q12～q17），加上本次存檔的 commit。推送會讓正式部落格重新部署，頁面不變。選項 1 現在推；選項 2 等下次文章上線一起推。決策長建議 2（`C:\myself\ken-automation\verify-runs\2026-12-03_104432-ask`），Claude 也建議 2。
3. 等 Ken 決定：「沒列網址就擋下」這個建議要不要出計劃。這個視窗找不到建議原文，要請 Ken 說明出處，或翻上一個對話紀錄。問 Ken 前要先跑決策長。
4. `C:\myself\ar2two-blog\PROGRESS.md` 有未 commit 的修改，內容含 Email 被個資檢查擋下，還沒讀。要讀請 Ken 單獨傳一則 `[allow-pii]`。
5. 之後可做：演唱會住宿文章 55 天還沒收錄；收錄檢查程式的工具總表、說明書、skill 第 10 步還沒改（SEO 工具包那邊）；試做檢討清單 0 題；第 6 篇、親子文章是另一個視窗的草稿，不碰。

## 2026-12-07 六合夜市貼文配圖草稿

- 已完成（2026-12-07）：六合夜市貼文配圖草稿（ai-team 派工四件事實測）。
- **還沒推送，推送前要先列給 Ken**：本機 commit `577bbeb`（加上本行的進度檔 commit），檔案是 `docs\team\marketing-director\2026-12-07-六合夜市貼文配圖\` 底下 4 份（IG、FB 兩張 PNG、成果檔、make_cards.py）、`docs\team\super-assistant\questions\2026-12-07-q18-被擋下-配圖成果檔.txt`、`docs\team\super-assistant\2026-12-07-缺項派工擋下訊息.txt`、本進度檔。都不在 src\、public\，不會出現在網站上，但推送會讓 Vercel 重新部署。
- 實測結果：真實派工沒被誤擋；故意缺「相關知識」的派工被擋下（訊息原文在上面那份擋下訊息檔）。擋下訊息的補寫範例寫「總表格子：T06」，跟實際格子 T24.2 對不上，已回報 ai-team。
- 原本那行：進行中：六合夜市貼文配圖草稿（ai-team 派工四件事實測）。ai-team-bf 視窗交接，Ken 2026-12-07 已回「照做」，決策長作答 `C:\myself\ken-automation\verify-runs\2026-12-07_130028-ask`。
- 行銷總監經過（2026-12-07）：用 Pillow 做出 IG 1080×1350、FB 1200×630 兩張 PNG 草稿，加排版程式與成果檔，都在 `C:\myself\ar2two-blog\docs\team\marketing-director\2026-12-07-六合夜市貼文配圖\`，備份在 `C:\tmp\2026-12-07-六合夜市貼文配圖\`。第一次用 Bash 寫成果檔被 MD 同步檢查 C1～C4 擋下（誤判，指令沒改 CLAUDE.md），停下回報後，依判斷原則 2026-10-16 第 17 行改用 Write 工具只寫成果檔，沒有再被擋。未 commit、未發布，4 個要 Ken 決定的問題在成果檔最後一節。
- 2026-12-08 行銷總監照 Ken 決定改配圖，進行中
- 2026-12-08 行銷總監經過：夜市照片專案裡沒有，IG 背景改用 Pillow 照 draw_area_map.py 座標畫的地圖（電腦上沒有 SVG 轉 PNG 工具，沒裝東西），圖上字全改文章原話，兩張都加「查看空房與訂房資訊」＋ ar2two.com。新圖 IG、FB 兩張加 make_cards_v2.py 和成果檔 `2026-12-08-六合夜市貼文配圖v2成果.md` 都在 `C:\myself\ar2two-blog\docs\team\marketing-director\2026-12-07-六合夜市貼文配圖\`，備份 `C:\tmp\2026-12-07-六合夜市貼文配圖\`。未 commit、未發布，3 個要 Ken 決定的問題在成果檔最後。
- 2026-12-08 第二次修改（行銷總監）：IG v2 地圖拿掉橘色路線，只留阿爾兔兔、六合夜市兩點加「步行約 4 分鐘」標籤，路名放大到 28 px，依據決策長作答 `C:\myself\ken-automation\verify-runs\2026-12-08_033213-ask`。11 號出口那行仍等 Ken 決定。未 commit。
- 2026-12-08 Ken 決定：「11 號出口」那行不加，IG、FB v2 定稿（仍是草稿，未發布，未 commit）。

## 目前狀態（2026-10-28 存檔，以下為當時快照）

### 已完成

- 文章：`C:\myself\ar2two-blog\src\content\blog\gaoxiong-pet-friendly-spots.md`，`draft: true`（預覽時改過 false，已改回）。
- 舊寵物文章 `C:\myself\ar2two-blog\src\content\blog\gaoxiong-pet-friendly-homestay-guide.md` 加了一句連到新文章（新文章沒上線前，這個連結會連到不存在的頁面）。
- 相關文章區塊：`C:\myself\ar2two-blog\src\content.config.ts`、`C:\myself\ar2two-blog\src\pages\blog\[...slug].astro`；封面 `C:\myself\ar2two-blog\src\assets\photos\公共空間-白色馬爾濟斯-阿爾兔兔-*.jpg`。
- 對照表：`C:\myself\ar2two-blog\docs\team\super-assistant\2026-10-27-決策長試做對照表.html`（備份 `C:\tmp\2026-10-27-決策長試做對照表.html`），第四節有 6 個角色的細項表（Ken 2026-10-28 要求）。
- 角色工作紀錄：`C:\myself\ar2two-blog\docs\team\super-assistant\2026-10-27-角色工作紀錄.md`。
- 判斷原則（公開網頁 Email）、加題 D、全域規則第 7 節、claude-global-config 備份已改，MD 同步檢查 0 項。
- 配對清單加 exempt `docs/team/**/*.html`（Ken 2026-10-28 同意）。
- 決定紀錄：`C:\myself\ken-automation\decision-log\2026-10-27-02a24041.jsonl`（23 筆）、`C:\myself\ken-automation\decision-log\2026-10-28-02a24041.jsonl`。
- 本機預覽伺服器 `http://localhost:4321/` 還在背景執行（新文章是草稿，預覽看不到它；要看就暫時改 `draft: false`）。

### 進行中：試做檢討（下次從這裡接）

- Ken 看完文章和對照表，有很多問題要檢討調整、很多地方看不清楚，要一題一題問。範圍包含新文章和對照表所有項目。
- 2026-10-28 Ken 選 1：討論在 ar2two-blog 這個視窗做；修改分到各自專案（文章在部落格、AI 團隊在 `C:\myself\ai-team\`、決策長在 `C:\myself\ken-automation\`），後兩者寫交接、在那個視窗先出計劃。
- 檢討清單：`C:\myself\ar2two-blog\docs\team\super-assistant\2026-10-28-試做檢討清單.md`，目前 0 題，等 Ken 問第一題。
- 規則：一次一題；每題記分類、回答、Ken 決定、要改哪裡；全部討論完、Ken 確認前不改文章、不 commit。討論完複製一份到 `C:\myself\ai-team\docs\`。
- 新視窗接手時：先讀本檔、檢討清單、對照表，再跟 Ken 確認要從哪一題開始。

### 還沒做

- commit：都還沒 commit，要 Ken 同意（記憶：Ken 看過預覽說 OK 才問 commit）。
  - 本專案：`docs\team\`、本進度檔、大綱、配對清單、src 程式、封面 3 張、兩篇文章。
  - `C:\myself\ken-automation\`：`principles\2026-10-16-被擋下時怎麼判斷.md`、`cases\2026-10-16-被擋加題.md`（那個專案有別的視窗沒 commit 的檔案，只加這兩個）。
  - `C:\myself\claude-global-config\`：`CLAUDE.md`、`overview.html`。
- Ken 在對照表標「對／不對」後：照標記補決定紀錄 `agent_agree`，候選原則一份一份給 Ken 確認。
- 決策長考試只核對了新加題 D，舊題有沒有變差還沒逐題核對（`C:\myself\ken-automation\verify-runs\2026-10-27_201440\compare.md`）。
- 上線前要處理的 6 項，見對照表第五節。

