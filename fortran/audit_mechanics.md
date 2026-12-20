# 力學／本構模組審計 — weld.f 對照論文第 2、3、5、7、8 章
v0.1 2026-12-20　範圍：forms/sshape、sreform/unified、bodner/cbodner、walker/cwalker/bstress、formf/fshape/pressure、ftension/fmodulus、grow、smodulus/thermo、evalue/pevalue。行號為 listing_numbered.txt 的列印行號。

## 1. 對照表

| 論文項目 | 式／頁 | 程式行 | 狀態 |
|---|---|---|---|
| 固體虛功、B 矩陣、8×8 元素勁度 | (3.28)–(3.33) | sshape 2178–2250 | implemented |
| 平面應變 ε* = ε+ν ε_zz 修正 | (3.27) 上式 | 2095–2111、2928–2930 | implemented |
| 平面應變 σ_zz = νσ_γγ − E(ε^th+ε^ph) | (3.27) 中式 | 2975–2978（熱彈分支）；unified 3171–3172（黏塑分支） | implemented |
| 平面應力 ε_zz 式 | (3.27) 下式 | 無；`dstrnzz` 全程式無任何指定（2945、2950、2964、2986 讀取） | MISSING（案例皆平面應變，實際不影響） |
| 熱應變 ε^th = α(T−300) | §2.4 | 2149、2897、2929 | implemented（α=1.17e-5 寫死，sshape 2074、sreform 2832、smodulus 3912 三處重複） |
| 相變應變 ε^ph 進入載荷向量 | (4.30)、(3.33) | 2150–2151、2246–2249、2900–2911 | implemented |
| 黏塑應變增量進入載荷向量 skvp | (3.33) | 2241–2245 | implemented |
| 位移／力邊界條件 | §2.7 | 2026–2053 | implemented |
| 總應變增量、偏應變率 D2 | (3.34)–(3.35) | 2940–2953 | implemented |
| 熱彈分支應力更新 | (2.28)–(2.3x) | 2956–2979 | implemented |
| 黏塑分支：進入 unified | §5.3 | 2981–3019 | implemented |
| 熔融區（c^S≤0.01 或應變率≥1）強制彈性重算 | p.9「低 E 使應力消失」 | 2987–3010 | implemented（論文未明述此 1/s 門檻） |
| 塑性區指標 p_zone | §8.1.3 Fig 8.12 | 3040–3065 | implemented（定義為 ε̄^p/(ε̄^p+ε̄^e)） |
| 局部時間增量初猜 (Δt)⁰ = min{Δt, 1e-6/max ε̇} | (5.23) | 3133–3143 | implemented |
| 初猜 Δε^vp = 0 | (5.24) | 3156–3160 | differs：3158 以區域陣列 `dstrnp(i)`（此時未初始化，F77 靜態儲存下為上一次呼叫殘值）×dt/dt0 當初猜；3157 另一寫法被註解 |
| 彈性增量、應力增量、偏應力 | (5.25)–(5.29) | 3162–3186 | implemented |
| 收斂判據 Σ((Δε^vp_k−Δε^vp_guess)/Δε^vp_guess)² < eps | (5.30)–(5.31) | 3195–3202 | implemented（eps=1e-3） |
| 收斂快則 Δt×2；超過 k_max 則 Δt/2 並重設 | (5.36)–(5.38) | 3222–3226、3254–3285 | implemented（minit=2, maxit=4） |
| 重設時初猜 sign(S_ij)·1e-5 | §5.3 Step 7 | 3283 | implemented |
| Bodner-Partom 流動律 | (5.10) | 3338–3341 | implemented |
| Z = Z1−(Z1−Z0)exp(−mW) | (5.6) | 3325–3328 | implemented |
| m = m0+m1 exp(−α0 W) | (5.8) | 3319–3322 | implemented |
| 塑性功 W^vp 累積 | (5.7) | 3344–3348 | implemented（3349 上限 2000 為程式自加） |
| 回復項 Ż_rec | (5.4)–(5.5) | 無 | 論文本身即改用 (5.6) 閉式，非缺漏 |
| Bodner 常數 D0, Z1, α0 | 表 7.6/7.7 | 3529–3535 | implemented |
| Bodner 常數 m0, m1 | 表 7.7：m0=0.27, m1=1.52；表 7.6 B1900+Hf m=0.14 | 3531–3532：m0=0.15, m1=0.25 | constant differs |
| Z0(T) 擬合 | (7.4)：8.6×10⁶/T | 3552：8.5E6/theta | constant differs（8.5 vs 8.6） |
| n(T) 擬合 | (7.5) | 3543–3547 | implemented |
| D0 於糊狀區由 1e4 降至 1e3 | 無 | 3536–3541 | 程式自加 |
| Walker 流動律 | (5.11) | 3376–3408 | implemented |
| Walker 背應力 ODE | (5.13) | bstress 3423–3435，divprk 3372/3385 | implemented（略去 ∂η/∂T·Ṫ 熱項；符號為 −Ωγ） |
| 拖曳應力 D = D1−D2 exp(−η7 R) | (5.14) | 3393 | implemented |
| Walker 常數 η2, η5, D1, D2, Ṙ0 | 表 7.8 | 3507–3509 | implemented |
| Walker 常數 η3 | 表 7.8：4794（21–538 °C） | 3509：2000. | constant differs |
| Walker 常數 η6 | 表 7.8：0（≤760 °C）、4.83e-2（1093 °C） | 3509：4.83e-02 | constant differs（取了 1093 °C 的值） |
| Walker 常數 β | 表 7.8：1.73×10¹¹ | 3509：1.73e21 | constant differs（10 個數量級） |
| Walker 常數隨溫度變化 | 表 7.8 八個溫度 | cwalker(theta) 引數 theta 未被使用 | MISSING |
| E^S(T), μ^S(T) 多項式（B1900+Hf） | (7.6) | 無；smodulus 3915–3919 固定 μ=1.15385e5、K=2.5e5（E=3e5 MPa, ν=0.3） | MISSING（3908–3911 註解自述「constant material constant」） |
| 糊狀區 E 隨溫度線性降至 ~0 | p.9 | 3921–3935 | implemented |
| 平面應變／平面應力 λ 轉換 | §3.4 | 3949–3952 | implemented |
| 流體虛功離散、θ 法 | (3.37)、(3.51)–(3.53) | formf 2324–2351、2371–2375 | partially（見 §2 第 1–3 項） |
| fk（黏性勁度）θ 加權 | (3.53)：θ·fk_t | 2325/2330/2335/2340：`fk*dtime` 無 beta | differs |
| FK1、FK2（對流項） | (3.42)、(3.44) | fshape 2564–2588、2624–2626 | implemented |
| SFORCE（對流項中 c^S v^S 已知部分） | (3.43)、(3.53)：θ̂·SFORCE | fshape 2569–2579 算出 fmat4，2633–2635 累積 fk4 的迴圈被註解；formf 完全未使用 fk4 | disabled-by-comment ＋ MISSING |
| FK3（前一步應力項） | (3.45) | 2589–2601、2630–2632、2348/2351 | implemented |
| FIN1、FIN2（慣性項） | (3.48) | 2611、2622、2327/2347 | implemented |
| FSOURCE（Boussinesq 體力） | (3.49)–(3.50) | 2605–2607、2353–2354 | implemented |
| 載荷向量中體力＋表面張力的時間加權 | (3.53)：f^F=θt_t+(1−θ)t_{t−Δt}，FSOURCE 一次 | 2371–2375：`+cfk*dtime` 與 `+(β cfk+(1−β)pfk)*dtime` 兩者都加 | differs（重複計入一次） |
| 罰函數壓力項、單點降階積分 | §3.5 | pressure 2644–2746、dlambda=1e10 | implemented |
| 表面張力 t_x = ∂T/∂x·∂γ/∂T | (3.47) | ftension 2758–2768、formf 2358–2369 | implemented（僅 x 分量，與平面焊道一致） |
| ∂γ/∂T = −0.49e-3（Fe） | 表 7.2 | 2754 | implemented（正係數案例須改此行） |
| 黏度 μ = μ0 exp(E/RT) | (7.3)，T 為絕對溫度 | 2785：`exp(41.4e03/(8.3144*(theta)))`，theta 已減 273 | differs（用了 °C） |
| μ0=0.3699e-3、E^F=41.4e3（Fe） | 表 7.2 | 2783、2785 | implemented |
| 固相視為高黏度流體 | p.9 | 2787 | implemented |
| 流體速度邊界條件 | §2.8 | 2377–2404 | implemented |
| 晶粒成長方向 ∝ ∇T，元素平均 | (2.58)–(2.59)、(3.20) | grow 1944–1952 | partially：1944–1945 缺 `*vjacon` 權重；1947 `dvolume` 算了但未用 |
| 僅在凝固時計算 | §3.3 | treform 1864–1872 | implemented |
| 積分點應變 evalue | (3.34) | 3653–3759 | implemented（3681 `strainzz=0` 宣告後未用） |
| 對流係數、導熱、比熱 | 表 7.3–7.4 | thermo 3976–3995 | implemented（3981：t≥25 s 後 h 增十倍，對應 §8.2.5 快速冷卻） |

## 2. 疑似被移除的行（依可信度排序）

1. **formf 載荷向量缺 SFORCE 項（(3.43)、(3.53)）**。fshape 2569–2579 完整算出 fmat4，2633–2635 把它累積成 fk4 的 `do 270` 迴圈被整段註解，而 formf 的 sf3 組裝（2346–2351）完全沒有 fk4。論文 (3.53) 明寫 FKF 含 θ̂·SFORCE。最可能原貌：2633–2635 未註解，且 2346–2351 各多一續行 `.  +beta*fk4(2*i-1)*dtime` / `.  +beta*fk4(2*i  )*dtime`。這是整個模組裡唯一「算了卻完全沒用」的矩陣。
2. **formf 2325/2330/2335/2340：fk 項缺 θ（beta）加權**。(3.53) 為 θ·fk_t，RHS 的 −(1−θ)FK3 在 2348/2351 有 (1−beta)，LHS 卻是全額 fk，前後不一致；若原本是 `beta*fk(...)*dtime` 則與論文吻合。
3. **formf 2371–2375：體力與表面張力重複計入**。`sf3+=cfk*dtime` 再加 `(β cfk+(1−β) pfk)*dtime`，等於計入 2 倍；(3.53) 只有一次。2373 那一行像是舊版殘留，或原本是別的項（例如 fk4）。
4. **grow 1944–1945 缺 `*vjacon`，1947 的 dvolume 無人使用**。(3.20) 是體積加權平均再除以面積；現況在非平行四邊形元素會偏。因最後有正規化 1950–1952，影響小。
5. **smodulus 無 (7.6) 的 E(T)、μ(T) 多項式**。論文第 7 章明列 B1900+Hf 的溫度相依模數，Fig 5.1 三個溫度的擬合也需要它；程式用常數 E=3e5 MPa、ν=0.3。可能是刻意簡化（註解 3908–3911 自承），也可能是移除。
6. **cwalker 的 theta 未使用、常數與表 7.8 不符**（η3=2000 vs 4794；η6 取 1093 °C 的 4.83e-2；β=1.73e21 vs 1.73e11）。若 β 真是 1e21，Walker 的 dcoeff（3396）幾乎為零，黏塑應變消失。表 7.8 有八個溫度的值，程式只有一組且引數 theta 閒置——很像原本有依溫度內插的區段。
7. **cbodner m0=0.15、m1=0.25 與表 7.7（0.27、1.52）不符；Z0 擬合 8.5e6 vs (7.4) 8.6e6。**
8. **unified 3158 初猜用未初始化的區域 `dstrnp(i)`**，與 (5.24)「初猜為 0」不符；按同副程式的寫法（psigma、pomega 都先由引數複製進區域陣列 3108–3121），原本可能有 `dstrnp(1)=dstrnp1 … dstrnp(4)=dstrnp4` 四行。但 sreform 2837–2840 在呼叫前已把這四個引數清零，故即使補回也等於 0——影響僅限 F77 靜態儲存殘值。
9. **fmodulus 2785 黏度公式用 °C 而非 K**（(7.3)）。這是單位錯誤而非缺行；若 theta 接近 0 °C 會溢位，但只在糊狀區以上呼叫，實務上 T>1500 °C。

## 3. 其他觀察（非缺行）
- sreform 2926 `call smodulus(thetaint,xx,yy)` 的 xx、yy 在本副程式從未賦值（2914–2925 計算行被註解），smodulus 亦不使用 x、y；無害。
- sshape 2074、sreform 2832、smodulus 3912 三處都把 `expcof=1.17e-05` 寫死，common/sconst 中的 expcof 形同常數。
- 回復項 (5.4)–(5.5) 與 Walker 的 ∂η/∂T 熱項在程式中都沒有，但論文 §5.6 的討論與 (5.6) 閉式已隱含不用，列為一致。
- `dstrnzz` 從未被指定，平面應變下為 0 是正確的；若要跑平面應力，(3.27) 下式整段缺。
- thermo 3981 `if(time.ge.25.)convection=484.1` 把 §8.2.5 的快速冷卻案例寫死在程式裡，而非輸入檔參數。
- 固體單位為 MPa（E=3e5）、流體為 Pa（dlambda=1e10）；耦合到熱方程式時 formt 510–531 已乘 1e6 補正。

## 4. 建議
第 1 項（fk4/SFORCE）與第 3 項（重複體力）在動態驗證時會直接影響熔池環流形態（Fig 8.14–8.15）；第 6 項的 β=1e21 會讓 Walker 模型退化為彈性，Fig 8.20(a) 的 Walker 曲線若與 Bodner 明顯不同，即可反證表列的 1.73e11 才是原值。建議恢復順序：1 → 3 → 2 → 6 → 5 → 4。
