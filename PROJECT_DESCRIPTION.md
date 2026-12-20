---
title: "專案說明：博士論文重打與 weld.f 程式重建"
subtitle: "Modeling Welding – Predicting Residual Stress and Microstructure（I. C. Sheng, Rutgers, 1991）"
author: "整理：Claude（Anthropic），委託人：沈怡青 Albert Sheng"
date: "版本 1.2 — 2026 年 12 月 20 日"
lang: zh-TW
---

# 1. 目的

1. 將 1991 年的博士論文（僅存紙本與掃描照片）忠實重打為可編輯、可搜尋的 Word 文件，公式以 Word 原生 OMML 呈現，圖以掃描截圖校正後嵌入，表格重建為 Word 表格。
2. 將附錄 C 的 Fortran 程式 `weld.f`（4344 行）從列印稿還原為可編譯、可執行的原始碼，找出作者在付印前刻意移除的程式行，並以第 8 章的結果驗證。

# 2. 來源資料

| 檔案 | 內容 | 備註 |
|---|---|---|
| `thesis.pdf`（357 MB，89 張跨頁照片，340 ppi） | 論文全文，缺 pp. 155–240 | 第一次上傳 |
| `prog.pdf`（146 張，150 ppi） | 全書；第 85–142 張為附錄 C 程式列印 pp. 155–240 | 第二次上傳；第 97–124 張為單頁照 |

已知的原始缺陷：`prog.pdf` 第 119 張（p. 199）左緣被裁，程式第 2201 行不可見、2202–2222 行僅剩右半，已依第 2523–2544 行的同型區塊補回。掃描檔不納入 repo。

# 3. 重打流程

1. `pdftoppm` 以 200 dpi 輸出 → 以書溝分割為左右半頁（177 個半頁）。
2. 逐半頁以視覺判讀轉錄；所有公式先局部放大至 ~1600 px 再轉錄為 LaTeX；pandoc 將 LaTeX 轉為 OMML。
3. 圖：`fig.py` 從半頁裁切、Hough 直線去斜、光照平坦化、透印漂白後嵌入（透視梯形未校正）。
4. 表：重建為 Word 表格（表 7.1–7.9、8.1、A.1）。
5. 程式列印 pp. 155–240：四段平行轉錄，每頁 50 行、行號 1–4300 以腳本驗證連續。
6. 分七批產出 `.docx`（第 1–6 批 v0.2，第 7 批 v0.4）上傳 Google Drive，最後由 `transcription/merge_v1.py` 依原書頁碼合併為單一文件，並在 Vita 之後加入 2026 年補充章節。

格式約定：每一原書頁對應一個 Word 頁，右上角灰色小字 `[original page N]`；英文 Georgia 12 pt，內文左右對齊，程式碼 8 pt 等寬靠左；**原書拼字與語法錯誤一律照印、不更正**（例如 jointed、intergals、Comparision、Oeientation）。

# 4. 交付物

| 檔案 | 位置 |
|---|---|
| `Modeling_Welding_Thesis_Sheng_1991_rewritten_v1.2.docx`（332 頁） | `docs/`；Google Drive 資料夾 `16TmhoI1n7iuaOLEDMFogI2ErrgbpQl60` |
| 七批分冊 `Thesis_Batch01…07_*.docx` | Google Drive（同一資料夾） |
| `weld_f_static_audit_v0.1.docx`（靜態審查報告） | `docs/` |
| `weld.f`（忠實轉錄）、`weld_r.f`（A 級修復）、`weld_h.f`（＋A6，可重現 Study 1）、`weld_s2.f`（Study 2 試驗） | `fortran/` |
| `imsl_compat.f`（IMSL／系統函式相容層） | `fortran/` |
| `run_study1/`（`make_inputs.py`、`case1`、`weld.dat`、比較圖）、`run_study2/`（筆記與試驗） | `fortran/` |
| `audit_summary.md`、`audit_thermal.md`、`audit_phase.md`、`audit_mechanics.md`、`RUNLOG.md`、`HYP_NOTES.md` | `fortran/` |
| 七批來源 `batch1…7_src.py`、`merge_v1.py`、`mkdocx.py`、`fig.py`、`ref.docx`、`prog/prog_A–D.md`、`figs/` | `transcription/` |

# 5. 被移除／改動的程式行（主要結論）

作者記得付印前「刻意拿掉幾行」，但不記得是哪幾行。以編譯器診斷、呼叫圖、與論文公式逐行對照、再以重跑驗證，結論如下。

**A 級（幾乎確定；缺了程式就不可能編譯或不可能得到第 8 章結果）**

| 編號 | 位置 | 現況 | 復原 |
|---|---|---|---|
| A1 | `subroutine chcek`（p. 241） | 缺 `implicit`、`parameter` 兩行；主程式呼叫的名稱是 `check` | 補宣告，名稱 `check` |
| A2 | `temp` 377–396 與 `check` | 新溫度解到 `gtheta`，從未寫回 `theta`；收斂判斷比的是上一時間步 | `check` 比較 `gtheta` 與 `theta` 並更新 `theta(i)=gtheta(i)` |
| A3 | `soutput` 4048 | `write(10,101)` 無對應 `101 format` | `101 format(i3,2(',',e10.4))` |
| A4 | `formt` 564–565 | `heat(1)=0.` 連續兩次 | 第二行為 `heat(2)=0.` |
| A5 | 主程式 25 | `read(7,10)eppath` | `read(7,10)eppath,epcase`（p. 62）；否則 Bodner／Walker 永不被呼叫 |
| A6 | `cbodner` | 永遠套用溫度相依擬合；宣告了 `common/path` 卻未使用 | `if(matpath.eq.'constant')` → n = 1.055、Z₀ = 2700 MPa（式 8.5） |

A1–A3 集中在 17 行的 `check` 副程式及其呼叫點；A4 是「以複製行覆蓋原行、保持行數」的手法；A2、A5、A6 各是「拿掉一個關鍵字或一個分支，程式表面完整但算不出結果」。

**B 級（與論文明確矛盾、有缺行痕跡）**：熔解潛熱項缺失（B1，已補回；惟 p. 37 的 L_f = 119.624 J/mm³ 約為鐵實際值的 60 倍，疑為單位筆誤）；`cctdiag` 1019 重複的 `vb(i)=0.`（B2）；過渡區熱膨脹係數未內插（B3）；`fcv=795` 缺（B4）；流體表面力矩陣 `fk4` 算了未組裝（B5，已補回）；`formf` 剛性項缺 θ 因子、體力重複加入（B6）；`fshape` 體力缺 `*vjacon`。

**C 級（可能為校準或刻意設定）**：15 項，詳見 `fortran/audit_summary.md`。

**轉錄更正**（經放大掃描確認）：3308 `common/const/`→`common/bconst/`；1802/1837/1968 `stmph`→`strnph`；3329、3343 註解符號。

# 6. 驗證結果

**Study 1 固體模型，熱彈路徑**（`weld_h.f`＋`imsl_compat.f`，gfortran＋LAPACK，0–60 s，CPU 1.6 s）：

| 項目 | 重跑 | 論文 |
|---|---|---|
| 峰值溫度（12 s） | 2422 K | 2306 K |
| σxx @10 s，y=0 最大壓應力 | −2517 MPa | ≈ −2200 MPa |
| σxx @10 s，原點 | −1100 MPa | ≈ −1000 MPa |
| σxx @10 s，x=0 表→底 | −2600 → +1100 MPa | −2600 → +1100 MPa |
| 殘留應力 | ≤ 70 MPa | → 0 |
| CPU 比（Bodner／熱彈） | 2.0 | 1.87（表 8.1） |

![Fig. 8.4 溫度剖面：左為重跑，右為論文](fortran/run_study1/plots/cmp_fig8_4.png){width=6in}

![Fig. 8.7 熱彈 σxx：左為重跑，右為論文](fortran/run_study1/plots/cmp_sxx.png){width=6in}

**Bodner–Partom 路徑**：可執行（3.2 s CPU），5 s 剖面與 Fig. 8.11 相符、塑性鬆弛趨勢一致；但殘留拉應力僅 ≈ +100 MPa（論文 +800–1000 MPa），且結果對 Δt 敏感，表示 `unified` 次增量法或某常數仍與當年不同。

**Study 2 固液模型**：未成功。熔化開始後溫度迭代不收斂、流速發散；流向與論文相反，疑為 `formf` 組裝的符號／θ 權重（B6 附近）被改動。表 8.1 顯示原程式的固液案例只多 6 % CPU，暗示 `formf`／`temp` 仍有改動未找出。

**往返測試**：從 v1.2 的 `.docx` 抽出 S.4–S.6 的四個檔案，與 repo 版本逐字元相同；編譯、產生輸入、執行 Study 1 到 60 s 需 1.9 s。

# 7. 重現步驟

```
gfortran -std=legacy -ffixed-line-length-none -O1 -fno-automatic -w \
    fortran/weld_h.f fortran/imsl_compat.f -llapack -lblas -o weld
cd fortran/run_study1 && python3 make_inputs.py && ../../weld
```

`case1` 第 8 行 `thermoelastic`→`thermoviscoplastic` 切換 Bodner–Partom 路徑。重建 Word：`cd transcription && python3 merge_v1.py`（需 pandoc ≥ 3.1、`ref.docx`、`figs/`、`fortran/` 相對路徑）。

# 8. 已知限制

- 轉錄為影像判讀，語法錯誤已由編譯器排除，但數值常數的位數錯誤只能靠交叉比對；論文正文公式與表格的數值請以原書核對。
- 圖只做旋轉去斜與光照校正，書本攝影的梯形透視未校正；Fig. 8.15 的金相照片在原掃描即過暗。
- pp. 181–182 原印縮排極深且不規則，轉錄縮排為近似。
- 此環境的 LibreOffice 無法渲染 OMML，公式以 LaTeX 另行渲染核對，Word 端顯示由委託人確認。

# 9. 版本紀錄

| 版本 | 日期 | 內容 |
|---|---|---|
| 0.1–0.4 | 2026-12-19/20 | 七批分冊、標題改黑、附錄 C 補齊 |
| 0.10 | 2026-12-20 | weld.f 重建、審查、Study 1 驗證；首次推送 GitHub |
| 1.0 | 2026-12-20 | 合併為單一文件＋2026 補充章節 |
| 1.1 | 2026-12-20 | 內文左右對齊 |
| 1.2 | 2026-12-20 | 程式碼靠左；補充章節自給自足並通過往返測試；本說明文件 |
