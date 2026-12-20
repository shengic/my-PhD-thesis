# Batch 2 source: scans 16-30 -> book pages 15-44
# v0.1  2026-12-19
from mkdocx import *
parts=[]

parts.append(PAGE('15'))
parts.append(r"""
which can be decomposed into four strain components:

$$\epsilon^{S}_{ij} = \epsilon^{e}_{ij} + \epsilon^{vp}_{ij} + \epsilon^{th}_{ij} + \epsilon^{ph}_{ij} \qquad\qquad (2.28)$$

where $\epsilon^{e}_{ij}, \epsilon^{vp}_{ij}, \epsilon^{th}_{ij}$ and $\epsilon^{ph}_{ij}$ denote *elastic strain, viscoplastic strain, thermal strain* and *phase transformation strain* respectively. The stress strain relation are given by

$$\sigma^{S}_{ij} = 2\mu^{S}\epsilon^{e}_{ij} + \lambda^{S}\epsilon^{e}_{kk}\delta_{ij} \qquad\qquad (2.29)$$

where $\mu^{S}$ and $\lambda^{S}$ are *Lamè constants*.

Substituting (2.28) in (2.29) yields

$$\sigma^{S}_{ij} = 2\mu^{S}(\epsilon^{S}_{ij} - \epsilon^{vp}_{ij} - \epsilon^{th}_{ij} - \epsilon^{ph}_{ij}) + \lambda^{S}(\epsilon^{S}_{kk} - \epsilon^{th}_{kk} - \epsilon^{ph}_{kk})\delta_{ij} \qquad\qquad (2.30)$$

where the incompressibility of viscoplastic strain $\epsilon^{vp}_{kk} = 0$ has been assumed. The inelastic strain components are defined as follow:

- Viscoplastic strain $\epsilon^{vp}_{ij}$.

From Prandtl-Reuss flow rule,

$$\dot{\epsilon}^{vp}_{ij} = \dot{\lambda}_{ijkl}S_{kl} \qquad\qquad (2.31)$$

In order to present *kinematic hardening*, (2.31) can be further generalized as

$$\dot{\epsilon}^{vp}_{ij} = \dot{\lambda}_{ijkl}(S_{kl} - \Omega_{kl}) \qquad\qquad (2.32)$$

where $\dot{\lambda}_{ijkl}$ represents, in general, the anisotropic form of the flow rule which indicates the full treatment of directional hardening effects [11]. Since this fourth order tensorial coefficient is too complicated to use, scalar $\dot{\lambda}$ is used by assuming isotropic hardening for incremental loading. The parameter $\dot{\lambda}$
"""); parts.append(PB)

parts.append(PAGE('16'))
parts.append(r"""
depends on the loading history. $S_{ij}$ represents deviatoric stress of solid phase and $\Omega_{ij}$ denotes the *back stress*. Currently, many viscoplastic models have been developed with supporting experiments [34]. In our analysis, we choose *Bodner-Partom* and *Walker* constitutive equations with different forms of $\dot{\lambda}$. The full description of the constitutive equations will be given in chapter 5.

- Thermal strain $\epsilon^{th}_{ij}$.

The thermal strain is defined by

$$\epsilon^{th}_{ij} = \gamma^{S}(T - T_o)\delta_{ij} \qquad\qquad (2.33)$$

where $\gamma^{S}$ denotes thermal expansion coefficient and $T_o$ is the ambient temperature. Note that $\gamma^{S}$ in general is temperature dependent.

- Phase transformation strain $\epsilon^{ph}_{ij}$.

The phase transformation strains are derived from the volume fractions of bainite and martensite during phase transformation, that is

$$\epsilon^{ph}_{ij} = \left(\epsilon^{b} + \epsilon^{m}\right)\delta_{ij} \qquad\qquad (2.34)$$

where $\epsilon^{b}$ and $\epsilon^{m}$ are the dilatations due to bainitic and martensitic transformation respectively. The determination of the phase transformation strains will be given more detail in Chapter 4.

## 2.5  Constitutive Equations of Fluid

The total rate of strain component of fluid $\dot{\epsilon}^{F}_{ij}$ is defined by

$$\dot{\epsilon}^{F}_{ij} = \frac{1}{2}(v^{F}_{i,j} + v^{F}_{j,i}) \qquad\qquad (2.35)$$
"""); parts.append(PB)

parts.append(PAGE('17'))
parts.append(r"""
For incompressible thermoviscous fluid, the stress strain rate relation is defined as

$$\sigma^{F}_{ij} = 2\mu^{F}\dot{\epsilon}^{F}_{ij} - P^{F}\delta_{ij} \qquad\qquad (2.36)$$

where $\mu^{F}$ denotes dynamic viscosity and $P^{F}$ is the hydrostatic pressure of fluid defined as

$$P^{F} = -\frac{1}{3}\sigma^{F}_{kk} \qquad\qquad (2.37)$$

Beside the fluid velocity $v^{F}_{i}$, the fluid pressure $P^{F}$ is another parameter to be solved. In solving the fluid pressure, the continuity equation $v^{F}_{i,i} = \dot{\epsilon}^{F}_{ii} = 0$ is joined with the equilibrium equation, resulting in an additional of unknown to be solved. A so called *Penalty method* [38] is introduced in order to eliminate the fluid pressure in solving the unknowns.

we assume that the molten fluid behaves as a slightly incompressible thermoviscous fluid, since $P^{F}$ has to be finite, a very large number $\lambda^{F}$ (Penalty number) is introduced such that

$$\frac{1}{\lambda^{F}}P^{F} + \dot{\epsilon}^{F}_{kk} = 0. \qquad\qquad (2.38)$$

$\lambda^{F}$ ranges $10^{8} \sim 10^{10}\frac{Pa}{sec.}$ depending on particular problem. Substituting (2.38) into (2.36) yields

$$\sigma^{F}_{ij} = 2\mu^{F}\dot{\epsilon}^{F}_{ij} + \lambda^{F}\dot{\epsilon}^{F}_{kk} \qquad\qquad (2.39)$$

## 2.6  Boundary Conditions of the Heat Equation

The heat loss due to convection is written as

$$q_c = h_c(T - T_o) \qquad\qquad (2.40)$$
"""); parts.append(PB)

parts.append(PAGE('18'))
parts.append(r"""
where $h_c$ is the heat transfer coefficient of dry air. The heat loss due to radiation, is expressed as

$$q_r = \sigma\varrho(T^{4} - T_o^{4}) = \sigma\varrho(T^{2} - T_o^{2})(T + T_o)(T - T_o) = h_r(T - T_o) \qquad (2.41)$$

where $h_r$ is the heat transfer coefficient due to radiation defined as

$$h_r = \sigma\varrho(T^{2} - T_o^{2})(T + T_o) \qquad\qquad (2.42)$$

$\sigma$ is the *Stefan-Boltzmann constant*, equal to $5.67 \times 10^{-8}\frac{W}{m^{2}{}^{\circ}K^{4}}$, and $\varrho$ is the *emissivity* of the material. From (2.17), (2.40) and (2.41) we have

$$\begin{aligned}
q &= -(c^{S}K^{S} + c^{F}K^{F})\frac{\partial T}{\partial n} = -K\frac{\partial T}{\partial n} = (q_n + q_c + q_r) = \\
&= q_n + h_c(T - T_o) + \sigma\varrho(T^{4} - T_o^{4}) \\
&= q_n + h_c(T - T_o) + h_r(T - T_o) \qquad\qquad (2.43)
\end{aligned}$$

Consider a welding velocity $v$ and a Gaussian heat input. This type of heat input has been suggested by many authors and is found to be best fitting the real welding heat source. For example, [41], [16] and [4]

$$q_n(x,y) = \frac{-q_{max}}{2\pi r_b^{2}}exp\left(-\frac{(x - x_o)^{2} + (y - y_o)^{2} + (z - (z_o - vt))^{2}}{2r_b^{2}}\right) \qquad (2.44)$$

where $r_b$ denotes the radius of the heat input and $x_o, y_o, z_o$ is the initial coordinate of the heat source at $t = 0$, $q_{max}$ is the maximum heat input at the center of the Gaussian beam where negative sign associated with it designates the heat flux flows inwardly to the weldment, and

$$q_{max} = \eta_q IV \qquad\qquad (2.45)$$

where $\eta_q$ represents *heat efficiency* of heat input, $I$ and $V$ represent the *current* and the *voltage*, respectively. Note that as $r_b \to 0$, (2.44) becomes a point source [57]. Fig. 8.3 indicates a typical shape of the Gaussian heat distribution and Table 7.1 shows some available values of the parameters.
"""); parts.append(PB)

parts.append(PAGE('19'))
parts.append(r"""
## 2.7  Boundary Conditions for the Solid

On the boundary where the displacement are prescribed,

$$u^{S}_{i} = \bar{u}^{S}_{i} \quad on \quad \Gamma_{uS} \qquad\qquad (2.46)$$

and traction prescribed

$$t^{S}_{i} = \bar{t}^{S}_{i} \quad on \quad \Gamma_{tS} \qquad\qquad (2.47)$$

## 2.8  Boundary Conditions for the Fluid

Similarly, the boundary condition for fluid,

$$v^{F}_{i} = \bar{v}^{F}_{i} \quad on \quad \Gamma_{vF} \qquad\qquad (2.48)$$

and

$$t^{F}_{i} = \bar{t}^{F}_{i} \quad on \quad \Gamma_{tF} \qquad\qquad (2.49)$$

The traction boundary conditions of fluid depend on the surface tension resulting from the temperature gradient. The boundary conditions on $y = y_o$ surface is

$$t^{F}_{x} = \frac{\partial T}{\partial x}\frac{\partial \gamma_t}{\partial T}, \qquad v^{F}_{y} = 0 \qquad\qquad (2.50)$$

and on $x = x_o$ surface is

$$t^{F}_{y} = \frac{\partial T}{\partial y}\frac{\partial \gamma_t}{\partial T}, \qquad v^{F}_{x} = 0 \qquad\qquad (2.51)$$

where $\frac{\partial \gamma_t}{\partial T}$ is the surface tension temperature coefficient. Table 7.2 lists the values for some liquid metals.

## 2.9  Molten Solid

During melting, the solid phase gradually transforms to fluid which can sustain only shear force, thus the elastic constants in solid have to be modified in order
"""); parts.append(PB)

parts.append(PAGE('20'))
parts.append(r"""
to simulate the *molten solid* as fluid. Since we treat the fluid as incompressible, we will assume that the molten solid is incompressible, i.e., $\epsilon^{e}_{kk} \sim 0$ in the molten region. Since by setting poisson ratio $\nu^{S}$ to be 0.49999... will cause the system equations to be extremely ill-conditioned, Smelser, R. E. and Richmond, O. [58] recommends that Young's modulus ($E^{S}$) be small ($\sim 10^{-4}$ MPa) in the molten region and linearly decreasing with the temperature in the mixture region, keeping the bulk modulus $\kappa^{S}$ as it is for the solid (Normally $10^{5} \sim 10^{6}$ MPa). Since Young's modulus is small, the shear modulus $\mu^{S}$ ($= \frac{E^{S}}{2(1+\nu^{S})}$) is made much smaller (as fluid) than $\lambda^{S}$ ($\lambda^{S} = \kappa^{S} - \frac{2}{3}\mu^{S}$), as a consequence the poisson ratio $\nu^{S}$ is always one half. That is,

$$\nu^{S} = \frac{3\kappa^{S} - 2\mu^{S}}{6\kappa^{S} + 2\mu^{S}} = \frac{1}{2} \qquad \text{for very small } \mu^{S} \qquad\qquad (2.52)$$

In this way, the system equation is well behaved. Also, in the molten region the total strain rate might be so large that it is difficult to obtain the convergent value of viscoplastic strains numerically in using viscoplastic constitutive equations. Since in the molten solid, the yield stress is relatively low, the viscoplastic stress reaches saturation early. From the stress–strain relation,

$$\sigma^{S}_{ij} = 2\mu^{S}(\epsilon^{S}_{ij} - \epsilon^{th}_{ij} - \epsilon^{ph}_{ij} - \epsilon^{vp}_{ij}) + (k^{S} - \frac{2}{3}\mu^{S})(\epsilon^{S}_{kk} - \epsilon^{th}_{kk} - \epsilon^{ph}_{kk})\delta_{ij} \qquad (2.53)$$

define the so–called *modified total strain* to be

$$\epsilon^{m}_{ij} = \epsilon^{S}_{ij} - \epsilon^{th}_{ij} - \epsilon^{ph}_{ij} \qquad\qquad (2.54)$$

Substituting (2.54) into (2.53) yields

$$\sigma^{S}_{ij} = 2\mu^{S}(\epsilon^{m}_{ij} - \epsilon^{vp}_{ij}) + (k^{S} - \frac{2}{3}\mu^{S})\epsilon^{m}_{kk}\delta_{ij} \qquad\qquad (2.55)$$

Thus, assuming a very small shear modulus $\mu^{S}$ is equivalent to assuming the modified total strain $\epsilon^{m}_{ij}$ to be nearly incompressible, (refer to Penalty method, section 5 in this Chapter.) that is,

$$\epsilon^{m}_{kk} = \epsilon^{S}_{kk} - \epsilon^{th}_{kk} - \epsilon^{ph}_{kk} \sim 0 \qquad\qquad (2.56)$$
"""); parts.append(PB)

parts.append(PAGE('21'))
parts.append(r"""
When the viscoplastic strain is fully developed, we assume

$$\epsilon^{vp}_{ij} \simeq \epsilon^{m}_{ij} = \epsilon^{S}_{ij} - \epsilon^{th}_{ij} - \epsilon^{ph}_{ij} \qquad\qquad (2.57)$$

Instead of applying the constitutive equations, the plastic strain is determined directly from (2.57). Furthermore, substituting of (2.57), (2.56) into (2.55) ensures the stress to be very low.

## 2.10  Solidification

On the contrary, if the molten fluid begins to solidify it gradually becomes harder and difficult to flow. To simulate this phenomena, we simply set the viscosity $\mu^{F}$ to be relatively large ($\sim 10^{10}\frac{Pa}{sec.}$) and linearly decreasing with the temperature increasing in the mixture region.

## 2.11  Grain Growth Orientation

In order to better understand the final distribution of the grain growth orientation, which largely effects the anisotropy of the weldment, it is essential to simulate the grain growth. Typically during solidification, the grain which is solidified from the molten fluid grows is favorably aligned with the direction of heat extraction (temperature gradient) [19]. Also, since the solidifying is a dynamic process, the solidifying crystals always have to change their orientation and re-nucleate along with the transient temperature gradient occurring on the solidification boundary [22]. Thus, we can write the grain growth direction $(G_x, G_y)$ as

$$(G_x, G_y) \propto \nabla T = (T_{,x}, T_{,y}) \qquad\qquad (2.58)$$

the normalization of (2.58) becomes

$$(g_x, g_y) = \frac{1}{\sqrt{(G_x^{2} + G_y^{2})}}(G_x, G_y) = \frac{\nabla T}{|\nabla T|} = \frac{1}{\sqrt{(T_{,x}^{2} + T_{,y}^{2})}}(T_{,x}, T_{,y}) \qquad (2.59)$$
"""); parts.append(PB)

parts.append(PAGE('22'))
parts.append(r"""
# Chapter 3  Discretization

As was described in Chapter 2, not only the heat equation but also the equilibrium equations for the solid and the fluid are so complicated that an analytical solution is not possible and numerical techniques must be resorted to.

Finite Element Method is a most suitable technique for simulations. The basic idea of Finite Element Method is to discretize the whole domain into many small subdomain called "*element*". By applying the field equations locally in every single element and assuming that the unknown parameters inside an element can be interpolated from its nodal values. In discretizing the field equations employing this assumption, one can obtain a local system equation containing the unknown nodal parameters. These nodal parameters can be determined simultaneously after constructing the global system containing all nodal parameters by applying continuity conditions and boundary conditions.

In the following the scheme is for a two dimensional four node – quadrilaterial element. Appendix A will give more details.
"""); parts.append(PB)

parts.append(PAGE('23'))
parts.append(r"""
## 3.1  Discretization of the Heat Equation

Replacing the material derivatives in (2.21) by using (2.10) and (2.11) and putting $\Psi = T$, we have

$$\begin{aligned}
&\underbrace{\int_{\Omega} W(c^{S}\rho^{S}c^{S}_{v} + c^{F}\rho^{F}c^{F}_{v})\frac{\partial T}{\partial t}d\Omega}_{(A)} + \underbrace{\int_{\Omega} W_{,i}(c^{S}K^{S}T_{,i} + c^{F}K^{F}T_{,i})d\Omega}_{(B)} = \\
&\underbrace{\int_{\Omega} Wc^{F}\left(\rho^{F}c^{F}_{v}(v^{F}_{i} - c^{S}v^{S}_{i}) + c^{S}\rho^{S}c^{S}_{v}v^{S}_{i}\right)T_{,i}d\Omega}_{(C)} + \\
&\underbrace{\int_{\Omega} W\left(c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - c^{S}3\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{F}\sigma^{F}_{ij}v^{F}_{i,j} + c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F}\right)d\Omega}_{(D)} - \\
&\underbrace{\int_{\Gamma} W(q_c + q_r)d\Gamma}_{E} - \underbrace{\int_{\Gamma} Wq_n d\Gamma}_{(F)} \qquad\qquad (3.1)
\end{aligned}$$

For a four node-quadrilaterial two dimensional element, a parameter can be interpolated bilinearly by its nodal values. Thus, the temperature $T$ can be written as

$$T = N_1T_1 + N_2T_2 + N_3T_3 + N_4T_4 \qquad\qquad (3.2)$$

where $N_i$ is the shape function determined from the geometry of the element, $T_i$ is the nodal temperature. Substituting (3.2) into (3.1) and integral (A) yields

$$\begin{aligned}
&\int_{\Omega} W(c^{S}\rho^{S}c^{S}_{v} + c^{F}\rho^{F}c^{F}_{v})\frac{\partial T}{\partial t}d\Omega = \\
&\int_{\Omega} W(c^{S}\rho^{S}c^{S}_{v} + c^{F}\rho^{F}c^{F}_{v})\Big[\, N_1 \;\; N_2 \;\; N_3 \;\; N_4 \,\Big]_{1\times4}
\begin{bmatrix} \frac{\partial T_1}{\partial t} \\[2pt] \frac{\partial T_2}{\partial t} \\[2pt] \frac{\partial T_3}{\partial t} \\[2pt] \frac{\partial T_4}{\partial t} \end{bmatrix}_{4\times1} d\Omega \qquad\qquad (3.3)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('24'))
parts.append(r"""
The subscript of the matrix denotes the size of the matrix. Taking $N_i$ as the weighting function $W = N_i$, ($i = 1, 2, 3, 4$), (3.3) yields

$$\begin{aligned}
&\int_{\Omega}(c^{S}\rho^{S}c^{S}_{v} + c^{F}\rho^{F}c^{F}_{v})
\begin{bmatrix} N_1N_1 & N_1N_2 & N_1N_3 & N_1N_4 \\ N_2N_1 & N_2N_2 & N_2N_3 & N_2N_4 \\ N_3N_1 & N_3N_2 & N_3N_3 & N_3N_4 \\ N_4N_1 & N_4N_2 & N_4N_3 & N_4N_4 \end{bmatrix}_{4\times4} d\Omega
\begin{bmatrix} \frac{\partial T_1}{\partial t} \\[2pt] \frac{\partial T_2}{\partial t} \\[2pt] \frac{\partial T_3}{\partial t} \\[2pt] \frac{\partial T_4}{\partial t} \end{bmatrix}_{4\times1} \\
&= (\mathbf{SK1})_{4\times4}\left(\frac{\partial \mathbf{T}}{\partial t}\right)_{4\times1} \qquad\qquad (3.4)
\end{aligned}$$

Similarly, integral (B) in (2.21) becomes

$$\begin{aligned}
&\int_{\Omega} W_{,i}(c^{S}K^{S}T_{,i} + c^{F}K^{F}T_{,i})d\Omega = \\
&\int_{\Omega}(c^{S}K^{S} + c^{F}K^{F})
\begin{bmatrix}
\frac{\partial N_1}{\partial x}\frac{\partial N_1}{\partial x} + \frac{\partial N_1}{\partial y}\frac{\partial N_1}{\partial y} &
\frac{\partial N_1}{\partial x}\frac{\partial N_2}{\partial x} + \frac{\partial N_1}{\partial y}\frac{\partial N_2}{\partial y} &
\frac{\partial N_1}{\partial x}\frac{\partial N_3}{\partial x} + \frac{\partial N_1}{\partial y}\frac{\partial N_3}{\partial y} &
\frac{\partial N_1}{\partial x}\frac{\partial N_4}{\partial x} + \frac{\partial N_1}{\partial y}\frac{\partial N_4}{\partial y} \\
\frac{\partial N_2}{\partial x}\frac{\partial N_1}{\partial x} + \frac{\partial N_2}{\partial y}\frac{\partial N_1}{\partial y} &
\frac{\partial N_2}{\partial x}\frac{\partial N_2}{\partial x} + \frac{\partial N_2}{\partial y}\frac{\partial N_2}{\partial y} &
\frac{\partial N_2}{\partial x}\frac{\partial N_3}{\partial x} + \frac{\partial N_2}{\partial y}\frac{\partial N_3}{\partial y} &
\frac{\partial N_2}{\partial x}\frac{\partial N_4}{\partial x} + \frac{\partial N_2}{\partial y}\frac{\partial N_4}{\partial y} \\
\frac{\partial N_3}{\partial x}\frac{\partial N_1}{\partial x} + \frac{\partial N_3}{\partial y}\frac{\partial N_1}{\partial y} &
\frac{\partial N_3}{\partial x}\frac{\partial N_2}{\partial x} + \frac{\partial N_3}{\partial y}\frac{\partial N_2}{\partial y} &
\frac{\partial N_3}{\partial x}\frac{\partial N_3}{\partial x} + \frac{\partial N_3}{\partial y}\frac{\partial N_3}{\partial y} &
\frac{\partial N_3}{\partial x}\frac{\partial N_4}{\partial x} + \frac{\partial N_3}{\partial y}\frac{\partial N_4}{\partial y} \\
\frac{\partial N_4}{\partial x}\frac{\partial N_1}{\partial x} + \frac{\partial N_4}{\partial y}\frac{\partial N_1}{\partial y} &
\frac{\partial N_4}{\partial x}\frac{\partial N_2}{\partial x} + \frac{\partial N_4}{\partial y}\frac{\partial N_2}{\partial y} &
\frac{\partial N_4}{\partial x}\frac{\partial N_3}{\partial x} + \frac{\partial N_4}{\partial y}\frac{\partial N_3}{\partial y} &
\frac{\partial N_4}{\partial x}\frac{\partial N_4}{\partial x} + \frac{\partial N_4}{\partial y}\frac{\partial N_4}{\partial y}
\end{bmatrix}_{4\times4} d\Omega
\begin{bmatrix} T_1 \\ T_2 \\ T_3 \\ T_4 \end{bmatrix}_{4\times1} \\
&= (\mathbf{SK2})^{\Omega}_{4\times4}\mathbf{T}_{4\times1} \qquad\qquad (3.5)
\end{aligned}$$

integral (C) becomes

$$\begin{aligned}
&\int_{\Omega} Wc^{F}\rho^{F}c^{F}_{v}\left(\rho^{F}c^{F}_{v}(v^{F}_{i} - c^{S}v^{S}_{i}) + c^{S}\rho^{S}c^{S}_{v}v^{S}_{i}\right)T_{,i}d\Omega = \\
&\int_{\Omega} c^{F}
\begin{bmatrix}
(\rho^{F}c^{F}_{v}v^{F}_{x} - \rho^{F}c^{F}_{v}v^{S}_{x} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{x})N_1 & (\rho^{F}c^{F}_{v}v^{F}_{y} - \rho^{F}c^{F}_{v}v^{S}_{y} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{y})N_1 \\
(\rho^{F}c^{F}_{v}v^{F}_{x} - \rho^{F}c^{F}_{v}v^{S}_{x} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{x})N_2 & (\rho^{F}c^{F}_{v}v^{F}_{y} - \rho^{F}c^{F}_{v}v^{S}_{y} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{y})N_2 \\
(\rho^{F}c^{F}_{v}v^{F}_{x} - \rho^{F}c^{F}_{v}v^{S}_{x} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{x})N_3 & (\rho^{F}c^{F}_{v}v^{F}_{y} - \rho^{F}c^{F}_{v}v^{S}_{y} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{y})N_3 \\
(\rho^{F}c^{F}_{v}v^{F}_{x} - \rho^{F}c^{F}_{v}v^{S}_{x} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{x})N_4 & (\rho^{F}c^{F}_{v}v^{F}_{y} - \rho^{F}c^{F}_{v}v^{S}_{y} + c^{S}\rho^{S}c^{S}_{v}v^{S}_{y})N_4
\end{bmatrix}_{4\times2}
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('25'))
parts.append(r"""
$$\begin{bmatrix}
\frac{\partial N_1}{\partial x} & \frac{\partial N_2}{\partial x} & \frac{\partial N_3}{\partial x} & \frac{\partial N_4}{\partial x} \\[2pt]
\frac{\partial N_1}{\partial y} & \frac{\partial N_2}{\partial y} & \frac{\partial N_3}{\partial y} & \frac{\partial N_4}{\partial y}
\end{bmatrix}_{2\times4} d\Omega
\begin{bmatrix} T_1 \\ T_2 \\ T_3 \\ T_4 \end{bmatrix}_{4\times1}
= (\mathbf{TMAT1})_{4\times4}\mathbf{T}_{4\times1} \qquad\qquad (3.6)$$

integral (D) becomes

$$\begin{aligned}
&\int_{\Omega}\begin{bmatrix} N_1 \\ N_2 \\ N_3 \\ N_4 \end{bmatrix}_{4\times1}
\left[\left(c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - c^{S}3\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{F}\sigma^{F}_{ij}v^{F}_{i,j} + c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F}\right)\right]_{1\times1} d\Omega \\
&= (\mathbf{SOURCE})_{4\times1} \qquad\qquad (3.7)
\end{aligned}$$

Assuming that a typical boundary element has two end nodes (node $I$ and node $II$), the boundary integral (E) becomes

$$\begin{aligned}
&\int_{\Gamma_q} W(q_c + q_r)d\Gamma = \\
&\int_{\Gamma_q}(h_c + h_r)
\begin{bmatrix} N_IN_I & N_IN_{II} & 0 & 0 \\ N_{II}N_I & N_{II}N_{II} & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}_{4\times4} d\Gamma
\begin{bmatrix} T_I \\ T_{II} \\ T_{III} \\ T_{IV} \end{bmatrix}_{4\times1} - \\
&\int_{\Gamma_q}(h_c + h_r)T_o
\begin{bmatrix} N_I \\ N_{II} \\ 0 \\ 0 \end{bmatrix}_{4\times1} d\Gamma
= (\mathbf{SK2})^{\Gamma}_{4\times4}\mathbf{T}_{4\times1} - (\mathbf{RAD0})_{4\times1} \qquad\qquad (3.8)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('26'))
parts.append(r"""
The boundary integral (F) is expressed as

$$\int_{\Gamma_q} Wq_n d\Gamma = \int_{\Gamma_q}
\begin{bmatrix} N_IN_I & N_IN_{II} & 0 & 0 \\ N_{II}N_I & N_{II}N_{II} & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{bmatrix}_{4\times4}
\begin{bmatrix} q_I \\ q_{II} \\ 0 \\ 0 \end{bmatrix}_{4\times1} d\Gamma = (\mathbf{HEATBD})_{4\times1} \qquad\qquad (3.9)$$

where

$$q_I = q_n(x_I, y_I), \quad q_{II} = q_n(x_{II}, y_{II}) \qquad\qquad (3.10)$$

which can be determined via (2.44). Gathering (3.4), (3.5), (3.6), (3.7), (3.8) and (3.9), we have

$$\begin{aligned}
&(\mathbf{SK1})_{4\times4}\left(\frac{\partial \mathbf{T}}{\partial t}\right)_{4\times1} + (\mathbf{SK2})^{\Omega}_{4\times4}\mathbf{T}_{4\times1} + (\mathbf{TMAT1})_{4\times4}\mathbf{T}_{4\times1} = \\
&(\mathbf{SOURCE})_{4\times1} - (\mathbf{SK2})^{\Gamma}_{4\times4}\mathbf{T}_{4\times1} + (\mathbf{RAD0})_{4\times1} + (\mathbf{HEATBD})_{4\times1} \qquad\qquad (3.11)
\end{aligned}$$

Reformatting the equation yields

$$(\mathbf{SK1})\left(\frac{\partial \mathbf{T}}{\partial t}\right) + (\mathbf{SK2})\mathbf{T} = (\mathbf{SK3}) \qquad\qquad (3.12)$$

where

$$(\mathbf{SK2}) = (\mathbf{SK2})^{\Omega}_{4\times4} + (\mathbf{SK2})^{\Gamma}_{4\times4} + (\mathbf{TMAT1})_{4\times4} \qquad\qquad (3.13)$$

and

$$(\mathbf{SK3}) = (\mathbf{SOURCE})_{4\times1} + (\mathbf{HEATBD})_{4\times1} + (\mathbf{RAD0})_{4\times1} \qquad (3.14)$$

## 3.2  Time Integration

For the discretized heat equation in (3.12) which involves time derivative, a general implicit method is applied. It is written in a recurrence form as

$$\begin{aligned}
&(\mathbf{SK1})\frac{\mathbf{T}_t - \mathbf{T}_{t-\Delta t}}{\Delta t} + (\mathbf{SK2})\left[\theta\mathbf{T}_t + (1 - \theta)\mathbf{T}_{t-\Delta t}\right] = \\
&\left[\theta(\mathbf{SK3})_t + (1 - \theta)(\mathbf{SK3})_{t-\Delta t}\right] \qquad\qquad (3.15)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('27'))
parts.append(r"""
(3.15) is recast as

$$(\mathbf{TK})_{t-\Delta t}\mathbf{T}_t = (\mathbf{TKF})_t \qquad\qquad (3.16)$$

where

$$\begin{aligned}
(\mathbf{TK})_{t-\Delta t} &= (\mathbf{SK1})_{t-\Delta t} + \theta(\mathbf{SK2})_{t-\Delta t}\Delta t \\
(\mathbf{TKF})_t &= ((\mathbf{SK1})_{t-\Delta t} - \Delta t(1 - \theta)(\mathbf{SK2})_{t-\Delta t})\,\mathbf{T}_{t-\Delta t} + \\
&\quad (\theta(\mathbf{SK3})_t + (1 - \theta)(\mathbf{SK3})_{t-\Delta t})\,\Delta t \qquad\qquad (3.17)
\end{aligned}$$

Since the associated matrices $(\mathbf{SK1}), (\mathbf{SK2})$ and $(\mathbf{SK3})$ depend on the latent heats and the volume fractions of the solid and the fluid, and the volume fractions depend on the current temperature, an iteration scheme is implemented. In order to obtain accurate results (3.16) can be expressed as

$$(\mathbf{TK})^{k-1}_t(\mathbf{T})^{k}_t = (\mathbf{TKF})^{k-1}_t \qquad\qquad (3.18)$$

where the superscript $k$ denotes the $k$-th iteration time before it meets the tolerance

$$Max.\left\{\frac{|(T)^{k}_t - (T)^{k-1}_{t-\Delta t}|}{(T)^{k-1}_{t-\Delta t}}\right\} \le \epsilon \qquad\qquad (3.19)$$

at time $t$.

## 3.3  Discretization of the Grain Growth Orientation

Once the temperature was determined, the evaluation of the average temperature gradient over a element can be written as

$$\begin{aligned}
T_{,x} &= \frac{\partial T}{\partial x} \approx \frac{\int_{\Omega}\left(\frac{\partial N_1}{\partial x}T_1 + \frac{\partial N_2}{\partial x}T_2 + \frac{\partial N_3}{\partial x}T_3 + \frac{\partial N_4}{\partial x}T_4\right)d\Omega}{\int_{\Omega}d\Omega} \\
T_{,y} &= \frac{\partial T}{\partial y} \approx \frac{\int_{\Omega}\left(\frac{\partial N_1}{\partial y}T_1 + \frac{\partial N_2}{\partial y}T_2 + \frac{\partial N_3}{\partial y}T_3 + \frac{\partial N_4}{\partial y}T_4\right)d\Omega}{\int_{\Omega}d\Omega} \qquad\qquad (3.20)
\end{aligned}$$

and the normalized grain growth vector can be found by (2.59). Note that the normalized vector is calculated only when the material undergoes solidification,
"""); parts.append(PB)

parts.append(PAGE('28'))
parts.append(r"""
that is, for a single element the average volume fraction of the solid $c^{S}$ at current time $t$ is greater that at $t - \Delta t$.

## 3.4  Discretization of the Equilibrium Equation of the Solid

In (2.24),

$$\underbrace{\int_{\Omega}\sigma^{S}_{ij}\delta\epsilon^{S}_{ij}d\Omega}_{(G)} = \underbrace{\int_{\Gamma_{tS}} t^{S}_{i}\delta u^{S}_{i}d\Gamma}_{(H)} \qquad\qquad (3.21)$$

Similarly, In two dimension, the displacements of solid $(u^{S}_{i}, i = x, y)$ in a single element can be approximated as

$$\begin{aligned}
u^{S}_{x} &= N_1u^{S}_{1x} + N_2u^{S}_{2x} + N_3u^{S}_{3x} + N_4u^{S}_{4x} \\
u^{S}_{y} &= N_1u^{S}_{1y} + N_2u^{S}_{2y} + N_3u^{S}_{3y} + N_4u^{S}_{4y} \qquad\qquad (3.22)
\end{aligned}$$

where $u^{S}_{ij}, i = 1, 2, 3, 4,\ j = x, y$, denote the nodal displacements in $x$ and $y$ direction respectively. The variation of the strain component can be written as

$$\begin{aligned}
\begin{bmatrix} \delta\epsilon^{S}_{xx} \\ \delta\epsilon^{S}_{yy} \\ \delta\gamma^{S}_{xy} \end{bmatrix}_{3\times1}
&= \begin{bmatrix} \delta\frac{\partial u^{S}_{x}}{\partial x} \\[2pt] \delta\frac{\partial u^{S}_{y}}{\partial y} \\[2pt] \delta\frac{\partial u^{S}_{x}}{\partial y} + \delta\frac{\partial u^{S}_{y}}{\partial x} \end{bmatrix}_{3\times1}
= \begin{bmatrix}
\frac{\partial N_1}{\partial x} & 0 & \frac{\partial N_2}{\partial x} & 0 & \frac{\partial N_3}{\partial x} & 0 & \frac{\partial N_4}{\partial x} & 0 \\[2pt]
0 & \frac{\partial N_1}{\partial y} & 0 & \frac{\partial N_2}{\partial y} & 0 & \frac{\partial N_3}{\partial y} & 0 & \frac{\partial N_4}{\partial y} \\[2pt]
\frac{\partial N_1}{\partial y} & \frac{\partial N_1}{\partial x} & \frac{\partial N_2}{\partial y} & \frac{\partial N_2}{\partial x} & \frac{\partial N_3}{\partial y} & \frac{\partial N_3}{\partial x} & \frac{\partial N_4}{\partial y} & \frac{\partial N_4}{\partial x}
\end{bmatrix}_{3\times8} \\
&\quad \Big[\, \delta u^{S}_{1x} \;\; \delta u^{S}_{1y} \;\; \delta u^{S}_{2x} \;\; \delta u^{S}_{2y} \;\; \delta u^{S}_{3x} \;\; \delta u^{S}_{3y} \;\; \delta u^{S}_{4x} \;\; \delta u^{S}_{4y} \,\Big]^{T}_{8\times1} \\
&= (\mathbf{B})_{3\times8}(\delta\mathbf{u}^{S})_{8\times1} \qquad\qquad (3.23)
\end{aligned}$$

where $[..]^{T}$ is the transpose of the matrix. Similarly, the strain component is

$$\begin{bmatrix} \epsilon^{S}_{xx} \\ \epsilon^{S}_{yy} \\ \gamma^{S}_{xy} \end{bmatrix}_{3\times1}
= \begin{bmatrix}
\frac{\partial N_1}{\partial x} & 0 & \frac{\partial N_2}{\partial x} & 0 & \frac{\partial N_3}{\partial x} & 0 & \frac{\partial N_4}{\partial x} & 0 \\[2pt]
0 & \frac{\partial N_1}{\partial y} & 0 & \frac{\partial N_2}{\partial y} & 0 & \frac{\partial N_3}{\partial y} & 0 & \frac{\partial N_4}{\partial y} \\[2pt]
\frac{\partial N_1}{\partial y} & \frac{\partial N_1}{\partial x} & \frac{\partial N_2}{\partial y} & \frac{\partial N_2}{\partial x} & \frac{\partial N_3}{\partial y} & \frac{\partial N_3}{\partial x} & \frac{\partial N_4}{\partial y} & \frac{\partial N_4}{\partial x}
\end{bmatrix}_{3\times8}$$
"""); parts.append(PB)

parts.append(PAGE('29'))
parts.append(r"""
$$\begin{aligned}
&\Big[\, (u^{S}_{1x})_t \;\; (u^{S}_{1y})_t \;\; (u^{S}_{2x})_t \;\; (u^{S}_{2y})_t \;\; (u^{S}_{3x})_t \;\; (u^{S}_{3y})_t \;\; (u^{S}_{4x})_t \;\; (u^{S}_{4y})_t \,\Big]^{T}_{8\times1} \\
&= (\mathbf{B})_{3\times8}(\mathbf{u}^{S}_{t})_{8\times1} \qquad\qquad (3.24)
\end{aligned}$$

The subscript $t$ in the displacement matrix denotes the displacement of solid at time $t$. In plane problem, the stress–strain relation of solid can be written as

$$\sigma^{S}_{\alpha\beta} = 2\mu^{S}(\epsilon^{S}_{\alpha\beta} - \epsilon^{*}_{\alpha\beta}) + \lambda^{*}\delta_{\alpha\beta}(\epsilon^{S}_{\gamma\gamma} - \epsilon^{*}_{\gamma\gamma}) \quad \alpha, \beta = x, y \qquad\qquad (3.25)$$

where

$$\lambda^{*} = \begin{cases} \lambda^{S}, & \text{for plane strain} \\[4pt] \frac{2\lambda^{S}\mu^{S}}{\lambda^{S} + 2\mu^{S}}, & \text{for plane stress} \end{cases}$$

$$\epsilon^{*}_{\alpha\beta} = \begin{cases} (\epsilon^{vp}_{\alpha\beta} + \epsilon^{th}_{\alpha\beta} + \epsilon^{ph}_{\alpha\beta}) + \nu^{S}(\epsilon^{vp}_{zz} + \epsilon^{th}_{zz} + \epsilon^{ph}_{zz}), & \text{for plane strain} \\[4pt] (\epsilon^{vp}_{\alpha\beta} + \epsilon^{th}_{\alpha\beta} + \epsilon^{ph}_{\alpha\beta}), & \text{for plane stress} \end{cases} \qquad (3.26)$$

and the off–plane components

$$\begin{aligned}
\sigma^{S}_{zz} &= \nu^{S}\sigma_{\gamma\gamma} - E^{S}(\epsilon^{vp}_{zz} + \epsilon^{th}_{zz} + \epsilon^{ph}_{zz}) \qquad\qquad \text{for plane strain} \\
\epsilon^{S}_{zz} &= -\frac{\nu^{S}}{2\mu^{S}(1 + \nu^{S})}\sigma^{S}_{\gamma\gamma} + (\epsilon^{vp}_{zz} + \epsilon^{th}_{zz} + \epsilon^{ph}_{zz}) \quad \text{for plane stress} \qquad (3.27)
\end{aligned}$$

Thus, the stress components can be expressed as

$$\begin{aligned}
\begin{bmatrix} \sigma^{S}_{xx} \\ \sigma^{S}_{yy} \\ \sigma^{S}_{xy} \end{bmatrix}_{3\times1}
&= \begin{bmatrix} 2\mu^{S}_t + \lambda^{*}_t & \lambda^{*}_t & 0 \\ \lambda^{*}_t & 2\mu^{S}_t + \lambda^{*}_t & 0 \\ 0 & 0 & \mu^{S}_t \end{bmatrix}_{3\times3}
\begin{bmatrix} \epsilon^{S}_{xx} \\ \epsilon^{S}_{yy} \\ \gamma^{S}_{xy} \end{bmatrix}_{3\times1} - \\
&\quad \begin{bmatrix} 2\mu^{S}_t + \lambda^{*}_t & \lambda^{*}_t & 0 \\ \lambda^{*}_t & 2\mu^{S}_t + \lambda^{*}_t & 0 \\ 0 & 0 & \mu^{S}_t \end{bmatrix}_{3\times3}
\begin{bmatrix} \epsilon^{*}_{xx} \\ \epsilon^{*}_{yy} \\ \gamma^{*}_{xy} \end{bmatrix}_{3\times1}
= (\mathbf{D}^{S}_{t})_{3\times3}(\epsilon^{S}_{t})_{3\times1} - (\mathbf{D}^{S}_{t})_{3\times3}(\epsilon^{*}_{t})_{3\times1} \qquad (3.28)
\end{aligned}$$

Since the viscoplastic strain depends on the current strain, the necessary iteration procedure might lead to complications. In practice, if the chosen time increment
"""); parts.append(PB)

parts.append(PAGE('30'))
parts.append(r"""
$\Delta t$ is small enough, one can simply use the previous inelastic strains in solving current displacements without losing too much inaccuracy. Consequently, the associated stress is determined by using the elastic modulus at the previous time $t - \Delta t$. Thus, (3.28) can be approximated as

$$\begin{aligned}
&(\mathbf{D}^{S}_{t})_{3\times3}(\epsilon^{S}_{t})_{3\times1} - (\mathbf{D}^{S}_{t})_{3\times3}(\epsilon^{*}_{t})_{3\times1} \simeq (\mathbf{D}^{S}_{t})_{3\times3}(\epsilon^{S}_{t})_{3\times1} \\
&-(\mathbf{D}^{S}_{t-\Delta t})_{3\times3}(\epsilon^{*}_{t-\Delta t})_{3\times1} \qquad\qquad (3.29)
\end{aligned}$$

Substituting (3.23), (3.24) and (3.28), the integral (G) becomes

$$\begin{aligned}
\int_{\Omega}\sigma^{S}_{ij}\delta\epsilon^{S}_{ij}d\Omega &= \int_{\Omega}\Big[\, \delta\epsilon^{S}_{xx} \;\; \delta\epsilon^{S}_{yy} \;\; \delta\gamma^{S}_{xy} \,\Big]_{1\times3}
\begin{bmatrix} \sigma^{S}_{xx} \\ \sigma^{S}_{yy} \\ \sigma^{S}_{xy} \end{bmatrix}_{3\times1} d\Omega \\
&= (\delta\mathbf{u}^{S})^{T}_{1\times8}\int_{\Omega}(\mathbf{B})^{T}_{8\times3}(\mathbf{D}^{S}_{t})_{3\times3}(\mathbf{B})_{3\times8}d\Omega(\mathbf{u}^{S}_{t})_{8\times1} - \\
&\quad (\delta\mathbf{u}^{S})^{T}_{1\times8}\int_{\Omega}(\mathbf{B})^{T}_{8\times3}(\mathbf{D}^{S}_{t-\Delta t})_{3\times3}(\epsilon^{*}_{t-\Delta t})_{3\times1}d\Omega \\
&= (\delta\mathbf{u}^{S})^{T}_{1\times8}(\mathbf{SK})_{8\times8}(\mathbf{u}^{S}_{t})_{8\times1} - (\delta\mathbf{u}^{S})^{T}_{1\times8}(\mathbf{SKP})_{8\times1} \qquad\qquad (3.30)
\end{aligned}$$

For the boundary integral (H), we have

$$\begin{aligned}
\int_{\Gamma_{tS}} t^{S}_{i}\delta u^{S}_{i}d\Gamma &= \int_{\Gamma_{tS}}(\delta\mathbf{u}^{S})^{T}_{1\times8}
\begin{bmatrix} N_1 & 0 \\ 0 & N_1 \\ N_2 & 0 \\ 0 & N_2 \\ N_3 & 0 \\ 0 & N_3 \\ N_4 & 0 \\ 0 & N_4 \end{bmatrix}_{8\times2}
\begin{bmatrix} t^{S}_{x} \\ t^{S}_{y} \end{bmatrix}_{2\times1} d\Gamma \\
&= (\delta\mathbf{u}^{S})^{T}_{1\times8}\int_{\Gamma_{tS}}(\mathbf{N})_{8\times2}(\mathbf{t})_{2\times1}d\Gamma = (\delta\mathbf{u}^{S})^{T}_{1\times8}(\mathbf{f}^{S})_{8\times1} \qquad\qquad (3.31)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('31'))
parts.append(r"""
where $t^{S}_{x}$ and $t^{S}_{y}$ are the average values of traction along $x$ and $y$ direction on a single boundary element. From (3.30) and (3.31), (3.21) becomes

$$(\delta\mathbf{u}^{S})^{T}_{1\times8}(\mathbf{SK})_{8\times8}(\mathbf{u}^{S}_{t})_{8\times1} - (\delta\mathbf{u}^{S})^{T}_{1\times8}(\mathbf{SKP})_{8\times1} = (\delta\mathbf{u}^{S})^{T}_{1\times8}(\mathbf{f}^{S})_{8\times1} \quad (3.32)$$

For a virtual displacement, we have

$$(\mathbf{SK})(\mathbf{u}^{S}_{t}) = (\mathbf{SKP}) + (\mathbf{f}^{S}) \qquad\qquad (3.33)$$

and the strain component as

$$(\epsilon^{S}_{t})_{3\times1} \simeq \frac{\int_{\Omega}(\mathbf{B})_{3\times8}(\mathbf{u}^{S}_{t})_{8\times1}d\Omega}{\int_{\Omega}d\Omega} \qquad\qquad (3.34)$$

In every time increment $\Delta t$, since the increment of the viscoplastic strain is rate sensitive, the total strain rate is determined by

$$(\dot{\epsilon}^{S}_{t})_{3\times1} \simeq \frac{(\epsilon^{S}_{t})_{3\times1} - (\epsilon^{S}_{t-\Delta t})_{3\times1}}{\Delta t} \qquad\qquad (3.35)$$

## 3.5  Discretization of the Equilibrium Equation of the Fluid

From (2.26), the virtual work for the fluid is written as

$$\begin{aligned}
\int_{\Omega}\sigma^{F}_{ij}\delta\dot{\epsilon}^{F}_{ij}d\Omega &= \int_{\Gamma_{tF}} t^{F}_{i}\delta v^{F}_{i}d\Gamma - \int_{\Omega}\rho^{F}\left(\frac{\partial v^{F}_{i}}{\partial t}\right)\delta v^{F}_{i}d\Omega - \\
&\quad \int_{\Omega}\rho^{F}(v^{F}_{j} - c^{S}v^{S}_{j})v^{F}_{i,j}\delta v^{F}_{i}d\Omega + \int_{\Omega}\rho^{F}gn_i\delta v^{F}_{i}d\Omega \qquad\qquad (3.36)
\end{aligned}$$

A "*linearized*" equation by discretizing in the time direction was suggested by Kikuchi, N. [38] thus (3.36) can be formulated as

$$\begin{aligned}
&\theta\underbrace{\int_{\Omega}(\sigma^{F}_{ij})_t\delta\dot{\epsilon}^{F}_{ij}d\Omega}_{(I)} + \hat{\theta}\underbrace{\int_{\Omega}\rho^{F}((v^{F}_{j})_t - c^{S}v^{S}_{j})\frac{\partial(v^{F}_{i})_{t-\Delta t}}{\partial x_j}\delta v^{F}_{i}d\Omega}_{(J)} + \\
&(1 - \hat{\theta})\underbrace{\int_{\Omega}\rho^{F}((v^{F}_{j})_{t-\Delta t} - c^{S}v^{S}_{j})\frac{\partial(v^{F}_{i})_t}{\partial x_j}\delta v^{F}_{i}d\Omega}_{(K)} = -(1 - \theta)\underbrace{\int_{\Omega}(\sigma^{F}_{ij})_{t-\Delta t}\delta\dot{\epsilon}^{F}_{ij}d\Omega}_{(L)} + \\
&\theta\underbrace{\int_{\Gamma_{tF}}(t^{F}_{i})_t\delta v^{F}_{i}d\Gamma}_{(M)} + (1 - \theta)\underbrace{\int_{\Gamma_{tF}}(t^{F}_{i})_{t-\Delta t}\delta v^{F}_{i}d\Gamma}_{(N)} -
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('32'))
parts.append(r"""
$$\underbrace{\int_{\Omega}\rho^{F}\left(\frac{(v^{F}_{i})_t - (v^{F}_{i})_{t-\Delta t}}{\Delta t}\right)\delta v^{F}_{i}d\Omega}_{(O)} + \underbrace{\int_{\Omega}\rho^{F}gn_i\delta v^{F}_{i}d\Omega}_{(P)} \qquad\qquad (3.37)$$

where $(v^{F}_{i})_t$ denotes the fluid velocity component at time $t$ and $\theta, \hat{\theta}$ are the weighting parameters,

$$0 \le \theta \le 1 \qquad and \qquad 0 \le \hat{\theta} \le 1 \qquad\qquad (3.38)$$

This is *General Implicit Method* (or called $\theta$ method ) in which for each time step a set of linear equation is solved. It is known that the choice of values $0, \frac{1}{2}$ and $1$ correspond to forward difference (Euler), mid-difference (Crank-Nicholson) and backward difference respectively. The scheme of $\theta = \frac{2}{3}$ represents Galerkin type of procedure. In our calculation, the scheme is based on $\theta = \hat{\theta} = \frac{2}{3}$.

Referring to (3.30), integral (I) becomes

$$\begin{aligned}
&\int_{\Omega}(\sigma^{F}_{ij})_t\delta\dot{\epsilon}^{F}_{ij}d\Omega = (\delta\mathbf{v}^{F})^{T}_{1\times8}\int_{\Omega}(\mathbf{B})^{T}_{8\times3}(\mathbf{D}^{F}_{t})_{3\times3}(\mathbf{B})_{3\times8}d\Omega(\mathbf{v}^{F}_{t})_{8\times1} = \\
&(\delta\mathbf{v}^{F})^{T}_{1\times8}(\mathbf{fk}_{t})_{8\times8}(\mathbf{v}^{F}_{t})_{8\times1} \qquad\qquad (3.39)
\end{aligned}$$

where

$$(\mathbf{D}^{F}_{t})_{3\times3} = \begin{bmatrix} 2\mu^{F}_t + \lambda^{F}_t & \lambda^{F}_t & 0 \\ \lambda^{F}_t & 2\mu^{F}_t + \lambda^{F}_t & 0 \\ 0 & 0 & \mu^{F}_t \end{bmatrix}_{3\times3} \qquad\qquad (3.40)$$

where $\mu^{F}_t$ and $\lambda^{F}_t$ are the viscosity and the Penalty number of the fluid at time $t$ respectively. The vector of the fluid velocity is given by

$$(\mathbf{v}^{F}_{t})_{8\times1} = \Big[\, (v^{S}_{1x})_t \;\; (v^{S}_{1y})_t \;\; (v^{S}_{2x})_t \;\; (v^{S}_{2y})_t \;\; (v^{S}_{3x})_t \;\; (v^{S}_{3y})_t \;\; (v^{S}_{4x})_t \;\; (v^{S}_{4y})_t \,\Big]^{T}_{8\times1} \qquad (3.41)$$

Similarly, from (3.32), the first term of integral (J) can be written as

$$\int_{\Omega}\rho^{F}(v^{F}_{j})_t\frac{\partial(v^{F}_{i})_{t-\Delta t}}{\partial x_j}\delta v^{F}_{i}d\Omega$$
"""); parts.append(PB)

parts.append(PAGE('33'))
parts.append(r"""
$$\begin{aligned}
&= (\delta\mathbf{v}^{F})_{1\times8}\int_{\Omega}(\mathbf{N})_{8\times2}
\begin{bmatrix} \rho^{F}\frac{\partial(v^{F}_{x})_{t-\Delta t}}{\partial x} & \rho^{F}\frac{\partial(v^{F}_{x})_{t-\Delta t}}{\partial y} \\[4pt] \rho^{F}\frac{\partial(v^{F}_{y})_{t-\Delta t}}{\partial x} & \rho^{F}\frac{\partial(v^{F}_{y})_{t-\Delta t}}{\partial y} \end{bmatrix}_{2\times2}
(\mathbf{N})^{T}_{2\times8}d\Omega(\mathbf{v}^{F}_{t})_{8\times1} \\
&= (\delta\mathbf{v}^{F})_{1\times8}(\mathbf{FK1})_{8\times8}(\mathbf{v}^{F}_{t})_{8\times1} \qquad\qquad (3.42)
\end{aligned}$$

and the second term of integral (J) is

$$\begin{aligned}
&-\int_{\Omega}c^{S}\rho^{F}v^{S}_{j}\frac{\partial(v^{F}_{i})_{t-\Delta t}}{\partial x_j}\delta v^{F}_{i}d\Omega \\
&= -(\delta\mathbf{v}^{F})_{1\times8}\int_{\Omega}(\mathbf{N})_{8\times2}
\begin{bmatrix} \rho^{F}\frac{\partial(v^{F}_{x})_{t-\Delta t}}{\partial x} & \rho^{F}\frac{\partial(v^{F}_{x})_{t-\Delta t}}{\partial y} \\[4pt] \rho^{F}\frac{\partial(v^{F}_{y})_{t-\Delta t}}{\partial x} & \rho^{F}\frac{\partial(v^{F}_{y})_{t-\Delta t}}{\partial y} \end{bmatrix}_{2\times2}
\begin{bmatrix} c^{S}v^{S}_{x} \\[2pt] c^{S}v^{S}_{y} \end{bmatrix}_{2\times1} d\Omega \\
&= -(\delta\mathbf{v}^{F})_{1\times8}(\mathbf{SFORCE})_{8\times1} \qquad\qquad (3.43)
\end{aligned}$$

Integral (K) can be discretized as

$$\begin{aligned}
&\int_{\Omega}\rho^{F}((v^{F}_{j})_{t-\Delta t} - (c^{S}v^{S}_{j})_t)\frac{\partial(v^{F}_{i})_t}{\partial x_j}\delta v^{F}_{i}d\Omega = \\
&(\delta\mathbf{v}^{F})_{1\times8}\int_{\Omega}(\mathbf{N})_{8\times2}
\begin{bmatrix}
\rho^{F}((v^{F}_{x})_{t-\Delta t} - (c^{S}v^{S}_{x})_t) & \rho^{F}((v^{F}_{y})_{t-\Delta t} - (c^{S}v^{S}_{y})_t) & 0 & 0 \\
0 & 0 & \rho^{F}((v^{F}_{x})_{t-\Delta t} - (c^{S}v^{S}_{x})_t) & \rho^{F}((v^{F}_{y})_{t-\Delta t} - (c^{S}v^{S}_{y})_t)
\end{bmatrix}_{2\times4} \\
&\begin{bmatrix}
\frac{\partial N_1}{\partial x} & 0 & \frac{\partial N_2}{\partial x} & 0 & \frac{\partial N_3}{\partial x} & 0 & \frac{\partial N_4}{\partial x} & 0 \\[2pt]
\frac{\partial N_1}{\partial y} & 0 & \frac{\partial N_2}{\partial y} & 0 & \frac{\partial N_3}{\partial y} & 0 & \frac{\partial N_4}{\partial y} & 0 \\[2pt]
0 & \frac{\partial N_1}{\partial x} & 0 & \frac{\partial N_2}{\partial x} & 0 & \frac{\partial N_3}{\partial x} & 0 & \frac{\partial N_4}{\partial x} \\[2pt]
0 & \frac{\partial N_1}{\partial y} & 0 & \frac{\partial N_2}{\partial y} & 0 & \frac{\partial N_3}{\partial y} & 0 & \frac{\partial N_4}{\partial y}
\end{bmatrix}_{4\times8} d\Omega \\
&\Big[\, (v^{F}_{1x})_t \;\; (v^{F}_{1y})_t \;\; (v^{F}_{2x})_t \;\; (v^{F}_{2y})_t \;\; (v^{F}_{3x})_t \;\; (v^{F}_{3y})_t \;\; (v^{F}_{4x})_t \;\; (v^{F}_{4y})_t \,\Big]^{T}_{8\times1} \\
&= (\delta\mathbf{v}^{F})_{1\times8}(\mathbf{FK2})_{8\times8}(\mathbf{v}^{F}_{t})_{8\times1} \qquad\qquad (3.44)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('34'))
parts.append(r"""
By virtue of (3.39), Integral (L) yields

$$\begin{aligned}
&\int_{\Omega}(\sigma^{F}_{ij})_{t-\Delta t}\delta\dot{\epsilon}^{F}_{ij}d\Omega = \\
&(\delta\mathbf{u}^{F})^{T}_{1\times8}\int_{\Omega}(\mathbf{B})^{T}_{8\times3}(\mathbf{D}^{F}_{t-\Delta t})_{3\times3}(\mathbf{B})_{3\times8}d\Omega(\mathbf{v}^{F}_{t-\Delta t})_{8\times1} = (\delta\mathbf{u}^{F})^{T}_{1\times8}(\mathbf{FK3})_{8\times1} \qquad (3.45)
\end{aligned}$$

Integrals (M) and (N) have the similar form and can be written as

$$\begin{aligned}
&\theta\int_{\Gamma_{tF}}(t^{F}_{i})_t\delta v^{F}_{i}d\Gamma + (1 - \theta)\int_{\Gamma_{tF}}(t^{F}_{i})_{t-\Delta t}\delta v^{F}_{i}d\Gamma \\
&= \int_{\Gamma_{tF}}(\delta u^{S})^{T}_{1\times8}
\begin{bmatrix} N_1 & 0 \\ 0 & N_1 \\ N_2 & 0 \\ 0 & N_2 \\ N_3 & 0 \\ 0 & N_3 \\ N_4 & 0 \\ 0 & N_4 \end{bmatrix}_{8\times2}
\begin{bmatrix} \theta(t^{F}_{x})_t - (1 - \theta)(t^{F}_{x})_{t-\Delta t} \\[2pt] \theta(t^{F}_{y})_t - (1 - \theta)(t^{F}_{y})_{t-\Delta t} \end{bmatrix}_{2\times1} d\Gamma \\
&= (\delta\mathbf{v}^{F})^{T}_{1\times8}\int_{\Gamma_{tF}}(\mathbf{N})_{8\times2}(\theta(\mathbf{t}^{F})_t + (1 - \theta)(\mathbf{t}^{F})_{t-\Delta t})_{2\times1}d\Gamma = (\delta\mathbf{v}^{S})^{T}_{1\times8}(\mathbf{f}^{F})_{8\times1} \qquad (3.46)
\end{aligned}$$

The only nonvanish traction component on the welding surface is the surface tension. Thus

$$\begin{aligned}
(t^{F}_{x})_t &= \frac{\partial T}{\partial x}\frac{\partial \gamma_t}{\partial T} \sim \frac{(T_I)_t - (T_{II})_t}{x_I - x_{II}}\frac{\partial \gamma_t}{\partial T} \\
(t^{F}_{y})_t &= \frac{\partial T}{\partial y}\frac{\partial \gamma_t}{\partial T} \sim \frac{(T_I)_t - (T_{II})_t}{y_I - y_{II}}\frac{\partial \gamma_t}{\partial T} \qquad\qquad (3.47)
\end{aligned}$$

where $(T_I)_t, (T_{II})_t$ represent the temperature on a boundary nodes (node $I$ and node $II$) at time $t$ respectively. Integral (O) becomes

$$\int_{\Omega}\rho^{F}\left(\frac{(v^{F}_{i})_t - (v^{F}_{i})_{t-\Delta t}}{\Delta t}\right)\delta v^{F}_{i}d\Omega =$$
"""); parts.append(PB)

parts.append(PAGE('35'))
parts.append(r"""
$$\begin{aligned}
&(\delta\mathbf{v}^{F})_{1\times8}\int_{\Omega}(\mathbf{N})_{8\times2}(\mathbf{N})^{T}_{2\times8}\frac{1}{\Delta t}d\Omega\left((\mathbf{v}^{F}_{t})_{8\times1} - (\mathbf{v}^{F}_{t-\Delta t})_{8\times1}\right) = \\
&(\delta\mathbf{v}^{F})_{1\times8}(\mathbf{FIN1})_{8\times8}(\mathbf{v}^{F}_{t})_{8\times1} - (\delta\mathbf{v}^{F})_{1\times8}(\mathbf{FIN2})_{8\times1} \qquad\qquad (3.48)
\end{aligned}$$

The last integral (P) due to the body force is expressed as

$$\begin{aligned}
&\int_{\Omega}\rho^{F}gn_i\delta v^{F}_{i}d\Omega = \\
&(\delta\mathbf{v}^{F})_{1\times8}\int_{\Omega}(\mathbf{N})_{8\times2}\begin{bmatrix} 0 \\ -\rho^{F}g \end{bmatrix}_{2\times1} d\Omega = (\delta\mathbf{v}^{F})_{1\times8}(\mathbf{FSOURCE})_{8\times1} \qquad\qquad (3.49)
\end{aligned}$$

where $n_i$ is chosen to be the negative y direction. According to *Boussinseq approximation* [27], the density of fluid can be written as

$$\rho^{F} = \rho_o + (T - T_m)\frac{\partial \rho^{F}}{\partial T} \qquad\qquad (3.50)$$

where $\rho^{F}_o$ and $T_m$ are reference density and temperature respectively. The effect of this temperature-dependent body force is interpreted as the buoyancy force effect, which will also induce circulation motion. Substituting (3.39), (3.42), (3.43), (3.44), (3.45), (3.47), (3.48) and (3.49) into (3.37), for arbitrary virtual nodal velocity $(\delta\mathbf{v}^{F})^{T}_{1\times8}$, it becomes

$$\begin{aligned}
&\left[\theta(\mathbf{fk}_t)_{8\times8} + \hat{\theta}(\mathbf{FK1})_{8\times8} + (1 - \hat{\theta})(\mathbf{FK2})_{8\times8} + (\mathbf{FIN1})_{8\times8}\right](\mathbf{v}^{F}_{t})_{8\times1} = \\
&\left[\hat{\theta}(\mathbf{SFORCE})_{8\times1} - (1 - \theta)(\mathbf{FK3})_{8\times1} + (\mathbf{f}^{F})_{8\times1} + (\mathbf{FIN2})_{8\times1} + \right. \\
&\left.(\mathbf{FSOURCE})_{8\times1}\right] \qquad\qquad (3.51)
\end{aligned}$$

or

$$(\mathbf{FK})(\mathbf{v}^{F}_{t}) = (\mathbf{FKF}) \qquad\qquad (3.52)$$

where

$$\begin{aligned}
(\mathbf{FK}) = (\mathbf{FK})_{8\times8} &= \theta(\mathbf{fk}_t)_{8\times8} + \hat{\theta}(\mathbf{FK1})_{8\times8} + (1 - \hat{\theta})(\mathbf{FK2})_{8\times8} + \\
&\quad (\mathbf{FIN1})_{8\times8} \\
(\mathbf{FKF}) = (\mathbf{FKF})_{8\times1} &= \hat{\theta}(\mathbf{SFORCE})_{8\times1} - (1 - \theta)(\mathbf{FK3})_{8\times1} + (\mathbf{f}^{F})_{8\times1} + \\
&\quad (\mathbf{FIN2})_{8\times1} + (\mathbf{FSOURCE})_{8\times1} \qquad\qquad (3.53)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('36'))
parts.append(r"""
# Chapter 4  Phase Changes and Phase Transformation

## 4.1  Melting and Solidification

In a two phase alloy, the material is the mixtures of its components (e.g. *Fe-C, Ag-Cu* and *Cu-Ni* phases) with no chemical reactions involved. Due to their different solubility limits, phase diagram can reveal the co-existing region of solid and the molten fluid in terms of temperature. In particular, carbon steel is used in the analysis. Assuming that the alloy contains $W^{F}$ lb of fluid with $a\%A$ phase and $W^{S}$ lb of solid with $b\%A$ phase, one can write material balance (lever rule) for phase $A$:

$$c(W^{F} + W^{S}) = aW^{F} + bW^{S} \qquad\qquad (4.1)$$

where $c$ is the composition of phase $A$ in the mixture. Recalling that the densities are defined as

$$\rho^{S} = \frac{W^{S}}{V^{S}}, \qquad \rho^{F} = \frac{W^{F}}{V^{F}} \qquad\qquad (4.2)$$

where $V^{S}$ and $V^{F}$ denote the volume of solid and fluid respectively. Substituting (4.2) into (4.1) and multiplying by total volume $V$, we have

$$c\left(\rho^{S}\frac{V^{S}}{V} + \rho^{F}\frac{V^{F}}{V}\right) = a\rho^{S}\frac{V^{S}}{V} + b\rho^{F}\frac{V^{F}}{V} \qquad\qquad (4.3)$$

Since the volume fraction of the solid and the fluid are defined as

$$c^{S} = \frac{V^{S}}{V}, \qquad c^{F} = \frac{V^{F}}{V} \qquad\qquad (4.4)$$
"""); parts.append(PB)

parts.append(PAGE('37'))
parts.append(r"""
(4.3) yields

$$c(\rho^{S}c^{S} + \rho^{F}c^{F}) = a\rho^{S}c^{S} + b\rho^{F}c^{F} \qquad\qquad (4.5)$$

together with

$$c^{S} + c^{F} = 1 \qquad\qquad (4.6)$$

we finally have

$$c^{S} = \frac{\rho^{F}(b - c)}{\rho^{S}(c - a) + \rho^{F}(b - c)}, \qquad c^{F} = \frac{\rho^{S}(c - a)}{\rho^{S}(c - a) + \rho^{F}(b - c)} \qquad (4.7)$$

Based on [22, 50], in binary alloy the equilibrium phase diagram can be idealized by assuming that the solidus and liquidus are straight lines. Thus, from Fig. 4.1, we write

$$\begin{aligned}
\text{Solidus Line}\quad L^{S} : a &= \frac{T - T_i}{T_e - T_i}X_e \\
\text{Liquidus Line}\quad L^{F} : b &= \frac{T - T_i}{T_e - T_i}X_{max} \qquad\qquad (4.8)
\end{aligned}$$

where $X_{max}$ is the maximum solubility of solid and $X_e$ is the *eutectic composition*. Therefore, for given weight fraction $c$ and given temperature $T$, from (4.8) and (4.7), the volume fraction can be found. For the Currently study, we use $Fe - C$ phase diagram and

$$\begin{aligned}
T_i &= 1535^{\circ}C, \qquad T_e = 1130^{\circ}C \\
X_{max} &= 1.7\%, \qquad X_e = 4.3\% \qquad\qquad (4.9)
\end{aligned}$$

the fusion heat of $Fe$ is $119.624\frac{J}{mm^{3}}$.

## 4.2  Phase Transformations

When the temperature of the weldment drops from the melting point to the transformation temperature (range $800^{\circ}C \sim 880^{\circ}C$), phase transformation takes place and $\gamma$ phase (austenite) will transform to pearlite, ferrite, bainite and martensite
"""); parts.append(PB)

parts.append(PAGE('38'))
parts.append(r"""
as the case may be. For steel with high carbon content (more than 0.4 %) During cooling, if the cooling rate is sufficiently rapid, the martensitic transformation will occur by a diffusionless shear mechanism. [52] Thus, for 100% of austenite transform to 100% of martensite, a dilational strain of 0.044 will be generated. The corresponding latent heat due to the transformation ($\gamma \to \delta$) is $6.618\frac{J}{mm^{3}}$ [59]. Since the dilational strain of the Martensitic transformation will effect the distribution of the residual stress, it is important to determine the microstructure distribution during cooling.

In practice, martensitic transformation leads to the embrittlement of the material and induces cold cracking (or hydrogen cracking), which should be avoided. However, this research we chose to develop a general methodology which takes into consideration of the effects of martensitic transformation on the temperature and stress evolution. In several types of welding such as *resistance spot* welding, the cooling rate is extremely high, then martensitic transformation play an important part. It is suggested that the methodology developed in this thesis can be applied.

## 4.3  Avrami Equation and CCT Diagram

The microstructural development in polycrystalline solids as a function of time, temperature and cooling rate is a complex phenomena. The complete descriptions of it is difficult. Primary recrystallization is the processes in which a deformed metal is transformed into a strain-free structure by nucleation and growth. Experimentally it is observed that the recrystallized volume fraction can be fitted by a simple relationship called *Avrami equation* or *Johnson and Mehl's equation*. In general, we write

$$f = 1 - \exp(-\Im) \qquad\qquad (4.10)$$
"""); parts.append(PB)

parts.append(PAGE('39'))
parts.append(r"""
$f$ is the volume fraction generated by phase transformation. The empirical function $\Im$ depends on temperature, cooling time and cooling rate. More specifically, for the volume fraction of pearlite generated from austenite for isothermal condition, the empirical function is given as

$$\Im = \frac{3}{\pi}N(T)G(T)^{3}t^{4} \qquad\qquad (4.11)$$

where $N(T)$ is the nucleation rate, $G(T)$ is the growth rate and $t$ is the cooling time. The equation is valid for a randomly distributed nuclei for long time short time. More general, as suggested by [50],

$$\Im = \kappa t^{\beta} \qquad\qquad (4.12)$$

where $\beta$ is a numerical exponent and is independent of the temperature, whose value can vary from 1 to 4 and $\kappa$, on the other hand, depends on the nucleation growth rates thus it depends on temperature. In our analysis, for lack of precise information, we assume that transforming into all other phases (such as pearlite, ferrite, bainite and martensite) also follow the Avrami equation. By taking

$$\Im = T^{\alpha}t_c^{\beta} \qquad\qquad (4.13)$$

Avrami equation is written as

$$f = 1 - exp\left(-T^{\alpha}t_c^{\beta}\right) \qquad\qquad (4.14)$$

where $t_c$ is the cooling time taken from the phase transformation temperature $T_a$ to the current temperature $(T)_t$, $\alpha$ and $\beta$ depend on the CCT diagram and the current cooling rate. Assuming that the empirical function are unique along any constant cooling curve, the exponents $\alpha$ and $\beta$ are to be determined via CCT diagram and the current cooling rate.

To implement the CCT diagram in the simulation program, curves on CCT diagram are fitted in terms of Chebyshev polynomial by using the least square method. For SAE 1524 steel, from Fig. 4.2 [59], there are
"""); parts.append(PB)

parts.append(PAGE('40'))
parts.append(r"""
- a100($\chi$) : Temperature with 0.001 % austenite begins to transformed (solid line).

- a90($\chi$) : Temperature with 10 % austenite remaining (solid line).

- a50($\chi$) : Temperature with 50 % austenite remaining (solid line).

- a10($\chi$) : Temperature with 90 % austenite remaining. (solid line)

- a00($\chi$) : Temperature with 99.999 % austenite is transformed (solid line).

- bm($\chi$) : Temperature curve between bainite and martensite (dashed line).

- bfp($\chi$) : Temperature curve between bainite, ferrite and pearlite (dashed line).

- fp($\chi$) : Temperature curve between ferrite and pearlite (dashed line).

where $\chi$–axis of the CCT diagram is on a logarithm scale of the diameter of the round bar under loading. The relation between $\chi$ and cooling time is approximated as ^[This approximation is based on [5] in Table 3/2, page 240, for axial cooling time for fractional temperature during air cooling of round steel bars of 0.01 – 2500*mm* diameter]

$$log(t_c) = b_o + b_1\frac{2\chi - \log(0.1) - \log(2500)}{\log(2500) - \log(0.1)} \qquad\qquad (4.15)$$

or

$$\chi = \frac{1}{2}\left(\frac{(log(t_c) - b_o)(log(2500) - log(0.1))}{b_1} + \log(0.1) + \log(2500)\right) \qquad (4.16)$$

The coefficients $b_o$ and $b_1$ are assumed to be temperature dependent and are given as follow:

$$\begin{aligned}
b_o &= c_o + c_1\theta' \\
b_1 &= e_o + e_1\theta' + e_2(2(\theta')^{2} - 1) \qquad\qquad (4.17)
\end{aligned}$$
"""); parts.append(PB)

parts.append(PAGE('41'))
parts.append(r"""
where

$$\begin{aligned}
\theta' &= \frac{2\frac{T}{T_a} - 1.1}{0.7} \\
c_o &= 2.20626887318564, \quad c_1 = 1.23812868667821 \\
e_o &= 6.88511125225169, \quad e_1 = 9.362976704534345 \times 10^{-3} \\
e_2 &= 0.211150819432928 \qquad\qquad (4.18)
\end{aligned}$$

where $T_a$ is the austenitized temperature. For SAE 1524 steel, $T_a = 870^{\circ}C$. For a given time increment and temperature variation, the cooling rate at any instant time is defined as

$$\dot{T}_t = \frac{\Delta T}{\Delta t} = \frac{(T)_t - (T)_{t-\Delta t}}{\Delta t} \qquad\qquad (4.19)$$

We assume that the cooling rate is calculated by

$$\dot{T}_t = \frac{(T)_t - T_a}{t_c} \qquad\qquad (4.20)$$

or

$$t_c = \frac{(T)_t - T_a}{\dot{T}_t} \qquad\qquad (4.21)$$

where $(T)_t$ is the current temperature, $T_a$ is the austenitic transformation temperature, $T_c$ is the time taken from $T_a$ to $(T)_t$. Therefore, by substituting (4.21) into (4.15) to eliminate $t_c$, we have the cooling curve $ccurve(\chi)$ in the CCT diagram

$$ccurve(\chi) = \dot{T}_t\exp\left(b_o + b_1\frac{2\chi - log(0.1) - log(2500)}{log(2500) - log(0.1)}\right) + T_a \qquad (4.22)$$

To locate the current status on the CCT diagram, the procedure is as follows. By giving the current temperature $(T)_t$, and the previous temperature $(T)_{t-\Delta t}$, the constant cooling rate can be obtained from (4.19). Consequently, knowing the current cooling rate $\dot{T}_t$, the equilibrium cooling time $t_c$ can be obtain from (4.21) and the corresponding $\chi$ can be determined from (4.16). We assume that the exponents $\alpha$ and $\beta$ for constant cooling rate at time $(t)$ and temperature
"""); parts.append(PB)

parts.append(PAGE('42'))
parts.append(r"""
$(T)$ can be uniquely determined. Thus, to calculated the exponents $\alpha$ and $\beta$, we first determine the intersection coordinates between crate($\chi$) and a100($\chi$), a90($\chi$),a50($\chi$), a10($\chi$) and a00($\chi$) at $(\overset{1}{\chi}, \overset{1}{T})$, $(\overset{2}{\chi}, \overset{2}{T})$, $(\overset{3}{\chi}, \overset{3}{T})$, $(\overset{4}{\chi}, \overset{4}{T})$ and $(\overset{5}{\chi}, \overset{5}{T})$ respectively. Since the intersection coordinates $(\overset{i}{\chi}, \overset{i}{T})$, $i = 1, 5$ also indicate the volume fractions of austenite transformed (at $\overset{1}{f} = 0.001\%$, $\overset{2}{f} = 10\%$, $\overset{3}{f} = 50\%$, $\overset{4}{f} = 90\%$ and $\overset{5}{f} = 99.999\%$) (in Fig. 4.2). Using the least square method from (4.14), we have

$$\begin{aligned}
\alpha\sum_{i=1}^{5}\overset{i}{T}\,log(\overset{i}{T}) + \beta\sum_{i=1}^{5}log(\overset{i}{T})log(\overset{i}{t_c}) &= \sum_{i=1}^{5}log(\overset{i}{T})log(-log(1 - \overset{i}{f})) \\
\alpha\sum_{i=1}^{5}log(\overset{i}{T})log(\overset{i}{t_c}) + \beta\sum_{i=1}^{5}log(\overset{i}{t_c})log(\overset{i}{t_c}) &= \sum_{i=1}^{5}log(\overset{i}{t_c})log(-log(1 - \overset{i}{f})) \qquad (4.23)
\end{aligned}$$

where $\overset{i}{t_c}$ is the corresponding cooling time determined by substituting $\overset{i}{\chi}$ into (4.15). The exponents $\alpha$ and $\beta$ can be solved numerically and the Avrami equation at the current time and temperature is formed. By substituting the current cooling time $(t_c)$ and current temperature $(T)_t$, the volume fraction of austenite transformed is evaluated by (4.14),

$$f^{t} = 1 - \exp\left(-T_t^{\alpha}t_c^{\beta}\right) \qquad\qquad (4.24)$$

To evaluate the volume fractions of austenite, ferrite, pearlite, bainite and martensite, typically shown in Fig. 4.3, the cooling curve passes through three areas: ferrite, pearlite and bainite. In the illustration the current cooling time and temperature for example, is in the bainite area $(\chi_t, T_t)$. The cooling curve $ccurve(\chi)$ intersets $fp(\chi)$ and $ccurve(\chi)$ and $bfp(\chi)$ at $(\chi^{f}_{sat}, T^{f}_{sat})$ and $(\chi^{bfp}_{sat}, T^{bfp}_{sat})$ respectively. Substituting the three vectors ($(\chi_t, T_t)$, $(\chi^{f}_{sat}, T^{f}_{sat})$ and $(\chi^{bfp}_{sat}, T^{bfp}_{sat})$) into (4.14) with the help of (4.15), we can obtain three volume fractions, say, $f^{f}_{sat}$, $f^{bfp}_{sat}$ and $f^{t}$ respectively. The volume fractions indicate the *total* volume fraction of austenite which as been transformed, the volume fraction of ferrite is

$$f^{f} = f^{f}_{sat} \qquad\qquad (4.25)$$
"""); parts.append(PB)

parts.append(PAGE('43'))
parts.append(r"""
while the pearlite and bainite become

$$\begin{aligned}
f^{p} &= f^{bfp}_{sat} - f^{f}_{sat} \\
f^{b} &= f^{t} - f^{bfp}_{sat} \qquad\qquad (4.26)
\end{aligned}$$

and finally the remaining austenite is

$$f^{a} = 1 - f^{t} \qquad\qquad (4.27)$$

Note that in this case, no martensite phase occurs.

## 4.4  Microstructure and Phase Transformation Strains

In material processing the cooling process is dynamic and the cooling rates at any time vary. Since the phase transformation mechanism would be activated only when austenite exists, We assume that the rate of change of the phase is proportional to the total remaining austenite. Thus we write

$$\dot{f}^{\xi}_{t} \propto f^{a}_{t-\Delta t}, \qquad \xi = f, p, b, m, \qquad \xi \ne a \qquad\qquad (4.28)$$

By using this assumption, shown in Fig. 4.4, a typical cooling process starts at state $A$ (time $t - \Delta t$) and end at state C (time $t$) and the increment of the volume fractions are given as

$$\Delta f^{\xi}_{A \to C} \propto f^{a}_{A}, \qquad \xi = f, p, b, m, \qquad \xi \ne a \qquad\qquad (4.29)$$

Consider a cooling process which starts from $B \longrightarrow C$, where $B$ represents the state with the cooling rate of $C$ but the temperature of $A$, the increment of the volume fractions is given as

$$\Delta f^{\xi}_{B \to C} = f^{\xi}_{C} - f^{f}_{B} \propto f^{a}_{B}, \qquad \xi = f, p, b, m, \qquad \xi \ne a \qquad\qquad (4.30)$$

From (4.29, 4.30), the increment of the volume fractions from $A \longrightarrow C$ can be expressed as

$$\Delta f^{\xi}_{A \to C} = f^{a}_{A}\frac{f^{\xi}_{C} - f^{\xi}_{B}}{f^{a}_{B}}, \qquad \xi = f, p, b, m, \qquad \xi \ne a \qquad\qquad (4.31)$$
"""); parts.append(PB)

parts.append(PAGE('44'))
parts.append(r"""
Thus for nonvanished austenite $f^{a}_{B}$ at $B$ the volume fractions at $C$ after cooling from $A$ are expressed as

$$\begin{aligned}
f^{f}_{C} &= f^{f}_{A} + f^{a}_{A}\frac{f^{f}_{C} - f^{f}_{B}}{f^{a}_{B}}, \qquad f^{p}_{C} = f^{p}_{A} + f^{a}_{A}\frac{f^{p}_{C} - f^{p}_{B}}{f^{a}_{B}}, \\
f^{b}_{C} &= f^{b}_{A} + f^{a}_{A}\frac{f^{b}_{C} - f^{b}_{B}}{f^{a}_{B}}, \qquad f^{m}_{C} = f^{m}_{A} + f^{a}_{A}\frac{f^{m}_{C} - f^{m}_{B}}{f^{a}_{B}}, \qquad\qquad (4.32)
\end{aligned}$$

and the current remaining austenite is

$$f^{a}_{C} = 1 - (f^{f}_{C} + f^{p}_{C} + f^{b}_{C} + f^{m}_{C}) \qquad\qquad (4.33)$$

The formulae (4.32) and (4.33) ensure that the volume fractions of ferrite, pearlite, bainite and martensite always increase even if the cooling rate changes suddenly.

When 100% of austenite transforms to 100% martensite a 0.044 dilation strain will result, the phase transformation strain is expressed as

$$(\epsilon^{m})_t = 0.044\frac{f^{m}_{t}}{3} \qquad\qquad (4.34)$$

Since bainite structure is similar to martensite, it can be taken into account, and the total increment of phase strain becomes

$$(\epsilon^{ph}_{ij})_t = (\epsilon^{m}_{t} + \epsilon^{b}_{t})\delta_{ij} = 0.044\frac{f^{m}_{t} + f^{b}_{t}}{3}\delta_{ij} \qquad\qquad (4.35)$$
""")

build(parts, 'Thesis_Batch02_pp_15-44_v0.2')
