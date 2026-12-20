# 熱傳模組稽核：weld.f 對照論文公式（v0.1，2026-12-20）

範圍：主程式（1–120）、`temp`、`moveheat`/`qlaser`、`formt`、`tshape`、`heatbd`/`radb`/`radi`、`volume`、`treform`、`toutput`、`thermo`/`tscond`/`tscv`、`smodulus`（熱膨脹係數部分）、`dump`/`get`/`chcek`。
行號為列印稿行號（`listing_numbered.txt`）。狀態：✓ 已實作｜△ 部分／有差異｜✗ 缺少。

## 1. 可信度最高的「被移除／被改動」候選

### 1.1 溫度場從未被更新（`temp`，第 378–396 行）—— 可信度：極高
`temp` 的迭代流程：
```
378c temperarily store theta to gtheta
380      gtheta(i)=theta(i)          ← 把舊猜值存到 gtheta
392 20   call dl2lrg(nnode,sf1,2*nmax,sf3,1,gtheta,fac,ipvt,wk)   ← 新解卻寫回 gtheta
393      call check(cid,nstatus,niterate)
394      if(nstatus.eq.'diverge')go to 10
396      call treform
```
全程式中 `theta(i)=…` 的賦值只出現在 `fshape` 的區域陣列（2446–2449，與全域 `theta` 無關）與第 384 行（僅 `id='all fluid'` 路徑）。也就是說，對 `'all solid'`／`'mixed'` 兩種主要案例，**全域溫度 `theta` 永遠停留在初始值 300 K**，`formt` 每次迭代都用同一個 `theta` 組矩陣，`treform` 算出的 `dtheta=theta-ptheta` 恆為 0。論文的所有結果都不可能由這份程式產生。

同時 `chcek`（4328–4344）比較的是 `theta` 與 `ptheta`（上一時間步），不是前後兩次迭代；且 `chcek` 缺 `implicit double precision` 與 `parameter(nmax=…)`、呼叫名為 `check`（393）而定義為 `chcek`。這個 17 行的副程式顯然被動過。

最一致的復原（兩處、各一行）：
- 第 392 行解到 `theta`（與第 384 行同形）：`call dl2lrg(nnode,sf1,2*nmax,sf3,1,theta,fac,ipvt,wk)`
- `chcek` 第 4336、4338 行以前一迭代值 `gtheta` 為基準：`error=abs((theta(i)-gtheta(i))/gtheta(i))`

這樣 378–381「暫存前一迭代值」、流程圖 Fig. 6.2 的「check → accurate? → no → formt」以及 (3.19) 才全部自洽。另一種等價復原是在 392 之後加一個 `theta(i)=gtheta(i)` 迴圈並同樣修改 `chcek`；只加迴圈而不改 `chcek` 會在加熱期無限迭代（溫度每步變化遠大於 1e-4 相對值）。

### 1.2 熔化／凝固潛熱缺席（`tshape` 第 770–774 行）—— 可信度：高
論文 (2.15) 含 c^S Q̂^S + c^F Q̂^F；p.37 明寫「the fusion heat of Fe is 119.624 J/mm³」；§8.2 討論熔池。程式中的潛熱項只有
```
770      qlatent=(shapn(1)*dvf1+…+shapn(4)*dvf4)*6.6108e09*vjacon
```
`dvf` 是 `cctdiag` 第 1077 行的**肥粒鐵增量**（γ→α 相變潛熱 6.618 J/mm³，p.38 ✓）。固↔液相變（`sfrac` 的變化率）沒有任何潛熱項；`volume` 第 929 行雖存了 `psfrac`，但只被 `toutput` 的晶粒成長判斷使用。程式裡找不到 119.624 或 1.196e11 任何形式。預期缺少的是 `tshape` 中類似
```
      qfusion=(shapn(1)*dsf1+…)*1.19624e11*vjacon     （dsf = (psfrac-sfrac)/dtime，需經 formt 傳入）
      twork=work+qlatent+qfusion
```
以及 `formt` 呼叫 `tshape` 時多傳 4 個引數。因為牽涉介面，被拿掉的可能不只一行。

### 1.3 糊狀區熱膨脹係數未內插（`smodulus` 第 3921–3927 行）—— 可信度：高
論文 p.81：「the thermal expansion coefficient (γ^S) is interpolated linearly with the temperature within the transition region such that it fitted the value at pure solid (~10⁻⁵) and pure fluid (~10⁻²)」。`smodulus` 的過渡區塊對 `rmu`、`bulk` 做了這個線性內插（3922–3923），**唯獨 `expcof` 沒有**；整支程式 `expcof` 都是硬寫 `1.17e-05`（702、2074、2832、3912）。預期在 3923 之後缺一行：
```
      expcof=1.17e-05+(1.e-02-1.17e-05)/(ftemp-stemp0)*(theta-stemp0)
```
（以及 3929–3935 純液區塊中的 `expcof=1.e-02`）。呼叫端在呼叫 `smodulus` 前又各自寫一次 `expcof=1.17e-05`，像是補丁痕跡。

### 1.4 液相比熱（`thermo` 第 3982–3995 行）—— 可信度：中高
```
3982     if(matpath.eq.'constant')then
3987     scv=477.
3988     fcv=477.          ← 論文 p.91：c_p^F = 795 J/kg K
3990     if(matpath.eq.'nonconstant')then
3992     scond=tscond(theta)
3994     scv=tscv(theta)   ← 沒有 fcv；fcv 從未被設定 → 0（靜態 common）
```
`nonconstant` 路徑下液相的 ρc 為零，熔池無熱容。預期 3994 之後缺 `fcv=795.`（或與 3988 同列）。

## 2. 其他與論文不一致處（可能是刻意改動，也可能是程式演進殘留）

| 項目 | 論文 | 程式 | 狀態 |
|---|---|---|---|
| ALE 對流項 (v^F − c^S v^S)·∇T，(2.10)/(3.6) | 含固相速度 | `formt` 490–497 算出 `svx,svy`，但 `tshape` 663–664 在初始化迴圈中 `svx(j)=0.`、`svy(j)=0.` 把它歸零；實際只剩 v^F | △ 固相速度被兩行歸零 |
| `cputime` | §6.1：控制資料 cputime（小時） | 第 23/111/117 行當函式 `cputime(0.0)`，第 27/114 行當變數 → 同名衝突，任何 F77 編譯器都拒絕 | △ 變數名被改過（原名未知） |
| 輸出 ΔT | §6.2 toutput 寫出 theta 與 dtheta | 1849 只寫 theta；1877 `c 101 format(i3,2(…))` 被註解 | △ 一欄被拿掉 |
| ptime | §6.1：由控制檔讀入 | 26 讀入後，73–77 無條件改寫為 dtime 或 1. | △ 控制參數失效 |
| 底面邊界 `'butt'` | p.90：y=−0.01 m 受空冷（對流＋輻射） | `radb` 只有對流 48.41（原 2904.63 被註解），無輻射、無 t≥25 s 的 ×10 | △ |
| 強制冷卻 | p.92：h_c 人為放大約 10 倍以省時 | `thermo` 3981：t≥25 s 時 484.1 | ✓（硬寫在程式裡） |
| 相變快冷案例 | p.100：h_c = 5000 | 程式無 5000 | △ 應為另一版本／手改 |
| 液相密度 (7.1) | p.91 寫 (7015 − (T−1535)·883) | 939：7015 − 0.883(T−1535) | ✓（論文排版漏小數點） |
| 溫度相依 γ^S（Table 7.3） | matpath='nonconstant' 應含 | 無 | ✗ |
| dump 檔名 | weld.dump | `fem2.dump` | △ |
| 第 564–565 行 | — | `heat(1)=0.` 兩次（第二行應為 `heat(2)`） | △ 無害（`heatbd` 內重設） |

## 3. 已核對為正確實作的項目

| 論文項目 | 式／頁 | 程式 | 狀態 |
|---|---|---|---|
| 熱容矩陣 SK1 = ∫ρc N N | (3.4) | tshape 782（`rouc` 以 c^Sρ^Sc^S_v + c^Fρ^Fc^F_v 混合）| ✓ |
| 傳導矩陣 SK2 = ∫K ∇N∇N，K = c^S K^S + c^F K^F | (3.5),(2.18) | 705、784 | ✓ |
| 對流矩陣 TMAT1 | (3.6) | 761–768、785（但見 §2 固相速度）| △ |
| 源項：黏塑性功 c^S σ:ε̇^vp | (2.15),(3.7) | 510–525（MPa→Pa ×1e6）、772 | ✓ |
| 源項：膨脹功 −3c^Sκγ T ε̇^e_kk | (2.15) | 528–531、772 | ✓ |
| 源項：流體黏性功 c^F σ^F:∇v^F | (2.15) | 533–544、773 | ✓ |
| 源項：相變潛熱（γ→α，6.618 J/mm³） | p.38 | 770（6.6108e9）| ✓（常數末位略異） |
| 熱輸入邊界 HEATBD | (3.9),(3.10) | heatbd 795–813、moveheat/qlaser | ✓ |
| Gaussian 移動熱源 | (2.44),(7.1) | qlaser 426–431，z = z0 − v t | ✓ |
| 對流＋線性化輻射 h_r = σϱ(T²+T0²)(T+T0) | (2.40)–(2.43),(3.8) | radi 876–892，ϱ=0.79，σ=5.67e-8，T0=300 | ✓ |
| 對稱面 x=0 無熱流 | p.90 | 591–592 排除 x=0 的邊界段 | ✓ |
| 時間積分（廣義梯形，θ=2/3） | (3.15)–(3.17) | 21、607–614 | ✓ |
| 指定溫度邊界 | (2.17) | 616–628 | ✓ |
| 固液體積分率（槓桿法則） | (4.7)–(4.9) | volume 917–977（c=0.19 %，Ti=1535，Te=1130，1.7/4.3）| ✓ |
| 液相密度 | (7.1) | 935–943 | ✓ |
| K^S(T)、c^S_v(T) | Table 7.3 | tscond/tscv，分段線性，800 °C 以上定值 | ✓ |
| 控制資料讀取 | §6.1 | 24–46 | ✓ |
| 重啟 dump/get | §6.2 | 4257–4325 ↔ 201–271，欄位一一對應 | ✓ |
| 元素/節點上限 225/196 | p.89 | parameter | ✓ |

## 4. 建議的復原順序
1. 1.1（兩行）—— 不補則程式無輸出意義；可用 Study 1 純固體熱彈案例立即驗證（Fig. 8.4–8.6）。
2. 1.4（一行）與 1.3（一～兩行）—— 影響熔池熱容與固液過渡區的體積應變。
3. 1.2（數行、含介面）—— 影響熔池大小與 Fig. 8.14/8.15 的 sfrac 等值線；可由 p.37 的數值直接重建。
4. §2 的 `svx/svy` 歸零是否刻意，建議以 Study 2 結果比對後決定。

本稽核未涵蓋：`cctdiag`/`phase`/`findvx`/Chebyshev CCT 曲線（第 4 章 §4.3–4.4）、固相與流體力學模組（`forms`/`sshape`/`sreform`/`formf`/`fshape`/`freform`/`ftension`/Bodner–Partom/Walker）。
