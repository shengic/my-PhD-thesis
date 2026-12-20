# Batch 4 source: scans 46-60 -> book pages 75-104
# v0.1  2026-12-19
from mkdocx import *
parts=[]
EQ=lambda n: r'\qquad\qquad (%s)'%n

# ---------------- p.75 ----------------
parts.append(PAGE('75'))
parts.append(r"""
`fluid.out`: This output file contains the following output:

- `fv` velocities of the molten fluid $(v^{F}_{x})_t$ and $(v^{F}_{y})_t$.
- `fstrnxx` xx component of rate of strain of fluid $(\dot{\epsilon}^{F}_{xx})_t$.
- `fstrnyy` yy component of rate of strain of fluid $(\dot{\epsilon}^{F}_{yy})_t$.
- `fstrnxy` xy component of rate of strain of fluid $(\dot{\epsilon}^{F}_{xy})_t$.
- `fsigmaxx` xx component of stress of fluid $(\sigma^{F}_{xx})_t$.
- `fsigmayy` yy component of stress of fluid $(\sigma^{F}_{yy})_t$.
- `fsigmaxx` xy component of stress of fluid $(\sigma^{F}_{xy})_t$.

This file is generated only when id ='all fluid' or id ='mixed'.

`inelastic.out`: This output file contains:

- `strnexx` xx component of elastic strain of solid $(\epsilon^{e}_{xx})_t$.
- `strneyy` yy component of elastic strain of solid $(\epsilon^{e}_{yy})_t$.
- `strnexy` xy component of elastic strain of solid $(\epsilon^{e}_{xy})_t$.
- `strnezz` zz component of elastic strain of solid $(\epsilon^{e}_{zz})_t$.
- `strnpxx` xx component of viscoplastic strain of solid $(\epsilon^{vp}_{xx})_t$.
- `strnpyy` yy component of viscoplastic strain of solid $(\epsilon^{vp}_{yy})_t$.
- `strnpxy` xy component of viscoplastic strain of solid $(\epsilon^{vp}_{xy})_t$.
- `strnpzz` zz component of viscoplastic strain of solid $(\epsilon^{vp}_{zz})_t$.
- `pwork` Plastic Work $(W^{vp})_t$
- `plasticzone` percentage of plastic deformation $\frac{\epsilon^{vp}_{eff.}}{\epsilon^{e}_{eff.}+\epsilon^{vp}_{eff.}}$.

This file is created only when eppath= 'thermoviscoplastic'.

`grow.out`: This output file contains the united vector of the grain growth on the center of the element. (3.21)
"""); parts.append(PB)

# ---------------- p.76 ----------------
parts.append(PAGE('76'))
parts.append(r"""
`error.out`: This output file records the time history time, current cpu-time and error message once an error occurs.

One optional file called "unified.out" will be generated if the cpu-time for determining viscoplastic strain increments of any integrating point exceeds the maximum self-setting cpu-time. That is, if the cpu-time runs continuously in the subroutine unified for more than the allowance set by the user. This would indicate convergence is very difficult to reach. unified.out will gives current informations and terminate the execution.

In addition to the subroutine and function described above, the program invokes three subroutines in IMSL library:

`dl2lsf`: Subroutine which can solve a real symmetric system of linear equations without iterative refinement [1]. This subroutine is utilized to determine the displacement of solid (3.33).

`dl2lrg`: Subroutine which can solve a real general system of linear equations without iterative refinement [1]. This subroutine is utilized to determine molten fluid velocity and temperature ((3.52) and (3.16)).

`divprk`: Subroutine which can solve an initial-value problem for ordinary differential equations using the Runge-Kutta-Verner fifth-order and sixth-order method [2]. This subroutine is utilized to determine backstress $\Omega_{ij}$ (5.44).
"""); parts.append(PB)

# ---------------- pp.77-80 flow charts ----------------
for n,pg,cap in [(1,'77','Figure 6.1: Flow Chart: Main Program'),(2,'78','Figure 6.2: Flow Chart: Subroutine for Temperature'),
                 (3,'79','Figure 6.3: Flow Chart: Subroutine for Solid'),(4,'80','Figure 6.4: Flow Chart: Subroutine for Fluid')]:
    parts.append(PAGE(pg)); parts.append(FIG(f'figs/fig6_{n}.png',cap,width_in=5.6 if n!=4 else 4.6)); parts.append(PB)

# ---------------- p.81 ----------------
parts.append(PAGE('81'))
parts.append(r"""
# Chapter 7  Material Properties

Some data of moving Gaussian Heat source input are list in Table 7.1 and are assumed to be constant. Thermomechanical properties of solid such as density $\rho^{S}$, heat capacity $c^{S}_{p}$ and conductivity $K^{S}$ are list in Table 7.4. In general, heat conductivity might be incorporated with the volume fraction of precipitate and the precipitation dependent thermal conductivity. Further investigation is needed [31]. In our calculation, we assume that the conductivity due to time effect is insignificant and only temperature effects the values of conductivity. Table 7.3 lists variations with temperature, for steel of specific heat $c^{S}_{p}$, coefficient of thermal expansion $\gamma^{S}$ and heat conductivity $k^{S}$. Table 7.4 lists data of density $\rho^{S}$, specific heat $c^{S}_{p}$ and conductivity $K^{S}$ for some metals. In order to present the volume expansion and contraction during melting and solidification respectively, the thermal expansion coefficient ($\gamma^{S}$) is interpolated linearly with the temperature within the transition region such that it fitted the value at pure solid ($\sim 10^{-5}$) and pure fluid ($\sim 10^{-2}$).

For most liquid metals the density can be well represented by a linear equation

$$\rho^{F} = \rho_{o} + (T - T_m)\frac{D\rho^{F}}{DT} \qquad \frac{kg}{m^{3}\,{}^{\circ}K}""" + EQ('7.1') + r"""$$

where $\rho_{o}$ represent the reference density, $T_m$ is the initial melting temperature, $\frac{D\rho^{F}}{DT}$ is the coefficient associated with temperature. Table 7.5 lists several data regarding this properties as well as temperature dependent specific heat $c^{F}_{p}$ and conductivity $K^{F}$.
"""); parts.append(PB)

# ---------------- p.82 ----------------
parts.append(PAGE('82'))
parts.append(r"""
The surface tension can be represented over temperature ranges of usual interest by the linear equation

$$\gamma_{t} = \gamma_{o} + (T - T_m)\left(\frac{\partial \gamma_{t}}{\partial T}\right)""" + EQ('7.2') + r"""$$

where $\gamma_{o}$ is the reference surface tension and $\frac{D\gamma_{t}}{DT}$ is the surface tension temperature coefficient. The viscosity of liquid metals may be written as

$$\mu^{F} = \mu^{F}_{o}\exp\left(\frac{E^{F}}{RT}\right) \qquad (Pa)""" + EQ('7.3') + r"""$$

where $\mu_{o}$ and $E^{F}$ are constants and $R$ is the gas constant, $8.3144\frac{J}{{}^{\circ}K\,mol.}$. Table 7.2 lists some of the data.

Table 7.6 lists constants used for Bodner-Partom constitutive equation. Temperature dependent variables $n$ and $Z_{o}$ are also given in Table 7.7, which can be fitted as [44]

$$Z_{o} = \begin{cases} 2700 & MPa,\ T \le 838^{\circ}K \\ -4950 + \frac{8.6\times 10^{6}}{T} & MPa,\ T \ge 838^{\circ}K \end{cases}""" + EQ('7.4') + r"""$$

$$n = \begin{cases} 1.055 & \text{for } T \le 863.4^{\circ}K \\ -1.0524 + \frac{2394.74}{T} & \text{for } \ge 863.4^{\circ}K \end{cases}""" + EQ('7.5') + r"""$$

Table 7.8 also lists material constants used for Walker constitutive equation for B1900+Hf steel [44].

Table 7.9 provides Young's moduli and poission's ratios of some metals [7]. From [44], for B1900+Hf steel, the temperature dependent Young's modulus and shear modulus are given as

$$\begin{aligned}
E^{S} &= 1.9887\times 10^{5} + 16.78T - 0.1034T^{2} + 1.143\times 10^{-5}T^{3}\ (MPa),\quad T\ in\ {}^{\circ}C \\
\mu^{S} &= 8.65\times 10^{4} - 17.58T + 2.321\times 10^{-2}T^{2} - 3.464\times 10^{-5}T^{3}\ (MPa), \\
&\quad T\ in\ {}^{\circ}C """ + EQ('7.6') + r"""
\end{aligned}$$
"""); parts.append(PB)

# ---------------- p.83 Tables 7.1, 7.2 ----------------
parts.append(PAGE('83'))
parts.append(r"""
Table 7.1: Data of Moving Gaussian Heat Source

| Voltage $V$ | Current $I$ | Efficiency $\eta_q$ | Power $\eta_q IV$ Watt | Welding Speed $v\ \frac{m}{sec.}$ | Heat Radius $r_b$ m | Ref. |
|:--|:--|:--|:--|:--|:--|:--|
| 28 | 380 | 0.67 | 7129 | 5.08 ×10^−3^ | 5.56 ×10^−3^ | [60] |
| – | – | – | 100 | 5.00 ×10^−3^ | 1.00 ×10^−3^ | [20] |
| – | 100 | – | 836 | 3.00 ×10^−3^ | 6.5 ×10^−2^ | [67] |
| 20 | 220 | 0.67 | 2948 | 5.08 ×10^−3^ | 5.56 ×10^−3^ | [61] |
| 11 | 100 | – | 836 | 5.50 ×10^−3^ | 2.00 ×10^−3^ | [41] |

Table 7.2: Surface Tension and Viscosity of Liquid Metals

| Metal | Melting T $T_m$ (°C) | Surface tension $\gamma_o$ ($\frac{N}{m}\times 10^{-3}$) | Surface tension $\frac{\partial\gamma_t}{\partial T}$ ($\frac{N}{m\,{}^{\circ}K}\times 10^{-3}$) | Viscosity $\mu^{F}_{o}$ ($\frac{N\,sec.}{m^{2}}\times 10^{-3}$) | Viscosity $E^{F}$ ($\frac{J}{mole}\times 10^{3}$) |
|:--|:--|:--|:--|:--|:--|
| Al | 660 | 914 | -0.35 | 0.1492 | 16.5 |
| Cr | 1875 | 1700 | (-0.32) | – | – |
| Cu | 1083 | 1285 | -0.13 | 0.3009 | 30.5 |
| Fe | 1536 | 1872 | -0.49 | 0.3699 | 41.4 |
| Mg | 651 | 559 | -0.35 | 0.0245 | 30.5 |
| Ni | 1454 | 1778 | -0.38 | 0.1663 | 50.2 |
| Ti | 1685 | 1650 | (-0.26) | – | – |
| 6061 Al | – | -0.35 | – | – | – |

*Source* : Baumeister et al., [7].
"""); parts.append(PB)

# ---------------- p.84 Table 7.3 ----------------
parts.append(PAGE('84'))
rows73=[('C 0.06, Mn 0.4','',[('RT','–','–','65.3'),('100','482','12.62','60.3'),('200','520','13.08','54.9'),('400','595','13.83','45.2'),('600','754','14.65','36.4'),('800','875','14.72','28.5'),('1000','–','13.79','27.6')]),
 ('C 0.08, Mn 0.31','',[('RT','–','–','51.9'),('100','482','12.19','57.8'),('200','523','12.99','51.1'),('400','595','13.91','45.6'),('600','741','14.68','36.8'),('800','960','14.79','28.5'),('1000','–','13.49','27.6')]),
 ('C 0.23, Mn 1.51','*En14, 150M19*',[('RT','–','–','46.1'),('100','477','11.89','46.1'),('200','511','12.68','44.8'),('400','590','13.87','39.8'),('600','741','14.72','34.3'),('800','821','12.11','26.4'),('1000','–','13.67','27.2')]),
 ('C 0.23, Mn 0.6','*En3, 060A22*',[('RT','–','–','51.9'),('100','486','12.18','51.1'),('200','520','12.66','49.0'),('400','599','13.47','42.7'),('600','749','14.41','35.6'),('800','950','12.64','26.0'),('1000','–','13.37','27.2')])]
t=['Table 7.3: Temperature Dependent Thermal Properties of Steels','',
   r'| Material and composition % | $T$ (°C) | $c^{S}_{p}$ ($\frac{J}{Kg\,{}^{\circ}K}$) | $\gamma^{S}$ ($10^{-6}\frac{1}{{}^{\circ}K}$) | $K^{S}$ ($\frac{W}{m\,{}^{\circ}K}$) |','|:--|:--|:--|:--|:--|']
for comp,name,data in rows73:
    for i,(T,cp,g,k) in enumerate(data):
        lab=(comp+(' '+name if name else '')) if i==0 else ''
        t.append(f'| {lab} | {T} | {cp} | {g} | {k} |')
t.append(''); t.append('*Source* : Baumeister et al., [7].')
parts.append('\n'.join(t)); parts.append(PB)

# ---------------- p.85 Table 7.4 ----------------
parts.append(PAGE('85'))
rows74=[('**Aluminum**','','','',''),('Duralumin','94-96 Al, 3-5 Cu, trace Mg','2787','833','164'),('silumin','87 Al, 13 Si','2659','871','164'),
('**Copper**','','','',''),('Aluminum bronze','95 cu, 5 Al','8666','410','83'),('Bronze','75 Cu, 25 Sn','8666','343','26'),('Red brass','85 Cu, 9 Sn, 6 Zn','8714','385','61'),
('Brass','70 Cu, 30 Zn','8522','385','111'),('German silver','62 Cu, 15 Ni,22 Zn','8618','394','24.9'),('Constantan','60 Cu, 40 Ni','8922','410','22.7'),
('**Iron**','','','',''),('Cast iron','≃ 4 C','7272','420','52'),('Wrought iron','0.5 CH','7849','480','59'),
('**Steel**','','','',''),('Carbon Steel','1 C','7801','473','43'),('','1.5 C','7753','486','36'),
('Chrome Steel','1 Cr','7865','460','61'),('','5 Cr','7833','460','40'),('','10 Cr','7785','460','31'),
('Chrome nickel steel','15 Cr, 10 Ni','7865','460','19'),('','20 Cr, 15 Ni','7833','460','15.1'),
('Nickel steel','10 Ni','7945','460','26'),('','20 Ni','7993','460','19'),('','40 Ni','8169','460','10'),('','60 Ni','8378','460','19'),
('Nickel chrome steel','80 Ni, 15 C','8522','460','17'),('','40 Ni, 15 C','8073','460','11.6'),
('Manganese steel','1 Mn','7865','460','50'),('','5 Mn','7849','460','22'),
('Silicon steel','1 Si','7769','460','42'),('','5 Si','7417','460','19'),
('Stainless steel','Type 304','7817','461','14.4'),('','Type 347','7817','461','14.3'),
('Tungsten steel','1 W','7913','448','66'),('','5 W','8073','435','54')]
t=['Table 7.4: Thermal Properties of Metals','',
   r'| Metal | Composition (%) | $\rho^{S}$ ($\frac{kg}{m^{3}}$) | $c^{S}_{p}$ ($\frac{J}{kgK}$) | $K^{S}$ ($\frac{W}{mK}$) |','|:--|:--|:--|:--|:--|']
t+=[f'| {a} | {b} | {c} | {d} | {e} |' for a,b,c,d,e in rows74]
t+=['', '*Source* : Eckert and Drake, [23].','',
    '*(Transcription note: in the printed table the numeric columns are shifted one line below their composition labels; they are re-aligned here by composition.)*']
parts.append('\n'.join(t)); parts.append(PB)

# ---------------- p.86 Table 7.5 ----------------
parts.append(PAGE('86'))
rows75=[('Al','660','2385','-0.28','','',''),('','','','','660','1080','94.03'),('','','','','700','1080','95.37'),('','','','','800','1080','95.71'),('','','','','900','1080','102.05'),('','','','','1000','–','105.35'),
('6061 Al','652','2700','–','–','–','–'),
('Cr','1875','6280','-0.3','','',''),('','','','','(1903)','(380)','–'),
('Cu','1083','8000','-0.801','','',''),('','','','','1083','495','165.6'),('','','','','1100','495','166.1'),('','','','','1200','495','170.1'),('','','','','1400','495','176.3'),('','','','','1600','495','180.4'),
('Fe','1536','7015','-0.883','','',''),('','','','','1536','(795)','–'),
('Mg','651','1590','-0.2647','','',''),('','','','','650','(1360)','78'),('','','','','700','(1360)','81'),('','','','','800','(1360)','88'),('','','','','1000','(1360)','100'),
('Ni','1454','7905','-1.16','','',''),('','','','','1454','620','–'),
('Ti','1685','4110','-0.702','','',''),('','','','','1685','(700)','–')]
t=['Table 7.5: Physical Properties of Liquid Metals','',
   r'| Metal | Melting T $T_m$ (°C) | Density $\rho^{F}_{o}$ ($\frac{kg}{m^{3}}$) | $\frac{\partial\rho^{F}}{\partial T}$ ($\frac{kg}{m^{3}K}$) | T $T$ (°C) | specific heat $c^{F}_{p}$ ($\frac{J}{kgK}$) | conductivity $K^{F}$ ($\frac{W}{mK}$) |','|:--|:--|:--|:--|:--|:--|:--|']
t+=['| '+' | '.join(r)+' |' for r in rows75]
t+=['', '*Source* : Baumeister et al., [7]']
parts.append('\n'.join(t)); parts.append(PB)

# ---------------- p.87 Tables 7.6, 7.7 ----------------
parts.append(PAGE('87'))
rows76=[('Ti','10^4^','1.00','1150','1400','0.087'),('Cu','10^4^','7.50','63','250','0.13'),('Cu at 550°*C*','10^4^','1.20','16','250','2.50'),('Al at 220°*C*','10^4^','1.43','39','220','5.00'),
('Al 2024-0','10^4^','10.','90','200','0.22'),('René at 650°*C*','10^4^','3.20','1680','2200','0.37'),('IN-100 at 732°*C*','10^4^','0.70','6300','7000','0.37'),
('Inconel 718 at 650°*C*','10^4^','1.17','3130','4140','0.024'),('Inconel 718 at 593°*C*','10^4^','0.813','4603','6183','0.01747'),('Hastelloy-X','10^4^','1.00','1200','2000','0.02'),
('B1900 +Hf','10^4^','1.05','2700','3000','0.14'),('Al 6061-T6','10^8^','5.00','450','550','0.12'),('1020 Steel','10^8^','4.00','640','930','0.03'),('HY-100 Steel','10^8^','1.2','2400','3550','0.01'),
('Al 7039-T851','10^8^','5.00','450','790','0.035'),('RMI-40','10^4^','1.00','1150','1400','1.00')]
t=['Table 7.6: Constants of Bodner-Partom Constitutive Equation','',
   r'| Metal | $D_o$ ($\frac{1}{sec.}$) | $n$ | $Z_o$ MPa | $Z_1$ MPa | m ($\frac{1}{MPa}$) |','|:--|:--|:--|:--|:--|:--|']
t+=['| '+' | '.join(r)+' |' for r in rows76]
t+=['', '*Source* : Bodner [11], Rajendran, et al., [51].','',
    'Table 7.7: Temperature Dependent Constants of Bodner-Partom Constitutive Equation for B1900+Hf Steel','',
    '| Temperature °C | $n$ | $Z_o$ MPa |','|:--|:--|:--|','| ≤ 760 | 1.055 | 2700 |','| 871 | 1.030 | 2400 |','| 982 | 0.850 | 1900 |','| 1093 | 0.700 | 1200 |','',
    r'$D_o = 1\times 10^{4}\ \frac{1}{second}$', '', r'$m_o = 0.27\ \frac{1}{MPa}$', '', r'$m_1 = 1.52\ \frac{1}{MPa}$', '', r'$\alpha_o = 0.0034$', '', r'$Z_1 = 3000\ MPa$', '',
    '*Source* : Lindholm, et al., [44].']
parts.append('\n'.join(t)); parts.append(PB)

# ---------------- p.88 Tables 7.8, 7.9 ----------------
parts.append(PAGE('88'))
rows78=[('21','12.4','1.73 × 10^11^','2.41 × 10^6^','4794','0.'),('427','12.4','1.73 × 10^11^','2.41 × 10^6^','4794','0.'),('538','12.4','1.73 × 10^11^','2.41 × 10^6^','4794','0.'),
('649','12.4','3.862 × 10^10^','8.27 × 10^5^','1714','0.'),('760','13.8','2.550 × 10^10^','8.27 × 10^5^','1880','0.'),('871','16.6','5.50 × 10^12^','2.36 × 10^6^','621.2','8.73 × 10^−4^'),
('982','13.8','4.20 × 10^10^','9.65 × 10^4^','400.0','4.29 × 10^−4^'),('1093','9.0','5.57 × 10^9^','2.36 × 10^4^','278.7','4.83 × 10^−2^')]
rows79=[('Cast steel','1.97','0.265'),('Cold-rolled steel','2.03','0.287'),('Stainless steel 18-8','1.90','0.305'),('All other steels, including high-carbon, heat treated','1.97 - 2.07','0.283 - 0.292'),
('Cast iron','0.93 - 1.45','0.211 - 0.299'),('Malleable iron','1.63','0.271'),('Cooper','1.08','0.355'),('Brass, 70-30','1.10','0.331'),('Cast brass','1.00','0.357'),('Tobin bronze','0.95','0.359'),
('Phosphor bronze','1.10','0.350'),('Aluminum alloys, various','0.68 - 0.71','0.330 - 0.334'),('Monel metal','1.72','0.315'),('Inconel','2.13','∼ 0.410'),('Z-nickel','2.07','∼ 0.363'),
('Berylium copper','1.17','∼ 0.21'),('Elecktron (magnesium alloy)','0.43','0.281'),('Titanum (99.0 Ti), annealed bar','1.03 - 1.10','-')]
t=['Table 7.8: Temperature Dependent Constants of Walker Constitutive Equation for B1900+Hf','',
   r'| Temperature °C | $D_1$ MPa | $\beta$ MPa | $\eta_2$ MPa | $\eta_3$ | $\eta_6$ |','|:--|:--|:--|:--|:--|:--|']
t+=['| '+' | '.join(r)+' |' for r in rows78]
t+=['', r'$D_2 = 0\ MPa$', '', r'$\eta_5 = 0.3117$', '', r'$\eta_7 = 0.$', '', r'$\dot{R}_o = 1\times 10^{-4}\ \frac{1}{sec.}$', '', '*Source* : Lindholm, et al., [44].','',
    "Table 7.9: Young's Moduli and Poisson's Ratios of Metals",'', r'| Metal | $E^{S}$ ($\times 10^{5}MPa$) | $\nu^{S}$ |','|:--|:--|:--|']
t+=['| '+' | '.join(r)+' |' for r in rows79]
parts.append('\n'.join(t)); parts.append(PB)

# ---------------- p.89 ----------------
parts.append(PAGE('89'))
parts.append(r"""
# Chapter 8  Case Studies and Some Results

Even though the welding model described in chapter 2 can be generalized to three dimension in a relatively straight forward way a two dimensional approach, in view of the cpu-time economy, is a reasonable compromise in that it is expected to disclose the salient features of the physical phenomena involved. Table 8.1 shows cpu-time comparisons in different sample calculations and different computer systems. Fig. 8.1 shows the geometry of the weldment. Two choices of the plane to be analyzed might be made; one being the plane parallel to the traveling welding source ($yz-$ plane), the other is the plane perpendicular to it ($xy$–plane). In our analysis we chose the latter for the following reasons:

- The primary reason is the fact that the residual stress in the perpendicular plane is the most important one, since the integrity of the welding seam is directly related to it. For a weld for which the length is much longer than the width, as usually is the case, the variations in the temperature and the stresses can be analyzed in a representative $xy$–plane, thus a two-dimensional model becomes appropriate.

- On the other hand, to choose $yz$–plane involves an unacceptable amount of fine meshing all along the welding line since the heat source moves along this line. Although a moving fine mesh for the application to a moving heat source has been suggested [42], the effect in the computational algorithms becomes excessive and cannot be justified when weighed against the results obtainable. Furthermore, to analyze the planes parallel to the welding line a
"""); parts.append(PB)

# ---------------- p.90 ----------------
parts.append(PAGE('90'))
parts.append(r"""
three-dimensional approach is required since the size of the source is usually small when compared to the width of the specimen to be welded.

Thus, we chose a particular plane ($xy$ plane) with 2($cm$) width ($x$) ×1($cm$) depth ($y$), shown in Fig. 8.1. Due to high energy input, drastic changes of the thermomechanical activities are expected in the welding zone, a refined mesh is necessary in this area. Assuming two identical materials are being welded, only one side needs to be analyzed due to symmetry. Fig. 8.2 indicates the geometry of the finite element mesh used in the analysis. Upper left corner is assumed to be the welding zone. The total number of node is 225, and the total number of element is 196. Initially, the whole material is solid and the temperature is uniform ($T = 300^{\circ}K$). A heat source starts to travel from $z_o = -0.02\ m$ along $+z$ direction with the following description of the moving Gaussian heat:

$$\begin{aligned}
&\text{Voltage : } V = 25\ Volt \\
&\text{Current : } I = 220\ A \\
&\text{Heat efficiency: } \eta_q = 0.67 \\
&\text{Maximum heat: } q_{max} = \eta IV = 3685\ Watt \\
&\text{Welding velocity : } v = 0.002\frac{m}{sec.} \\
&\text{Beam radius : } r_b = 0.006\ m """ + EQ('8.1') + r"""
\end{aligned}$$

Fig. 8.3 represents a three dimensional plot of Gaussian heat distribution on $y = 0\ m$ surface. The surrounding area $x = 0.02\ m$, $y = 0\ m$ and $y = -0.01\ m$ will be subjected air cooling (convection and radiation), the surface $y = 0\ m$ is the only surface which will receives different amount of heat input from the moving Gaussian power. Due to symmetry, no heat flux flows across the surface $x = 0\ m$. In our calculation the thermal properties are given as

$$\begin{aligned}
&\text{Conductivity of the solid phase:} K^{S} = 46.1\frac{W}{m\,{}^{\circ}K} \\
&\text{Conductivity of the fluid phase:} K^{S} = 27.2\frac{W}{m\,{}^{\circ}K}
\end{aligned}$$
"""); parts.append(PB)

# ---------------- p.91 ----------------
parts.append(PAGE('91'))
parts.append(r"""
$$\begin{aligned}
&\text{Density of the solid phase:} \rho^{S} = 7850\frac{Kg}{m^{3}} \\
&\text{Density of the fluid phase:} \rho^{F} = (7015 - (T - 1535)\ 883)\frac{Kg}{m^{3}}\ (T\ \ in\ \ {}^{\circ}C) \\
&\text{Specific Heat of the solid phase:} c^{S}_{p} = 477\frac{J}{Kg\,{}^{\circ}K} \\
&\text{Specific Heat of the fluid phase:} c^{F}_{p} = 795\frac{J}{Kg\,{}^{\circ}K} \\
&\text{Convection coefficient : } h_c = 48.41\frac{W}{m^{2}\,{}^{\circ}K} \\
&\text{Emissivity : } \varrho = 0.79 """ + EQ('8.2') + r"""
\end{aligned}$$

## 8.1  Study 1: Solid Model

In this section, we assume all the material remains solid regardless of the melting temperature.

### 8.1.1  Temperature

The Gaussian heat will arrive at the origin $x = y = z = 0\ m$ at $t = 10$ second. Before the heat source arrives at the origin, the material has been preheated and thus it increases its temperature. Figs. 8.4 and 8.5 show the temperature distributions along $x = 0\ m$ and $y = 0\ m$ during heating and cooling respectively. The gradient of the temperature near the origin is observed to be zero and is due to the absence of heat flux across the symmetric boundary. The temperature is a maximum at the origin and falls off smoothly toward edges. Since the material needs time to absorb the heat input, the highest temperature at the origin always appears after the heat source has passed. Thus, even at $t = 10$ second when the heat source is at the origin, the maximum temperature is not the highest comparing with others in different time intervals. Instead, the highest temperature throughout the whole welding process appears between $t = 12$ second and $t = 13$ second. Fig. 8.6 shows the temperature field at $t = 13$ second the maximum temperature is about $2306^{\circ}K$. As the heat source travels away, the heat
"""); parts.append(PB)

# ---------------- p.92 ----------------
parts.append(PAGE('92'))
parts.append(r"""
flux diffuses into the whole material. Thus the temperature gradually becomes more homogeneous. In addition, convection and radiation take place such that the whole temperature field decreases monotonically to the ambient temperature.

Since the heat loss due to air cooling is rather small, we artificially increase the value of convection coefficient $h_c$ about 10 times in order to save the computation time.

### 8.1.2  Stress in a Thermoelastic Solid

Since the length $z$ is relatively large comparing with the depth ($x$) and ($y$), we treat the deformation as a plane strain problem. In this subsection, we give a test run to ensure the program works properly assuming the material to be thermoelastic.

It is known that if a material is homogeneously heated and without constrained (no displacement prescribed), the material will be free of stress. But in the welding process, the material is subjected not only to constrains but also to high gradients of inhomogeneous heat input thus high stress state is expected. In our analysis, we assume traction free on the surface $x = 0.02\ m$ and $y = 0\ m$. Due to symmetry, on the surface $x = 0\ m$, we assume that the $y$ direction to be traction free and $x$ direction to be fixed. On the bottom surface $y = -0.01\ m$, we assume traction free in the $x$ direction and fixation in the $y$ direction, that is,

$$\begin{aligned}
t^{S}_{x} = 0, &\qquad t^{S}_{y} = 0, &\qquad y = 0\ m \\
t^{S}_{x} = 0, &\qquad t^{S}_{y} = 0, &\qquad x = 0.02\ m \\
u^{S}_{x} = 0, &\qquad t^{S}_{y} = 0, &\qquad x = 0\ m \\
t^{S}_{x} = 0, &\qquad u^{S}_{y} = 0, &\qquad y = -0.01\ m """ + EQ('8.3') + r"""
\end{aligned}$$
"""); parts.append(PB)

# ---------------- p.93 ----------------
parts.append(PAGE('93'))
parts.append(r"""
The material properties are given as

$$\begin{aligned}
&\text{Young's modulus : } E^{S} = 3\times 10^{5} \\
&\text{Poisson ratio : } \nu^{S} = 0.3 """ + EQ('8.4') + r"""
\end{aligned}$$

Since the weldment is subjected to inhomogeneous heat, the region at high temperature expands while the surrounding region does not, thereby exerts a compression on the former. As a result, the region at high temperature is subjected to a compressive stress ($\sigma^{S}_{xx}$ and $\sigma^{S}_{yy}$) while the region at lower temperature, a tensile stress. The temperature gradually tends to be uniform, releasing the constraint existed in the material. Since we assume that the material responds elastically, the stress is released and tends to zero as the temperature reaches the ambient temperature. Fig. 8.7 (b) shows the stress component $\sigma^{S}_{xx}$ in the depth ($x = 0$). Higher compressive stress is found at the origin at about $t = 10$ second (Fig. 8.4). As expected, due to equilibrium requirement, the normal stress component $\sigma^{S}_{xx}$ across the depth profile shows a balance by itself. That is, the area integration under the stress $\sigma^{S}_{xx}$ curve vanishes.

In Fig. 8.7 (a) dips of stress near the origin at $t = 5, 10$ second are observed which can be interpreted as follows. The stress is generated due not only to the temperature but also the temperature gradient. Observing from the temperature distribution in Figs. 8.4 (a) and 8.5 (a) along the welding surface the temperature is the highest around the origin and decreases toward the edge. On the contrary, the temperature gradient it is nearly zero around the origin and increases and then decreases toward the edge. Combining these two effects cause the stress to have a local maximum/minimum around the origin. The largest compressive stress appears at the origin and it falls off gradually. After the welding process has been completed, cooling introduces tensile stress in the material. For the same reason, at $t = 20, 30$ *secs*. lower tensile stress are observed (Fig. 8.7 (a)). After the
"""); parts.append(PB)

# ---------------- p.94 ----------------
parts.append(PAGE('94'))
parts.append(r"""
temperature returns to the ambient, the stress disappears completely. In Fig. 8.8, solid line shows the stress component $\sigma^{S}_{xx}$ vs. temperature at the origin and the material far from the welding region. For example, at $x = 0.01\ m$, $y = 0.0066\ m$, (Fig. 8.8, dashed line ) the material is initially subjected to a tensile stress. Finally its stress is also disappeared.

As the temperature drops back to the ambient, the stress vanishes. Fig. 8.10 (a) shows the calculated residual stress for the thermoelastic material. The residual stress magnitude is around $10^{-3} \sim 10^{-4}\ MPa$ which is practically zero, as it should be. This sample calculation gives somewhat a check on the program.

### 8.1.3  Stress in a Thermoviscoplastic Solid

As the weldment during processing is subjected to a stress beyond the elastic limit, the material undergoes plastic deformation. Consequently, there would be residual stress in the material. In this section, the material is assumed to be pure solid and follow the Bodner-Partom constitutive equation. The material properties are given as follows:

$$\begin{aligned}
D_o &= 1\times 10^{4}\ \frac{1}{sec.} \\
n &= 1.05 \\
Z_o &= 2700\ MPa \\
Z_1 &= 3000\ MPa \\
m_o &= 0.15 \\
m_1 &= 0.25 \\
\alpha_o &= 0.0034 """ + EQ('8.5') + r"""
\end{aligned}$$

As shown in Fig. 8.11 in the early stage of welding (before $t = 5$ second ) the stresses are in the elastic range and they are identical to those of the thermoelastic solid. At $t = 10$ second due to the high compressive stress, the material
"""); parts.append(PB)

# ---------------- p.95 ----------------
parts.append(PAGE('95'))
parts.append(r"""
becomes plastic (Fig. 8.9 (b)). Therefore, the stress around the origin is lower in its magnitude compared to that in elastic material. The material at high temperature being compressed, suffers a permanent contraction. On the other hand, the material at lower temperature remains elastic and is under tensile stress. As the temperature drops ( $t = 15$ second) tensile stress is developed around the origin. It reachs a maximum at about $t = 20$ second. At $\infty$ second the residual stress distribution is shown to be tensile across the whole width with a maximum located away from the origin. (Figs. 8.10 (b) and 8.11).

To present the extent of plasticity contour plots of constant ratio of effective plastic strain $\epsilon^{vp}_{eff.}$ to the sum of effective elastic and plastic strains $\epsilon^{vp}_{eff.} + \epsilon^{e}_{eff.}$ are shown in Fig. 8.12 (a). As can be seen at 10 second, part of the cross section was totally elastic. At 20 second the region near the origin has 85% of the effective strain is plastic. Unloading took place in the region near the origin and loading where it is remote, at 30 second. It appears as conditions resume to the ambient there was a uniform distribution of plastic strain. Fig. 8.12 (b) shows the distribution of the plastic work ($\int_{0}^{t}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij}dt$ in $MPa$) over the cross section normal to the welding line in time sequence. The region nearest to the heat source shows the largest amount of plastic work done during processing.

**A Comparison between Bodner-Partom and Walker Model**

A comparison study was made by using Walker model with the material properties given as:

$$\begin{aligned}
D_1 &= 12.4\ MPa \\
D_2 &= 0\ MPa \\
\beta &= 1.73\times 10^{21}\ MPa
\end{aligned}$$
"""); parts.append(PB)

# ---------------- p.96 ----------------
parts.append(PAGE('96'))
parts.append(r"""
$$\begin{aligned}
\eta_2 &= 2.41\times 10^{6}\ MPa \\
\eta_3 &= 2000 \\
\eta_4 &= 0. \\
\eta_5 &= 0.3117 \\
\eta_6 &= 4.83\times 10^{-2} \\
\eta_7 &= 0. \\
\dot{R}_o &= 1\times 10^{-4}\ \frac{1}{sec.}
\end{aligned}$$

Fig. 5.1 shows the stress–strain curves for Bodner-Partom and Walker models at three different temperatures. Fig. 8.20 (a) shows the comparison of the stress $\sigma^{S}_{xx}$ vs. the temperature computed by using two models. The magnitude calculated from Walker model is slightly lower than that of Bodner-Partom model. This is probably due to Bauchinger effect which is absent in Bodner-Partom model. However it appears possible to take into account of this effect by choosing a suitable power $n$. Also, Note that in simulating the welding process, cpu-time consumption in using Walker model is about three times of that in using Bodner-Partom model. In our experience, Bodner-Partom model seems to be more efficient than Walker model for iteration purpose.

## 8.2  Study 2: Solid-Fluid Model

In this study, we assume the material melts where the temperature reaches beyond the melting point. The solid phase is assumed to behave thermoviscoplastically while the molten fluid behaves as a thermoviscous incompressible fluid.

Due to the high strain rate near the molten/solidified boundaries, large amount of cpu-time is required for iteration for Walker constitutive equation. Therefore
"""); parts.append(PB)

# ---------------- p.97 ----------------
parts.append(PAGE('97'))
parts.append(r"""
only Bodner-Partom constitutive equation is used in describing the thermoviscoplastic solid. Note that the material properties such as $E^{S}, \mu^{S}, Z_o, n$, are set to be temperature dependent and follow (7.6),(7.4) and (7.5).

### 8.2.1  Temperature

Since the conductivity of the molten fluid is less than that of the solid, the temperature calculated by this model will be higher comparing with the previous case. Fig 8.13 (a) shows the temperature profile across the width. At about $t = 10$ second, the maximum temperature reaches about $2500^{\circ}K$ at the origin. Melting and solidification occurs between $t = 10$ second and $t = 15$ second. During melting and solidification, higher temperature and its sharper gradient variation are observed due to lower conductivity of molten fluid comparing with that of solid.

### 8.2.2  Molten Fluid Flow

The viscosity and surface tension temperature coefficient of molten fluid are given as

$$\begin{aligned}
\mu^{F} &= 0.3699\exp\left(\frac{41.4\times 10^{3}}{8.3144T}\right)\qquad Pa \\
\frac{\partial\gamma_t}{\partial T} &= -0.419\times 10^{-3}\frac{Kg}{sec^{2}\,{}^{\circ}K} """ + EQ('8.6') + r"""
\end{aligned}$$

Since the surface tension temperature coefficient is negative, the driving force (surface tension) tends to push the molten fluid to flow outwardly and away from the origin. Fig. 8.14 (a) show the circulatory motion of the molten fluid during melting and solidification in time sequence. The so called Marangoni flow travels in outward, downward, backward and upward directions to complete the circulation. When it travels outwardly, the molten fluid at higher internal energy flows to the molten boundary. Since the solid phase on the boundary absorbs
"""); parts.append(PB)

# ---------------- p.98 ----------------
parts.append(PAGE('98'))
parts.append(r"""
the energy and turns into fluid phase, the molten pool on the welding surface is widened. In addition, since the internal energy of the molten fluid has been reduced at this point, it prevents the melting penetrates when it continues to flow downwardly.

A very small addition of surface active elements such as $S, O$ and $Se$ will change the sign of surface tension temperature coefficient [40, 39, 41, 19] and reverse the direction of molten fluid. Thus, by simply changing the sign of the coefficient, the molten fluid will bring material with higher internal energy downward, resulting in a deeper penetration. In addition, since the surface fluid motion is inward, this will narrow down the molten region. Fig. 8.15 (a) shows the fluid motion, using positive surface tension temperature coefficient. Since the convective molten flow affects the temperature distribution, different flow circulation should result in different shape of the molten pool.

### 8.2.3  Shape of the Molten Pool

Since we assume that the solid and the fluid phase could co-exist in a range of temperature, contour plots of the volume fraction of the solid offers a means of presenting the shape of the molten pool as well as the transition region. Applying a negative surface tension temperature coefficient, molten fluid flows in clockwise direction and the molten pool tends to develop only along the width instead of in the depth direction. Figs. 8.14 (b) indicate the contour plots of the solid volume fractions at different time sequences. It can be seen that at $t = 13$ second when the temperature reaches the maximum, the corresponding area of molten zone is also the maximum. The molten pool shrinks back as it solidifies and the solidification is completed at $t = 15$ second.

As shown in Fig. 8.15 (a), by applying positive surface tension temperature
"""); parts.append(PB)

# ---------------- p.99 ----------------
parts.append(PAGE('99'))
parts.append(r"""
coefficient, the molten fluid flows counterclockwise and causes the molten pool to penetrate. Fig. 8.15 (b) shows the volume fraction of the solid at different time sequences. Note that at $t = 13$ second the molten pool is deeper, indicating a full penetration. Two photomicrographs given in Figs. 8.14 and 8.15 represent the final molten pool shapes effected by negative (low-sulfur steel) and positive (high-sulfur steel) surface tension temperature coefficients respectively. The contour plots shown at $t = 14$ second, indicating the maximum molten pool shapes, quantitatively agree with the experiments.

### 8.2.4  Stress

Fig. 8.18 (a) shows the normal stress $\sigma^{S}_{xx}$ in the direction perpendicular to the welding direction (along the width). At 10 second, due to the intensive heating near the origin, the compressive stress induced by the thermal expansion of the material takes a dip because of softening. At 15 second it is seen that the stress was reduced to zero as melting begins in the region next to the heat source. The stress stays to be compressive in the remaining part of the cross section. At 20 second solidification was underway, the volumetric contraction causes the stress to become tensile over the whole region. The maximum residual tensile peak appears near the final outer boundary of the molten region. Note that this is a region which is last to solidify and is suffers the most contraction.

Fig. 8.18 (b) is the stress distribution $\sigma^{S}_{xx}$ along the depth of the plate. At 5 second the stress was compressive near the surface and tensile away from it. The stresses are in self equilibrium by necessity. Between 10 second and 15 second the stress near the heat source vanished. Afterwards, solidification take place and the stress was reverted to tensile near surface and compressive far away. The maximum residual tensile appears to occur somewhere below the surface. A quantitative description of this type of stress distribution was given by Weiner,
"""); parts.append(PB)

# ---------------- p.100 ----------------
parts.append(PAGE('100'))
parts.append(r"""
J. H. and Boley, B. A. [66].

Fig. 8.19 shows a simulation set of plots as Fig. 8.18 except this simulation is for a deeper penetration by using a positive surface tension temperature coefficient. It is shown that the solidification of narrower but deeper molten pool resulted in the maximum tensile $\sigma^{S}_{xx}$ being shifted toward the origin.

### 8.2.5  Phase Transformation

Due to the high heat input the weldment reaches temperatures above the phase transformation temperature ($T_a = 870^{\circ}C$) and thus we assume that the whole material is made of austenite. Phase transformation occurs at about $t = 27$ second during cooling. Since the cooling rate on the outside boundaries $x = 0.02\ m, y = 0\ m$ and $y = -0.01\ m$ is faster than of inside $x = 0\ m$, austenite along the outside boundaries (especially along $x = 0.02\ m$) is first transformed. Fig. 8.21 shows the contour plots of the austenite distribution. As cooling continues, the percentage of austenite is gradually transformed until it vanishes. In Fig. 8.22, at $t = 27$ second ferrite is generated around the outside boundaries. At $t = 29$ second ferrite reaches its saturated value except a small portion at the center of the inside boundary. Similarly, pearlite distribution at $t = 27$ second shown in Fig. 8.23 indicates that pearlite is first initiated at the outside boundaries due to the cooling boundary condition. Subsequently, it is developed inside (at $t = 29$ second ) and finally is saturated. Due to the higher cooling rate along the outside boundaries, bainite is generated there. In particular, the edges on $x = 0.02\ m$ are found to have more bainite than other places. Fig. 8.24 shows the bainite distributions on the weldment at $t = 27$ second, 28 second and $t = 29$ second respectively. The bainitic transformation is completed at $t = 29$ second with a maximum percentage being only about 5%. In our problem, due to the slow cooling by air, no martensitic transformation occurs.
"""); parts.append(PB)

# ---------------- p.101 ----------------
parts.append(PAGE('101'))
parts.append(r"""
As was pointed out before in Chapter 4, we have provided in this thesis the methodology to handle martensitic transformation in case it is needed in certain welding situations.

A sample calculation was also made to show the residual stress as effected by an artificially triggered phase transformation. Since the presence of the bainitic/ martensitic transformation requires fast cooling boundary condition, we simulated two samples undergoing the same cooling conditions ($h_c = 5000\frac{W}{m^{2}\,{}^{\circ}K}$) after welding, one underwent phase transformation, the other did not. As shown in Fig. 8.26, dotted and dashed lines indicate the residual stress of the former and latter respectively. The volumetric expansions due to bainitic/martensitic transformation causes the residual stress of the former to be approximately 40 MPa lower than that of the latter. However, being subjected to very fast cooling, both the surface underwent higher tensile residual stress compared to the the residual stress of the the sample undergoing air cooling (Fig. 8.26, solid lines).

### 8.2.6  Temperature Effects of Latent Heat and Mechanical Work

Since the releases of the latent heat due to the phase transformation ($\gamma \rightarrow \delta$) serving as a heat source term in the energy equation, the temperature distribution with phase transformation as shown in Fig. 8.25 is higher than that without phase transformation. Starting from $t = 27$ second, the ferritic transformation occurs at the outside boundary a small temperature difference between the temperature of the samples with and without phase transformation is first observed along the boundary. As the temperature drops, more ferrite are transformed on the surface, leading to a larger temperature difference. The maximum temperature difference is found to be about $20^{\circ}K$ between $t = 29$ and $t = 30$ second. The latent heat generated by ferritic transformation is gradually dissipated when the temperature drops to the ambient (Fig. 8.25 at $t = 50$ , $t = 100$ and $t = 400$ second).
"""); parts.append(PB)

# ---------------- p.102 ----------------
parts.append(PAGE('102'))
parts.append(r"""
If The thermomechanical work terms

$$c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - c^{S}3\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{F}\sigma^{F}_{ij}v^{F}_{i,j}$$

in (3.7) are considered. As shown in Fig. 8.25, the chain-dotted lines indicate the temperature distributions considering the coupling terms, whereas the solid lines indicate the temperature distributions without considering the coupling terms. It shows that the coupling terms in the welding simulation is negligible. This is because when compared to the large heat input, the heat source/sink generated by thermomechanical works are much too small to have any effects.

### 8.2.7  Grain Growth

Fig. 8.27 shows three 2-D vector plots at different time sequence. Disregarding the magnitude, the figure only shows unit vector plots which represents direction of the grain growth orientation. The starting point of the vector indicates the location where the orientation was calculated, the arrow points out its growing direction. Due to the convection and radiation, at 13 second (Fig. 8.27 (a)), the solidification first occurs near to the welding surface and thus the grain is first nucleated around that region, it continue to grow around the welding pool boundary (Fig. 8.27 (b) at 14 second and the final orientation is shown in Fig. 8.27 (c).

## 8.3  Preheating and Postwelding Annealing Process

A more practical welding process was simulated by preheating and annealing. Before the simulation began, the whole material had been preheated homogeneously up to $600^{\circ}K$, thus the whole material was free of initial stresses. The whole period of welding process was operated under room temperature ($300^{\circ}K$) and air cooling boundary conditions. After 25 seconds the sample was put into furnace and cool down slowly to the room temperature for 1000 seconds. As Shown in Fig.
"""); parts.append(PB)

# ---------------- p.103 ----------------
parts.append(PAGE('103'))
parts.append(r"""
8.26, chain-dashed line indicates the residual stress after the preheated-annealed process. The maximum residual stress is reduced to about 240 $MPa$. The residual stress near to the outside boundary has vanished except a slight compressive stress is found between 0.017 m and 0.018 m.

## 8.4  Comparison with the Experimental Results

A FEM solution and experiments done by Andersson [3] is chosen for comparison with our results. Two *HT 36*–steel plates 25 × 500 × 2000 mm were prepared for butt welding. The welding velocity is set to be 0.025 $\frac{m}{sec.}$ with the power 34200 Watt ( 900 amperes × 38 volts) supplying along to the welding line. The stress was measured on the welded surface along the line perpendicular to the welding direction. As shown in Fig. 8.28, the residual stress calculated by our model (solid line) qualitatively agrees with the experimental data and the peak of the residual stress is found to be within the upper and the lower limits of the experimental measurements. The computation shows a slight difference on the welding line. This difference suggests that finer meshes are needed along solidified region. As was explained by Andersson, due to the experimental arrangement, an additional restraining force from hold-down clamps gave additional tensile stress (approximately 9 MPa) on the upper plate surface between 20 $mm$ to 75 $mm$. This is probably the reason why calculated residual stress within 35 $mm$ to 75 $mm$ is found approximately 10 $MPa$ lower than that of the experiments.
"""); parts.append(PB)

# ---------------- p.104 Table 8.1 ----------------
parts.append(PAGE('104'))
d='•'
rows81=[('All Solid',d,d,d,'','','','','',''),('Thermoelastic Material',d,'','','','','','','',''),('Bodner-Partom Model','',d,'',d,d,d,d,d,d),('Walker Model','','',d,'','','','','',''),
('Solid-Fluid Material ⊖','','','',d,'',d,'',d,d),('Solid-Fluid Material ⊕','','','','',d,'',d,'',''),('Coupled ⊖','','','','','',d,'','',d),('Coupled ⊕','','','','','','',d,'',''),
('Phase Transformation','','','','','','','',d,d),('Preheated & Annealed','','','','','','','','',d),
('Cpu-Time (Hours) in Convex','1.59','2.97','4.12','3.16','3.16','3.24','3.24','3.50','–'),('Cpu-Time (Minutes) in Cray Y-MP','3.7','9.6','12.3','9.9','9.9','10.1','10.1','12.6','29.5')]
t=['Table 8.1: List of Cpu-time for Different Cases','','| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |','|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|']
t+=['| '+' | '.join(r)+' |' for r in rows81]
t+=['', r'*Note* : ⊖indicates negative $\frac{\partial\gamma_t}{\partial T}$ and ⊕indicates positive $\frac{\partial\gamma_t}{\partial T}$.']
parts.append('\n'.join(t))

build(parts,'Thesis_Batch04_pp_75-104_v0.2')
