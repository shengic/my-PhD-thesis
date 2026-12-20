# Batch 3 source: scans 31-45 -> book pages 45-74
# v0.1  2026-12-19
from mkdocx import *
parts=[]

# ---------------- 45 ----------------
parts.append(PAGE('45'))
parts.append(FIG('figs/fig4_1.png', 'Figure 4.1: Equilibrium Phase Diagram of $Fe - C$', 5.2))
parts.append(PB)
# ---------------- 46 ----------------
parts.append(PAGE('46'))
parts.append(FIG('figs/fig4_2.png', 'Figure 4.2: CCT Diagram of SAE 1518-1524 Weldable Steels', 6.0))
parts.append(PB)
# ---------------- 47 ----------------
parts.append(PAGE('47'))
parts.append(FIG('figs/fig4_3.png', 'Figure 4.3: Typical Constant Cooling Curve on CCT Diagram', 4.8))
parts.append(FIG('figs/fig4_4.png', 'Figure 4.4: Shifting Strategy for Various Cooling Curves in CCT Diagram', 4.8))
parts.append(PB)
# ---------------- 48 ----------------
parts.append(PAGE('48'))
parts.append(r"""
# Chapter 5  Constitutive Models of Viscoplasticity

Many viscoplastic constitutive models have been developed with the assumption that plastic deformation occurs at all times. This type of models do not require a yielding surface. Also, since these models are strain rate sensitive, loading and unloading can be taken into account. In this research two unified constitutive models are provided:

- Bodner-Partom Model.

- Walker's Model.

## 5.1  The Bodner-Partom Model

In 1972 [13] Bodner proposed an elastic-viscoplastic constitutive equation which is suitable for either small or large deformation [12, 45, 10, 51]. It is assumed that

$$\dot{\epsilon}^{vp}_{ij} = \dot{\lambda} S_{ij} \qquad\qquad (5.1)$$

where $S_{ij}$ is the deviatoric stress of solid. This model, however, did not consider back stress $\Omega_{ij}$. Further modification might be needed in order to incorporate this effect [47].

Rewrite (5.1) in the scalar form

$$\dot{\lambda} = \frac{D^{vp}_2}{J_2} \qquad\qquad (5.2)$$
"""); parts.append(PB)
# ---------------- 49 ----------------
parts.append(PAGE('49'))
parts.append(r"""
where $D^{vp}_2$ and $J_2$ are the *second invariant of the viscoplastic deformation rate tensor* and *the second invariant of the deviatoric stress tensor* respectively. Bodner proposed that $D^{vp}_2$ can be expressed as

$$D^{vp}_2 = D_o exp\left(-\left(\frac{Z^2}{3J_2}\right)^{n}\right) \qquad\qquad (5.3)$$

where $D_o = 1 \times 10^4\ \ sec^{-1}$ which represents the maximum viscoplastic strain rate that the material can experience, $n$ is a material parameter. In some cases Bodner [47] suggested the value may be as high as $\sim 10^8\ \ sec^{-1}$. $Z$ acts as a parameter of work-hardening. It can be expressed as

$$\dot{Z} = m(Z_1 - Z)W^{vp} - \dot{Z}_{rec} \qquad\qquad (5.4)$$

where the first term on the right hand side represents as work-hardening and the second one represents the recovery effect

$$\dot{Z}_{rec} = A_1 Z_1 \left[\frac{Z - Z_2}{Z_1}\right]^{r_1} \qquad\qquad (5.5)$$

where $A_1, Z_1, Z_2$ and $r_1$ are material constants. if the recovery effects are negligible [45] $Z$ can be written as

$$Z = Z_1 - (Z_1 - Z_o)exp(-mW^{vp}) \qquad\qquad (5.6)$$

where $Z_o$ denotes the initial value and $Z_1$ the limiting value of $Z$. The value $W^{vp}$ is term as viscoplastic work and is expressed as

$$W^{vp} = \int_o^t S_{ij}\dot{\epsilon}^{vp}_{ij}\,dt \qquad\qquad (5.7)$$

Suggested in [46, 44], the parameter $n$ and $Z_o$ are temperature dependent material constants which have the order of $O(T^{-1})$. Some values are list in Table 7.7. The parameter $m$ is given by

$$m = m_o + m_1 \exp(-\alpha_o W^{vp}) \qquad\qquad (5.8)$$
"""); parts.append(PB)
# ---------------- 50 ----------------
parts.append(PAGE('50'))
parts.append(r"""
where $m_o, m_1$ and $\alpha_o$ are material constants. Since the effective stress is defined as

$$(\tau^{E})^2 = \frac{3}{2}S_{ij}S_{ij} = 3J_2 \qquad\qquad (5.9)$$

by substituting (5.3) into (5.1) with the helps of (5.2) and (5.9), we finally have

$$\dot{\epsilon}^{vp}_{ij} = \sqrt{3}D_o exp\left(-\frac{1}{2}\left(\frac{Z}{\tau^{E}}\right)^{2n}\right)\frac{S_{ij}}{\tau^{E}} \qquad\qquad (5.10)$$

## 5.2  The Walker Model

In 1980 Walker [63] proposed a constitutive equation :

$$\dot{\epsilon}^{vp}_{ij} = \frac{\frac{3}{2}S_{ij} - \Omega_{ij}}{\beta\sqrt{\frac{2}{3}\left(\frac{3}{2}S_{ij} - \Omega_{ij}\right)\left(\frac{3}{2}S_{ij} - \Omega_{ij}\right)}}\left\{ exp\left(\frac{\sqrt{\frac{2}{3}\left(\frac{3}{2}S_{ij} - \Omega_{ij}\right)\left(\frac{3}{2}S_{ij} - \Omega_{ij}\right)}}{D}\right) - 1 \right\} \qquad\qquad (5.11)$$

where $\Omega_{ij}$ represents back stress (or equilibrium stress) to take into consideration the nonlinear kinematic hardening and to account for the Bauschinger effect. The drag stress $D$ represents isotropic hardening and accounts for cyclic hardening of the material. The back stress can be decomposed into two components ^[More general form can be found in [44]]:

$$\Omega_{ij} = \Omega_{ijo} + \Omega_{ij1} \qquad\qquad (5.12)$$

where $\Omega_{ijo}$ is the initial back stress offset which accounts for the difference in the tensile and compressive yield strength. The second component contains hardening, dynamic recovery and thermal recovery terms and can be expressed as

$$\begin{aligned}
\dot{\Omega}_{ij1} = \eta_2\dot{\epsilon}^{vp}_{ij} + \Omega_{ij1}\Bigg(\Big(\eta_3 + \eta_4 exp(-\eta_5|log\frac{\dot{R}}{\dot{R}_o}|)\Big)\dot{R} + \eta_6 + \\
\frac{1}{\eta_2}\frac{\partial\eta_2}{\partial T}\dot{T} - \frac{1}{\eta_3}\frac{\partial\eta_3}{\partial T}\dot{T}\Bigg) + \left(\frac{\eta_2}{\eta_3} - \Omega_{ij1}\right)\frac{\partial\eta_3}{\partial T}\epsilon^{vp}_{ij}\dot{T} \qquad\qquad (5.13)
\end{aligned}$$
"""); parts.append(PB)
# ---------------- 51 ----------------
parts.append(PAGE('51'))
parts.append(r"""
and the drag stress $D$ is decomposed into

$$D = D_1 - D_2 exp(-\eta_7 R) \qquad\qquad (5.14)$$

The initial value of isotropic hardness $D$ is $D_1 - D_2$ and its saturated value is $D_1$. where $R$ and $\dot{R}$ represent accumulated effective viscoplastic strain and effective viscoplastic strain rate,

$$\begin{aligned}
R &= \int \dot{R}\,dt \\
\dot{R} &= \sqrt{\frac{2}{3}\dot{\epsilon}^{vp}_{ij}\dot{\epsilon}^{vp}_{ij}} \qquad\qquad (5.15)
\end{aligned}$$

respectively. $D_1, D_2, \eta_2, \eta_3, \eta_4, \eta_5, \eta_6, \eta_7, \eta_8$ and $\beta$ are material constants and, in general, are temperature dependent.

## 5.3  Iteration Procedure and Sub-incremental Method

For both models the determination of the viscoplastic strain and stress are inter–related in conjunction with (5.3) or (5.11). Thus, in general, the constitutive law can be written as

$$\dot{\epsilon}^{vp}_{ij} = \Lambda(S^{vp}_{ij})S^{vp}_{ij} \qquad\qquad (5.16)$$

where

$$\Lambda(S^{vp}_{ij}) = \begin{cases} \dfrac{\sqrt{2}D_o}{\sqrt{S^{vp}_{ij}S^{vp}_{ij}}}exp\left(-\dfrac{1}{2}\left(\dfrac{2Z^2}{3S^{vp}_{ij}S^{vp}_{ij}}\right)^{n}\right) & \text{For Bodner-Partom Model} \\[3ex] \dfrac{\left\{exp\left(\dfrac{\sqrt{\frac{2}{3}S^{vp}_{ij}S^{vp}_{ij}}}{D}\right) - 1\right\}}{\beta\sqrt{\frac{2}{3}S^{vp}_{ij}S^{vp}_{ij}}} & \text{For Walker Model} \end{cases} \qquad\qquad (5.17)$$

and

$$S^{vp}_{ij} = \begin{cases} S_{ij} & \text{For Bodner-Partom Model} \\ \frac{3}{2}S_{ij} - \Omega_{ij} & \text{For Walker Model} \end{cases} \qquad\qquad (5.18)$$

$$\qquad\qquad (5.19)$$
"""); parts.append(PB)
# ---------------- 52 ----------------
parts.append(PAGE('52'))
parts.append(r"""
Thus the increment of viscoplastic strain at the current time $t$ at the $k$-th iteration can be approximated as

$$(\Delta\epsilon^{vp}_{ij})^{k}_{t} \sim (\Lambda)^{k}_{t}(S^{vp}_{ij})^{k}_{t}(\Delta t)^{k}_{t} \qquad\qquad (5.20)$$

where $(\Delta t)^{k}_{t}$ is the suitable time increment chosen at the $k$-th iteration to satisfy the convergent criterion. Y. Y. Li [43] and R. N. Fricks [26] stated the use of sufficient small time increment $\Delta t$ was necessary to insure convergence. Therefore, they chose very small time increment (Y. Y. Li used 0.02 second while R. Fricks used 0.000001 second) even in the elastic region to prevent the iteration scheme from divergence. Small time increment will lead to more time in solving the global system equations. To obtain accurate plastic strains and to optimize the computational time, we chose a large *global* time increment (0.1 second) for solving the global system equations but used a smaller *local* time increment (0.01 $\sim$ $10^{-8}$ second) in determining the viscoplastic strain increments. Lindholm et al, [44] introduce a so called sub-increment method in which the time increment used in the iteration scheme depends on the condition of convergence. He suggested that if the iteration time is smaller than a minimum value when the convergent condition is reached, then next time increment is set to double the previous one. If the iteration time is larger than a limiting value, then the iteration time is reset to be half of it and the iteration scheme is restarted again until the convergence is reached.

The procedure in determining the viscoplastic strain is as follows.

**Step 1 :** Initially, impose the *global modified strains increment* $\Delta\epsilon^{m}_{ij}$ determined from the Finite Element calculation using global time increment $\Delta t$, and defined by

$$\Delta\epsilon^{m}_{ij} = \Delta\epsilon^{S}_{ij} - \Delta\epsilon^{th}_{ij} - \Delta\epsilon^{ph}_{ij} \qquad\qquad (5.21)$$
"""); parts.append(PB)
# ---------------- 53 ----------------
parts.append(PAGE('53'))
parts.append(r"""
Calculate the current modified strain rate $\dot{\epsilon}^{m}_{ij}$ by

$$\dot{\epsilon}^{m}_{ij} \sim \frac{\Delta\epsilon^{m}_{ij}}{\Delta t} \qquad\qquad (5.22)$$

To guess the initial local time increment $(\Delta t)^{o}_{t}$ for iteration, experience shows that a suitable value would be

$$(\Delta t)^{o}_{t} = Min.\{\Delta t, \frac{10^{-6}}{Max.\{\dot{\epsilon}^{m}_{ij}\}}\} \qquad\qquad (5.23)$$

**Step 2 :** Next, guess the viscoplastic strain increments. Before entering the iteration scheme, we set, initially

$$(\Delta\epsilon^{vp}_{ij})^{o}_{t} = 0 \qquad\qquad (5.24)$$

and if it is in the iteration scheme, we set

$$(\Delta\epsilon^{vp}_{ij})^{k}_{t} = (\Delta\epsilon^{vp}_{ij})^{k}_{t-\Delta t}\frac{(\Delta t)^{k}_{t}}{(\Delta t)^{k}_{t-\Delta t}} \qquad\qquad (5.25)$$

We note that $(...)^{k}_{t}$ denotes the corresponding value at time $t$ during the $k$-th iteration. $(...)_{t}$ denotes the convergent value at time $t$ after iteration. In general, for the $k$-th iteration the local elastic strain increments can be expressed as

$$(\Delta\epsilon^{e}_{ij})^{k}_{t} = \dot{\epsilon}^{m}_{ij}(\Delta t)^{k}_{t} - (\Delta\epsilon^{vp}_{ij})^{k}_{t} \qquad\qquad (5.26)$$

Subsequently, following from (2.29), the local stress increments are

$$(\Delta\sigma^{S}_{ij})^{k}_{t} = 2\mu^{S}_{t}(\Delta\epsilon^{e}_{ij})^{k}_{t} + \lambda^{S}_{t}(\Delta\epsilon^{e}_{kk})^{k}_{t}\delta_{ij} \qquad\qquad (5.27)$$

Finally, accumulate the local stress increments to the previous total stress component

$$(\sigma^{S}_{ij})^{k}_{t} = (\sigma^{S}_{ij})_{t-\Delta t} + (\Delta\sigma^{S}_{ij})^{k}_{t} \qquad\qquad (5.28)$$

**Step 3 :** Calculate the deviatoric stress by

$$(S_{ij})^{k}_{t} = (\sigma^{S}_{ij})^{k}_{t} - \frac{1}{3}(\sigma^{S}_{kk})^{k}_{t} \qquad\qquad (5.29)$$
"""); parts.append(PB)
# ---------------- 54 ----------------
parts.append(PAGE('54'))
parts.append(r"""
and the effective stress by

$$(\tau^{E})^{k}_{t} = \sqrt{\frac{3}{2}(S_{ij})^{k}_{t}(S_{ij})^{k}_{t}} \qquad\qquad (5.30)$$

**Step 4 :** Determine $(\Lambda)^{k}_{t}$ by the procedure to be shown here. The new viscoplastic strain increments are determined by (5.20):

$$(\Delta\epsilon^{vp}_{ij})^{k+1}_{t} = (\Lambda)^{k}_{t}(S^{vp}_{ij})^{k}_{t}(\Delta t)^{k}_{t} \qquad\qquad (5.31)$$

**Step 5 :** Decide whether this set of determined values is convergent or not. Convergent criterion is set to be

$$\begin{cases} \sqrt{\dfrac{((\epsilon^{vp}_{ij})^{k}_{t} - (\epsilon^{vp}_{ij})^{k-1}_{t})((\epsilon^{vp}_{ij})^{k}_{t} - (\epsilon^{vp}_{ij})^{k-1}_{t})}{(\epsilon^{vp}_{ij})^{k-1}_{t}(\epsilon^{vp}_{ij})^{k-1}_{t}}} \le \epsilon & (\epsilon^{vp}_{ij})^{k-1}_{t}(\epsilon^{vp}_{ij})^{k-1}_{t} \ne 0. \\[3ex] \sqrt{((\epsilon^{vp}_{ij})^{k}_{t} - (\epsilon^{vp}_{ij})^{k-1}_{t})((\epsilon^{vp}_{ij})^{k}_{t} - (\epsilon^{vp}_{ij})^{k-1}_{t})} \le \epsilon & (\epsilon^{vp}_{ij})^{k-1}_{t}(\epsilon^{vp}_{ij})^{k-1}_{t} = 0. \end{cases} \qquad (5.32)$$

where $\epsilon$ is the tolerance. If the convergent condition is reached then we update the total stress, plastic work, back stress, elastic strain increments and plastic strain increments and accumulate the local time increment by

$$(\Delta t)_{t} = (\Delta t)_{t-\Delta t} + (\Delta t)^{k}_{t} \qquad\qquad (5.33)$$

and the iteration time $k$ is initialized and the iteration scheme is repeated from step 2 to step 5.

**Step 6 :** If the convergent condition is satisfied and is less than the minimum iteration time $k_{min.}$, that is, if

$$k \le k_{min.} \qquad\qquad (5.34)$$

then the next initial local time increment is set to be

$$(\Delta t)^{o}_{t+\Delta t} = 2(\Delta t)^{k}_{t} \qquad\qquad (5.35)$$

and iteration is repeated from step 2 to step 5.

If the iteration time $k$ is larger than the minimum value $k_{min.}$ but less than
"""); parts.append(PB)
# ---------------- 55 ----------------
parts.append(PAGE('55'))
parts.append(r"""
maximum value, say, $k_{max}$, then the next initial local time increment is identical to the previous one, that is,

$$(\Delta t)^{o}_{t+\Delta t} = (\Delta t)^{k}_{t} \qquad\qquad (5.36)$$

and iteration is repeat from step 2 to step 5.

**Step 7 :** If the convergent condition does not satisfy and the iteration time is less than the maximum iteration time $k_{max.}$, then the stress components and all other parameter do not updated but (5.36) is used, and before going to the the next iteration scheme, the next guessed viscoplastic strain increments are replaced by

$$(\Delta\epsilon^{vp}_{ij})^{k+1}_{t} = (\Delta\epsilon^{vp}_{ij})^{k}_{t} \qquad\qquad (5.37)$$

For $k+1$-th iteration, the iteration scheme is restarted through step 2 to step 5.

If the iteration time reaches the maximum value $k_{max.}$, which indicates the local time increment chosen in this stage is not suitable, we reset the initial parameters and reduce the initial local time increment to be

$$(\Delta t)^{o}_{t+\Delta t} = \frac{1}{2}(\Delta t)^{k}_{t} \qquad\qquad (5.38)$$

and restart the iteration scheme again. The whole iteration is stopped only when

$$\sum(\Delta t)_{t} = \Delta t \qquad\qquad (5.39)$$

Due to this sub-increment iteration mechanism, if the viscoplastic strain increments are relatively small compared with the total strain rates, a few iteration will meet the convergent requirement. Since the choice of suitable time increment
"""); parts.append(PB)
# ---------------- 56 ----------------
parts.append(PAGE('56'))
parts.append(r"""
depend on current convergent status (step 6 and step 7), the iteration scheme will speeds up if only few iteration time is needed. Otherwise, the refining integration in this step will be activated if the convergent condition becomes severe. In addition, this iteration scheme is not limited only to Bodner-Partom or Walker's Model, it is generalized for all unified theories if the form of $(\Lambda)^{k}_{t}$ is known. In next section, we focus on the determination of function $(\Lambda)^{k}_{t}$ in both models.

## 5.4  Discretization of Bodner-Partom Model

For given total stress $(\sigma^{S}_{ij})^{k}_{t}$ from guessed viscoplastic strain increments $(\Delta\epsilon^{vp}_{ij})^{k}_{t}$ (5.24),(5.25), the corresponding plastic work is written as

$$(W^{vp})^{k}_{t} = (W^{vp})_{t-\Delta t} + (S_{ij})^{k}_{t}(\Delta\epsilon^{vp}_{ij})^{k}_{t} \qquad\qquad (5.40)$$

where $(W^{vp})_{t-\Delta t}$ represents the plastic work at the previous time increment. The parameter $m$ is thus

$$(m)^{k}_{t} = m_o + m_1 exp(-\alpha_o(W^{vp})^{k}_{t}) \qquad\qquad (5.41)$$

Furthermore, the $Z$ value from (5.6) can be expressed as

$$(Z)^{k}_{t} = Z_1 - (Z_1 - Z_o)exp(-(m)^{k}_{t}(W^{vp})^{k}_{t}) \qquad\qquad (5.42)$$

According to (5.10) and (5.16), the function $(\Lambda)^{k}_{t}$ can be obtained as

$$(\Lambda)^{k}_{t} = \frac{\sqrt{3}D_o}{(\tau^{E})^{k}_{t}}exp\left(-\frac{1}{2}\left(\frac{(Z)^{k}_{t}}{(\tau^{E})^{k}_{t}}\right)^{2n}\right) \qquad\qquad (5.43)$$

where $(\tau^{E})^{k}_{t}$ represents the effective stress defined by (5.9)

## 5.5  Discretization of Walker Model

From (5.13), the back stress $(\Omega_{ij1})^{k}_{t}$ at the current time and $k$-th iteration satisfies the differential equations

$$(\dot{\Omega}_{ij1})^{k}_{t} = (f_1)^{k}_{t} + (f_2)^{k}_{t}(\Omega_{ij1})^{k}_{t} \qquad\qquad (5.44)$$
"""); parts.append(PB)
# ---------------- 57 ----------------
parts.append(PAGE('57'))
parts.append(r"""
where

$$\begin{aligned}
(f_1)^{k}_{t} &= \eta_2(\dot{\epsilon}^{vp}_{ij})^{k}_{t} + \frac{\eta_2}{\eta_3}\frac{\partial\eta_3}{\partial T}(\epsilon^{vp}_{ij})_{t}\dot{T} \\
(f_2)^{k}_{t} &= \left(\eta_3 + \eta_4 exp(-\eta_5|log\frac{(\dot{R})^{k}_{t}}{\dot{R}_o}|)\right)(\dot{R})^{k}_{t} + \eta_6 + \frac{1}{\eta_2}\frac{\partial\eta_2}{\partial T}\dot{T} - \frac{1}{\eta_3}\frac{\partial\eta_3}{\partial T}(\epsilon^{vp}_{ij})_{t}\dot{T} \qquad\qquad (5.45)
\end{aligned}$$

(5.44) forms a system of differential equations. In our program, they are carried out by Runge-Kutta-Verner Method. Their corresponding initial conditions are $(\Omega_{ij1})_{t-\Delta t}$. The effective viscoplastic strain is written as

$$(R)^{k}_{t} = (R)_{t} + (\Delta t)^{k}_{t}\sqrt{\frac{2}{3}(\dot{\epsilon}^{vp}_{ij})^{k}_{t}(\dot{\epsilon}^{vp}_{ij})^{k}_{t}} \qquad\qquad (5.46)$$

and the isotropic hardening parameter $D$ is obtained from (5.14)

$$(D)^{k}_{t} = D_1 - D_2 exp\left(-\eta_7(R)^{k}_{t}\right) \qquad\qquad (5.47)$$

Consequently, the function $(\Lambda)^{k}_{t}$ can be determined accordingly by the second equation of (5.17).

## 5.6  Some Remarks on Bodner-Partom and Walker Models

It is found by James, G. H. [34] that without determining the back stress, the Bodner-Partom constitutive equation consumes less cpu-time to obtain convergent value than that of the Walker's equation. In addition, the iteration time is also less. In our simple calculation, normally Walker model took about three times longer than that of by Bodner-Partom model in multi-axial tension case. As to Bodner-Partom model, even without back stress formulation, a suitable $n$ can always be picked to fit the experiment data. Also, it is found that

- increasing of $n$ or $Z_o$ will both increase the stress level at constant strain rate.
"""); parts.append(PB)
# ---------------- 58 ----------------
parts.append(PAGE('58'))
parts.append(r"""
- Increasing the difference between value $Z_o$ and $Z_1$ will widen the region between initial yielding and saturated yielding (The "bent" region in stress – strain curve).

- Smaller values of either $n$ or $Z_o, Z_1$ will cause some difficults in convergence.

For the Walker model, we found that

- Increases of $\eta_2, D_1, \beta$ will increase the stress level at constant strain rate.

- Decrease $\eta_3$ will widen the bent region in stress/strain curve.

Fig. 5.1 shows stress–strain curves in three different temperatures ($538°K$, $871°K$ and $982°K$) in comparison with Bodner-Partom, Walker models and experiments.
"""); parts.append(PB)
# ---------------- 59 ----------------
parts.append(PAGE('59'))
parts.append(FIG('figs/fig5_1.png', 'Figure 5.1: Comparison of Experimental and Calculated Stress-Strain Curves of B1900+Hf Steel at Three Temperatures.', 4.6))
parts.append(PB)
# ---------------- 60 ----------------
parts.append(PAGE('60'))
parts.append(r"""
# Chapter 6  Programming and Flow Chart

The program weld.f is written by FORTRAN computer language and running successfully in the *Cyber205, ETA-10* supercomputers and *Convex C-1* minisupercomputer. Double precision is used throughout the the program ^[Double precision is only suitable for Convex.]. For our convenience, "$\longrightarrow$" denotes *input* and "$\longleftarrow$" denotes *output* in the subroutines. In this chapter, we will provide only a very general idea of how the program is constructed.

Fig. 6.1 shows the flow chart of the main program. Subroutine name is illustrated by ellipsoid whereas overlapped shading ellipsoids indicate more subroutines (or functions) are involved in the presented subroutine. Helvetica font indicates the names or variables used in the program. System equations for the temperature, the solid and the fluid are solved consecutively.

The discretized equation for the temperature (3.19) is given in its iterated form. The temperature equation contains coupling terms involving parameters such as volume fractions, latent heats and mechanical work terms, all of which are temperature dependent. However, the most strongly temperature dependent parameter is the volume fraction and the latent heats, other parameters have relatively weak dependences. Therefore, our solution strategy is to iterate the volume fractions and latent heats only. Other parameters such as stress, strain,
"""); parts.append(PB)
# ---------------- 61 ----------------
parts.append(PAGE('61'))
parts.append(r"""
etc. are left without being iterated. That is, we used the values of these parameters calculated from the previous time step. When the tolerance of convergence is met the calculation will move on. Once the temperature field is determined, if the phase transformation is requested, the volume fractions of the phases will be obtained by the strategies described in Chapter 4. Flow charts in Fig. 6.2 illustrate more details about determining the temperature (3.34).

Fig. 6.3 is the flow chart for computing the mechanical parameters of the solid. For thermoelastic behavior the stresses are calculated by (3.25) with zero viscoplastic strain $\epsilon^{vp}_{ij}$. For thermoviscoplastic behavior the total strain rate are calculated from (3.35) and then the viscoplastic strains are calculated by iteration at the integrating point of each element. The stress and strain are determined through the iteration.

For the real problem of welding, there will be three regions of material behaviors, i.e, pure solid, transition zone and pure fluid. The solution procedure has been described in the introduction of Chapter 2. For the pure solid and the transition zone, the stress and the plastic strain are calculated via the constitutive equation. For the pure fluid zone, the stress is calculated by giving the material a very low Young's modulus as described in section 2.9.

Finally, the fluid velocity components are determined by solving discretized equilibrium equation of fluid (3.52). Besides buoyancy force, surface tension induced by the temperature gradient of the molten surface are the driven forces considered for the thermomechanical activities of the fluid. For the unmolten solid region, as described in section 2.10 the viscosity is set to be very high in order to obtain relatively small fluid velocities. After the velocity components are known, the rate of strains is obtained similar to that of solidus strain, and
"""); parts.append(PB)
# ---------------- 62 ----------------
parts.append(PAGE('62'))
parts.append(r"""
thus the pressure and the stress of the fluid can be determined by (2.38) and (2.39). By means of General Implicit Method, equilibrium equation of fluid has been linearized and thus the velocity components can be solved without being iterated. Flow charts in Fig. 6.4 describe systematically how the determination of the mechanical parameters of fluid functions.

## 6.1  Control data

In the program, the control data informations are arranged in the following way,

```
        open(7,file='case1')
        read(7,10)title
        read(7,*)begin,end,dtime,ptime
        read(7,*)switch1,cputime
        read(7,*)switch2,weldtime
        read(7,10)cname
        read(7,10)id
        read(7,10)tpath
        read(7,10)eppath,epcase
        read(7,10)cctpath
        read(7,10)coupath
        read(7,10)pcase
        read(7,10)matpath
10      format(a50)
```

$\overrightarrow{\text{title}}$: title for the simulation.

$\overrightarrow{\text{begin}}$: Initial welding time (in second) for simulation.

$\overrightarrow{\text{end}}$: ending welding time (in second) for simulation.
"""); parts.append(PB)
# ---------------- 63 ----------------
parts.append(PAGE('63'))
parts.append(r"""
$\overrightarrow{\text{dtime}}$: global welding time step (in second) $\Delta t$ for simulation.

$\overrightarrow{\text{ptime}}$: welding time step (in second) for all solved parameters to be printed out.

$\overrightarrow{\text{switch1}}$: An indicator which controls the the termination of the program if the cpu-time exceeds the self-setting cpu-time ($\overrightarrow{\text{cputime}}$). switch1 = 'on' causes cputime to be activated while switch1 = 'off' causes cputime to be deactivated. (see also cputime).

$\overrightarrow{\text{cputime}}$: Maximum cpu-time (in hour) allowed for entire computation. If the computational cpu-time reaches this time limit, if the computational cpu-time reaches this time limit, the program will dump all the current parameters to the file weld.dump (See also switch1, nrun)

$\overrightarrow{\text{switch2}}$: An indicator which controls the program termination if welding time (time) exceeds self-setting welding time $\overrightarrow{\text{weldtime}}$, switch1 = 'on' causes weldtime to be activated while switch1 = 'off' causes weldtime to be deactivated. (see also switch1).

$\overrightarrow{\text{weldtime}}$: Maximum (in seconds) allowed for entire simulation. If the computational cpu-time reaches this time limit, if the computational cpu-time reaches this time limit, the program will dump all the current parameters to the file weld.dump. (See also switch2, nrun).

$\overrightarrow{\text{cname}}$: Data file name which includes geometry and boundary conditions of the weldment.

$\overrightarrow{\text{id}}$ : phase state of material. id = 'all solid' will treat the material to be all solid no matter how high the temperature is. id= 'all fluid' will treat the material to be all fluid no matter how low the temperature is. The material might be molten and solidified depending on the temperature if id='mixed'.
"""); parts.append(PB)
# ---------------- 64 ----------------
parts.append(PAGE('64'))
parts.append(r"""
$\overrightarrow{\text{tpath}}$: temperature path indicator. tpath = 'theta only' will cause the program to calculate temperature field only. tpath= 'theta' will cause the program to calculate the temperature. tpath = 'no theta' will cause the program not to determine the temperature and treat the temperature of the material as being ambient.

$\overrightarrow{\text{eppath}}$: path indicator for either elastic or plastic case. eppath = 'thermoelastic' will treat the material as thermoelastic. eppath = 'thermoviscoplastic' will treat the solid phase as a thermoviscoplastic solid and determine viscoplastic strains using viscoplastic constitutive equations.

$\overrightarrow{\text{epcase}}$: path indicator which controls the type of the constitutive equations. epcase = 'bodner' for Bodner-Partom model whereas epcase = 'walker' for Walker model.

$\overrightarrow{\text{cctpath}}$: path indicator for considering either with phase transformation cctpath = 'phase' or without phase transformation cctpath = 'no phase'.

$\overrightarrow{\text{coupath}}$: path indicator for considering either with coupling term coupath = 'coupling' or without coupling term coupath = 'no coupling' in ((3.7) except latent heat terms).

$\overrightarrow{\text{pcase}}$: path indicator for either plane strain pcase = 'plane strain' or plane stress case pcase = 'plane stress'.

$\overrightarrow{\text{matpath}}$: material properties indicator which controls whether the material properties are constant matpath = 'constant' or temperature dependent matpath = 'nonconstant'.

$\overrightarrow{\text{nrun}}$: initial status to indicate the current running condition. If nrun='initial run', it indicates the program will be executed from time begin. If nrun=
"""); parts.append(PB)
# ---------------- 65 ----------------
parts.append(PAGE('65'))
parts.append(r"""
'intermediate run' which indicates the program will be executed from the previous time by reading the file weld.dump. (See also cputime and weldtime)

## 6.2  Subroutines

The program is consist of 43 subroutines:

```
    clearup   get       sfinput   tinput    temp
    moveheat  formt     tshape    heatbd    radb
    radi      volume    cctdiag   phase     cctcurve
    troot     findvx    treform   toutput   grow
    forms     sshape    formf     fshape    pressure
    ftension  fmodulus  sreform   unified   bodner
    walker    bstress   cwalker   cbodner   freform
    evalue    pevalue   smodulus  thermo    soutput
    foutput   dump      check
```

clearup: This subroutine initializes all parameters especially those which are determined in an accumulating strategy.

get : This subroutine restores all previous calculated parameters from data file weld.dump (done by previous computation) if nrun = 'intermediate run' is activated.

sfinput: This subroutine reads in the geometry and boundary conditions of the solid and fluid phases from the supplied input data file (cname):

$\overrightarrow{\text{nnode}}$: Total number of node.

$\overrightarrow{\text{xcod}}, \overrightarrow{\text{ycod}}$: x coordinate and y coordinate (in meters ($m$)).

$\overrightarrow{\text{nelem}}$: Total number of element.

$\overrightarrow{\text{iel}}$: Order of every element.
"""); parts.append(PB)
# ---------------- 66 ----------------
parts.append(PAGE('66'))
parts.append(r"""
$\overrightarrow{\text{nbc}}$: Total number of the boundary nodes.

$\overrightarrow{\text{nsbcx}}$: Indicator of boundary conditions of solid phase in x direction. nsbcx = 0 indicates displacement in x direction prescribed. nsbcx = 1 indicates force in x direction prescribed.

$\overrightarrow{\text{nsbcy}}$: Indicator of boundary conditions of solid phase in y direction. nsbcy = 0 indicates displacement in y direction prescribed. nsbcy = 1 indicates force in y direction prescribed.

$\overrightarrow{\text{nfbcx}}$: Indicator of boundary conditions of fluid phase in x direction. nfbcx = 0 indicates velocity in x direction prescribed. nfbcx = 1 indicates force in x direction prescribed.

$\overrightarrow{\text{nfbcy}}$: Indicator of boundary conditions of fluid phase in y direction. nfbcy = 0 indicates velocity in y direction prescribed. nfbcy = 1 indicates force in y direction prescribed.

$\overrightarrow{\text{svalue}}$: Boundary values of solid phase.

$\overrightarrow{\text{fvalue}}$: Boundary values of fluid phase.

tinput: This subroutine reads in the boundary conditions for the temperature calculation and the following information:

$\overrightarrow{\text{qmax}}$: Maximum heat input $q_{max}$. ($\frac{W}{m^2}$)

$\overrightarrow{\text{rb}}$: Radius of the heat input $r_b$. ($m$).

$\overrightarrow{\text{v}}$: Welding velocity $v$. ($\frac{m}{sec}$).

$\overrightarrow{\text{z0}}$: The distance between initial position of qmax and the plane to be analyzed. ($z_o$)

$\overrightarrow{\text{nbcq}}$: Total number of boundary node which is subjected to heat input.

$\overrightarrow{\text{itbd}}$: Boundary nodes which heat input.

$\overrightarrow{\text{nbd}}$: Indicator of boundary conditions which control types of boundary heat. nbd = 1 indicates the boundary is subjected to heat input rather than
"""); parts.append(PB)
# ---------------- 67 ----------------
parts.append(PAGE('67'))
parts.append(r"""
welding heat source. nbd = 2 indicates the boundary is subjected to convection and radiation. nbd = 3 indicates the boundary is subjected to welding heat input. nbd = 4 indicates the boundary is subjected to convection and radiation at the bottom surface.

$\overrightarrow{\text{valueq}}$: Boundary value of heat input. For current welding simulation, since the heat input and output due to convection and radiation can be calculated in the computer, initially they are set to be zero.

$\overrightarrow{\text{nbct}}$: Total number of boundary node at which temperature is prescribed.

$\overrightarrow{\text{ielt}}$: boundary node at which temperature is prescribed.

$\overrightarrow{\text{valuet}}$: boundary value of temperature.

temp: This program groups all subroutines for temperature determination.

moveheat: This subroutine determines the heat flux value on the boundary of the weldment according to the moving Gaussian distribution (2.44).

formt: This subroutine assemblies all the local system equations formed by the subroutine tshape and constructs a global system equation to be solved together with boundary conditions (3.18).

tshape: This subroutine formulate the local system equations of the heat equations. ((3.4), (3.5), (3.6) and (3.7)).

heatbd, radb, radi: These subroutines determine the matrices according to the boundary conditions of heat input, convection and radiation respectively. ((3.8) and (3.9))

volume: This subroutine determines the volume fractions of solid phase $c^{S}$ (sfrac) and fluid phases $c^{F}$ (ffrac). according to the calculated temperature ((4.7 and 4.8)).
"""); parts.append(PB)
# ---------------- 68 ----------------
parts.append(PAGE('68'))
parts.append(r"""
cctdiag: This subroutine makes judgement from the temperature histories of every individual node to see if it is necessary to determine the volume fractions of the phases during phase transformation. if cctpath = 'phase', subroutine phase will be invoked and volume fraction will be determined.

phase: This subroutine determines the volume fractions of the incremental phases such as austenite $f^{a}$ ($\overleftarrow{\text{va}}$), pearlite $f^{p}$ ($\overleftarrow{\text{vp}}$), ferrite $f^{f}$ ($\overleftarrow{\text{vf}}$), bainite $f^{b}$ ($\overleftarrow{\text{vb}}$) and martensite $f^{m}$ ($\overleftarrow{\text{vm}}$) using CCT diagram if cooling occurs.

cctcurve: This subroutine generates CCT diagram shown in Fig. 4.2.

troot: This subroutine determines the roots of any supplied explicit functions by using *secant method* [28].

findvx: This subroutine determines the volume fraction of austenite transformed, using (4.23) and (4.24).

treform: This subroutine accumulates the volume fractions of phases and updates the temperature field $T$ ($\overleftarrow{\text{theta}}$) and phase transformations strains $\epsilon^{ph}_{ij}$ ($\overleftarrow{\text{strnph}}$).

toutput: This subroutine writes out the temperature $T$ ($\overleftarrow{\text{theta}}$), temperature different $\Delta T$ ($\overleftarrow{\text{dtheta}}$), volume fraction of solid $c^{S}$ ($\overleftarrow{\text{sfrac}}$), volume fractions after cooling such as austenite $f^{a}_{t}$ ($\overleftarrow{\text{va}}$), pearlite $f^{p}_{t}$ ($\overleftarrow{\text{vp}}$), ferrite $f^{f}_{t}$ ($\overleftarrow{\text{vf}}$), bainite $f^{b}_{t}$ ($\overleftarrow{\text{vb}}$), and martensite $f^{m}_{t}$ ($\overleftarrow{\text{vm}}$) at current time.

grow: This subroutine determines the unite vector of the grain growth direction during solidification.

forms: This subroutine assembles all the local system equations of the solid phase only (3.33) and constructs a global system equation together with boundary conditions to be solved.
"""); parts.append(PB)
# ---------------- 69 ----------------
parts.append(PAGE('69'))
parts.append(r"""
sshape: This subroutine integrates and formulates the local system equations using the equilibrium equations of solid (3.30).

formf: This subroutine assemblies all the local system equations of fluid phase only (3.52) and constructs a global system equation together with boundary conditions to be solved.

fshape: This subroutine formulates the local system equations of the fluid's equilibrium equations ((3.39), (3.42), (3.43), (3.44), (3.48) and (3.49)).

pressure: Integrates and formulates the hydrostatic pressure by Penalty Method. Note that different from evaluating four integrating points, the pressure is assumed to be one order lower than that of first order (linear) velocity distribution in the element. That is, this subroutine evaluates the pressure at the center of the element (constant element).

ftension: This subroutine determines the local matrices associated with the surface tension of the fluid by imposing temperature (3.49).

fmodulus: This subroutine determines the material constants of molten fluid $(\mu^{F})_{t}$ and $(\lambda^{F})_{t}$.

sreform: This subroutine has the following functions:

- determine the total strain components $(\epsilon^{S}_{ij})_{t}$ ($\overleftarrow{\text{tstrnxx}}, \overleftarrow{\text{tstrnyy}}, \overleftarrow{\text{tstryxy}}$,- $\overleftarrow{\text{tstrnzz}}$).

- determine the total strain increments $(\Delta\epsilon^{S}_{ij})_{t}$ ($\overleftarrow{\text{dstrnxx}}, \overleftarrow{\text{dstrnyy}}, \overleftarrow{\text{dstrnxy}}$,- $\overleftarrow{\text{dstrnzz}}$).

- determine the stress components $(\sigma^{S}_{ij})_{t}$ ($\overleftarrow{\text{ssigmxx}}, \overleftarrow{\text{ssigmyy}}, \overleftarrow{\text{ssigmxy}}, \overleftarrow{\text{ssigmzz}}$). if eppath='thermoelastic' is invoked.
"""); parts.append(PB)
# ---------------- 70 ----------------
parts.append(PAGE('70'))
parts.append(r"""
- determine plastic strain increments $(\Delta\epsilon^{vp}_{ij})_{t}$ ($\overleftarrow{\text{dstrnpxx}}, \overleftarrow{\text{dstrnpyy}}, \overleftarrow{\text{dstrnpxy}}$, $\overleftarrow{\text{dstrnpzz}}$). and stress components $(\sigma^{S}_{ij})_{t}$ ($\overleftarrow{\text{ssigmxx}}, \overleftarrow{\text{ssigmyy}}, \overleftarrow{\text{ssigmxy}}$,- $\overleftarrow{\text{ssigmzz}}$) by calling the subroutine unified if eppath='thermoviscoplastic' is invoked.

- determine the plastic zone pzone.

unified: This subroutine determines the plastic strain increments $(\Delta\epsilon^{vp}_{ij})_{t}$ ($\overleftarrow{\text{dstrnpxx}}$, $\overleftarrow{\text{dstrnpyy}}, \overleftarrow{\text{dstrnpxy}}, \overleftarrow{\text{dstrnpzz}}$) and stress component $(\sigma^{S}_{ij})_{t}$ by using sub – increment iteration method.

bodner: This subroutine supplies the Bodner-Partom typed constitutive equation. $(\Lambda)^{k}_{t}$ ($\overleftarrow{\text{dcoeff}}$) (5.17), $(\Delta\epsilon^{vp}_{ij})^{k}_{t}$ ($\overleftarrow{\text{dstrainp}}$) internal variable $Z^{k}_{t}$ ($\overleftarrow{\text{cz}}$) (5.42), parameter $(m)^{k}_{t}$ ($\overleftarrow{\text{vm}}$) (5.41) and plastic work $W^{vp}$ ($\overleftarrow{\text{cpwork}}$) (5.40) are determined.

walker: This subroutine supplies the Walker typed constitutive equation. $(\Lambda)^{k}_{t}$ ($\overleftarrow{\text{dcoeff}}$) and $(\Delta\epsilon^{vp}_{ij})^{k}_{t}$ ($\overleftarrow{\text{dstrainp}}$) are determined.

bstress: This subroutine contains system of differential equations of back stress $(\Omega_{ij})_{t}$ ($\overleftarrow{\text{omegaxx}}, \overleftarrow{\text{omegayy}}, \overleftarrow{\text{omegaxy}}, \overleftarrow{\text{omegazz}}$) using (5.44).

cwalker: This subroutine determines the material constants $D_1$ ($\overleftarrow{\text{d1}}$), $D_2$ ($\overleftarrow{\text{d2}}$), $\eta_2$ ($\overleftarrow{\text{n2}}$), $\eta_3$ ($\overleftarrow{\text{n3}}$), $\eta_4$ ($\overleftarrow{\text{n4}}$), $\eta_5$ ($\overleftarrow{\text{n5}}$), $\eta_6$ ($\overleftarrow{\text{n6}}$), $\eta_7$ ($\overleftarrow{\text{n7}}$), $\eta_8$ ($\overleftarrow{\text{n8}}$) and $\beta$ ($\overleftarrow{\text{beta}}$) used in Walker constitutive equation and back stress formulation ((5.44) and (5.45)).

cbodner: This subroutine determines the material constants $D_o$ ($\overleftarrow{\text{d0}}$), $n$ ($\overleftarrow{\text{n}}$), $m_o$ ($\overleftarrow{\text{m0}}$), $m_1$ ($\overleftarrow{\text{m1}}$), $\alpha_o$ ($\overleftarrow{\text{al}}$), $Z_o$ ($\overleftarrow{\text{z0}}$) and $Z_1$ ($\overleftarrow{\text{z1}}$) used in Bodner-Partom constitutive equation ((5.41) and (5.42)).

freform: This subroutine determines the rate of strains $(\dot{\epsilon}^{F}_{ij})_{t}$ ($\overleftarrow{\text{fstrnxx}}, \overleftarrow{\text{fstrnyy}}, \overleftarrow{\text{fstrnxy}}$), stress $(\sigma^{F}_{ij})_{t}$ ($\overleftarrow{\text{fsigmxx}}, \overleftarrow{\text{fsigmyy}}, \overleftarrow{\text{fsigmxy}}$) of the molten fluid (2.39).
"""); parts.append(PB)
# ---------------- 71 ----------------
parts.append(PAGE('71'))
parts.append(r"""
evalue: This subroutine determines the strain components $\epsilon_{ij}$ by given displacements of solid or velocity of fluid.

pevalue: This subroutine determines the hydrostatic pressure of the molten fluid $(P^{F})_{t}$ ($\overleftarrow{\text{p}}$) (2.38).

smodulus: This subroutine determines the elastic properties of solid, $\mu^{S}, \lambda^{S}, \nu^{S}, E^{S}$ and $\kappa^{S}$.

thermo: This subroutine supplies the thermal properties of the material such as $h_c, K^{S}, K^{F}, c^{S}_{v}$ and $c^{F}_{v}$

soutput: This subroutine writes out the solved parameters of solid. (see also output file solid.out).

foutput: This subroutine writes out the solved parameters of fluid. (see also output tile fluid.out).

dump: This subroutine dumps out all current parameters to the output file weld.dump, using *binary* output.

check: This subroutine checks if the convergent condition (3.19) is satisfied.

## 6.3  Functions

The program consists of 17 functions:

```
    qlaser   xbar     a100    a90     a50
    a10      a00      bm      bfp     fp
    cheb     ccurve   ssign   shape   tscond
    tscv     velem
```

qlaser: This function determines the nodal value of heat absorbed on the welding boundary using the moving Gaussian heat type (2.44).
"""); parts.append(PB)
# ---------------- 72 ----------------
parts.append(PAGE('72'))
parts.append(r"""
xbar: This function transforms the cooling time into $\chi$ dimension in the CCT diagram using (4.16).

a100: This function generates a function which represents the curve of 100% austenite $a100(\chi)$ in the CCT diagram.

a90: This function generates a function which represents the curve of 90% austenite $a90(\chi)$in the CCT diagram.

a50: This function generates a function which represents the curve of 50% austenite $a50(\chi)$in the CCT diagram.

a10: This function generates a function which represents the curve of 10% austenite $a10(\chi)$in the CCT diagram.

a00: This function generates a function which represents the curve of 0% austenite $a00(\chi)$in the CCT diagram.

bm: This function generates a function which represents the curve between bainite and Martensite region in the CCT diagram $bm(\chi)$.

bfp: This function generates a function which represent the curve between bainite, ferrite and pearlite regions in the CCT diagram $bfp(\chi)$.

fp: This function generates a function which represent the curve between ferrite and pearlite regions in the CCT diagram $fp(\chi)$.

cheb: This function generates Chebychev polynominal of order $n$.

ccurve: This function generates cooling curve in the CCT diagram according to the current cooing rate $(\dot{T})_{t}$, current temperature and current cooling time $t_c$.

ssign: This simple function picks up the sign ($+$ or $-$) of the input value.
"""); parts.append(PB)
# ---------------- 73 ----------------
parts.append(PAGE('73'))
parts.append(r"""
shape: This function interpolates the value on the integration points according to the nodal value of a element.

tscond: This function determines temperature dependent conductivity of the solid. ($K^{S}$).

tscv: This function determines temperature dependent specific heat of the solid. ($c^{S}_{p}$).

velem: This function determines the average value of the element according to the values on the integration points of a element.

## 6.4  Input and Output Files

""")
parts.append(C('Input Files'))
parts.append(r"""
Two input files are necessary:

case1: The input file includes all control data informations describes in the beginning of this chapter.

weld.inp: The input file includes the coordinates of the nodal points, geometry and boundary conditions.

and one optional input file weld.dump. This input file if control data nrun = 'intermediate run'.
""")
parts.append(C('Output Files'))
parts.append(r"""
The output files are optional and are based on the control data informations:

theta.out: This output file contains the following output:

$\overleftarrow{\text{theta}}$: Absolute temperature $(T)_{t}$ (in $°K$).

$\overleftarrow{\text{dtheta}}$: Temperature increment $(\Delta T)_{t}$ (in $°K$).
"""); parts.append(PB)
# ---------------- 74 ----------------
parts.append(PAGE('74'))
parts.append(r"""
This output file will not be generated only when tpath = 'no theta'.

fraction.out: This output file contains the following output:

$\overleftarrow{\text{sfrac}}$: volume fraction of solid phase $c^{S}$

if cctpath = 'no phase' or id = 'mixed' and

$\overleftarrow{\text{sfrac}}$: volume fraction of solid phase $c^{S}$.

$\overleftarrow{\text{va}}$ volume fraction of austenite $(f^{a})_{t}$.

$\overleftarrow{\text{vp}}$ volume fraction of pearlite $(f^{p})_{t}$.

$\overleftarrow{\text{vf}}$ volume fraction of ferrite $(f^{f})_{t}$.

$\overleftarrow{\text{vb}}$ volume fraction of bainite $(f^{b})_{t}$.

$\overleftarrow{\text{vm}}$ volume fraction of Martensite $(f^{m})_{t}$.

if cctpath = 'phase'. This output file is generated only when cctpath = 'phase' or id='mixed'

solid.out: This output file contains the following output:

$\overleftarrow{\text{sdu}}$ displacement of the solid $(u^{S}_{x})_{t}$ and $(u^{S}_{y})_{t}$.

$\overleftarrow{\text{dstrnxx}}$ xx components of total strain of solid $(\epsilon^{S}_{xx})_{t}$.

$\overleftarrow{\text{dstrnyy}}$ yy components of total strain of solid $(\epsilon^{S}_{yy})_{t}$.

$\overleftarrow{\text{dstrnxy}}$ xy components of total strain of solid $(\epsilon^{S}_{xy})_{t}$.

$\overleftarrow{\text{dstrnzz}}$ zz components of total strain of solid $(\epsilon^{S}_{zz})_{t}$.

$\overleftarrow{\text{ssigmaxx}}$ xx components of stress of solid $(\sigma^{S}_{xx})_{t}$.

$\overleftarrow{\text{ssigmayy}}$ yy components of stress of solid $(\sigma^{S}_{yy})_{t}$.

$\overleftarrow{\text{ssigmaxy}}$ xy components of stress of solid $(\sigma^{S}_{xy})_{t}$.

$\overleftarrow{\text{ssigmazz}}$ zz components of stress of solid $(\sigma^{S}_{zz})_{t}$.

This file is generated only when id ='all solid' or id ='mixed'.
""")

build(parts, 'Thesis_Batch03_pp_45-74_v0.2')
