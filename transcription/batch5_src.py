# Batch 5 source: scans 61-75 -> book pages 105-134 (Chapter 8 figures, Chapter 9 start)
# v0.1  2026-12-19
from mkdocx import *
parts=[]
def figpage(page, img, caption, width=5.5, pre=None):
    parts.append(PAGE(str(page)))
    if pre: parts.append('\n'+pre+'\n')
    parts.append(FIG(img, caption, width))
    parts.append(PB)

parts.append(PAGE('105'))
parts.append(FIG('figs/fig8_1.png','Figure 8.1: Geometry of the Weldment',4.5))
parts.append(FIG('figs/fig8_2.png','Figure 8.2: FE Mesh of the Welding Plane',5.5))
parts.append(PB)
figpage(106,'figs/fig8_3.png',r'Figure 8.3: Gaussian Heat Input on $y = 0$ Surface',5.5)
figpage(107,'figs/fig8_4.png',r'Figure 8.4: 2-D Temperature Distribution during Heating. (a) on $y = 0\ m$, (b) on $x = 0\ m$.',4.2)
figpage(108,'figs/fig8_5.png',r'Figure 8.5: 2-D Temperature Distribution during Cooling, (a) on $y = 0\ m$, (b) on $x = 0\ m$.',4.2)
figpage(109,'figs/fig8_6.png',r'Figure 8.6: 3-D Temperature at $t = 13\ sec$.',5.5)
figpage(110,'figs/fig8_7.png',r'Figure 8.7: 2-D Stress $\sigma^{S}_{xx}$, (a) on $y = 0\ m$, (b) on $x = 0\ m$., Thermoelastic Model during Heating (solid lines) and Cooling (dashed lines)',4.0)
figpage(111,'figs/fig8_8.png',r'Figure 8.8: Stress $\sigma^{S}_{xx}$ vs. Temperature $T$ at the origin $x = 0, y = 0$ (solid line) and $x = 0.01\ m$, $y = 0.0066\ m$ (dashed line), Thermoelastic Model.',5.5)
figpage(112,'figs/fig8_9.png',r'Figure 8.10: 3-D Stress $\sigma^{S}_{xx}$ at $t = 10\ second$, Thermoelastic and Thermoviscoplastic Model',4.5)
figpage(113,'figs/fig8_10.png',r'Figure 8.11: 3-D Residual Stress $\sigma^{S}_{xx}$, (a) Thermoelastic Model, (b) Thermoviscoplastic Model',4.5)
figpage(114,'figs/fig8_11.png',r'Figure 8.11: 2-D Stress $\sigma^{S}_{xx}$, (a) on $y = 0\ m$, (b) on $x = 0\ m$., Thermoviscoplastic Model during Heating (solid lines) and Cooling (dashed lines)',4.2)
figpage(115,'figs/fig8_12.png','Figure 8.12: Contour Plots of (a) Plastic Zone and (b) Plastic Work.',5.0)
figpage(116,'figs/fig8_13.png',r'Figure 8.13: 2-D Temperature Distributions, (a) on $y = 0\ m$, (b) on $x = 0\ m$. Solid Model (solid line), Solid-Fluid Model (dashed line)',4.0)
figpage(117,'figs/fig8_14.png','Figure 8.14: Velocity Vector Plots of (a) Molten Fluid and (b) Volume Fraction Contour Plots of Solid, Calculated by Using Negative Surface Tension Temperature Coefficient.',3.8,
        pre='')
# insert the note text between figure and caption is not possible with pandoc captions; put note as paragraph before figure (as printed it sits between photo and caption)
parts.insert(len(parts)-1, '\nPhotomicrographs is given by Cielak and Jellison [19] of low-sulfur *304* austenitic stainless steel.\n')
figpage(118,'figs/fig8_15.png','Figure 8.15: Velocity Vector Plots of (a) Molten Fluid and (b) Volume Fraction Contour Plots of Solid, Calculated by Using Positive Surface Tension Temperature Coefficient.',3.8)
parts.insert(len(parts)-1, '\nPhotomicrographs is given by Cielak and Jellison [18] of high-sulfur *304* austenitic stainless steel.\n')
figpage(119,'figs/fig8_16.png',r'Figure 8.16: 3-D Stress $\sigma^{S}_{xx}$ at $t = 15\ sec.$, Solid-Fluid Model, (a) Negative $\frac{\partial \gamma_t}{\partial T}$, (b) Positive $\frac{\partial \gamma_t}{\partial T}$.',4.5)
figpage(120,'figs/fig8_17.png',r'Figure 8.17: 3-D Residual Stress $\sigma^{S}_{xx}$, Solid-Fluid Model, (a) Negative $\frac{\partial \gamma_t}{\partial T}$, (b) Positive $\frac{\partial \gamma_t}{\partial T}$',4.5)
figpage(121,'figs/fig8_18.png',r'Figure 8.18: 2-D Stress $\sigma^{S}_{xx}$, Calculated by Using Negative Surface Tension Temperature Coefficient, (a) on $y = 0\ m$, (b) on $x = 0\ m$, during Heating (solid lines) and Cooling (dashed lines)',4.0)
figpage(122,'figs/fig8_19.png',r'Figure 8.19: 2-D Stress $\sigma^{S}_{xx}$, Calculated by Using Positive Surface Tension Temperature Coefficient, (a) on $y = 0\ m$, (b) on $x = 0\ m$, during Heating (solid lines) and Cooling (dashed lines)',4.0)
figpage(123,'figs/fig8_20.png',r'Figure 8.20: Stress $\sigma^{S}_{xx}$ vs. Temperature $T$ at origin, (a) Solid Model, Bodner-Partom and Walker Model, (b) Solid-Fluid Model, Bodner-Partom Model.',4.6)
figpage(124,'figs/fig8_21.png','Figure 8.21: 3-D Austenite Distribution (a) 27 *sec.*, (b) 28 *sec.*, (c) 29 *sec.*',4.0)
figpage(125,'figs/fig8_22.png','Figure 8.22: 3-D Ferrite Distribution, (a) 27 *sec.*, (b) 28 *sec.*, (c) 39 *sec.*, (d) 30 *sec.*',3.4)
figpage(126,'figs/fig8_23.png','Figure 8.23: 3-D Pearlite Distribution (a) 27 *sec.*, (b) 28 *sec.*, (c) 39 *sec.*, (d) 30 *sec.*',3.4)
figpage(127,'figs/fig8_24.png','Figure 8.24: 3-D Bainite Distribution (a) 27 *sec.*, (b) 28 *sec.*, (c) 29 *sec.*',3.8)
figpage(128,'figs/fig8_25.png','Figure 8.25: 2-D Surface Temperature Distributions, with and without Phase Transformation',5.0)
figpage(129,'figs/fig8_26.png','Figure 8.26: Comparision of the Residual Stress under Different Cooling Conditions, with and without Phase Transformation',5.5)
figpage(130,'figs/fig8_27.png',r'Figure 8.27: 2-D Normalized Grain Growth Oeientation during Solidification, at (a) 13 sec., (b) 14 sec. and (c) $\infty$ sec.',3.6)
figpage(131,'figs/fig8_28.png','Figure 8.28: Calculated and Measured Residual Stresses.',5.5)
parts.insert(len(parts)-1, '\nExperimental and analytical data are given by Andersson, [3].\n')

# ---------------- Chapter 9 ----------------
parts.append(PAGE('132'))
parts.append(r"""
# Chapter 9  Conclusions and Future Work

## 9.1  Conclusions

A continuum formulation which describes the temperature, the molten flow and the stress field in the solid as well as their interactions during welding has been developed. In this model, the solid phase behaves as a thermoviscoplastic solid obeying Bodner-Partom/Walker type constitutive equations, whereas the fluid phase behaves as a thermoviscous incompressible fluid. Two phases are assumed to be co-existing at a material point; pure solid, pure fluid and their transition (solid-fluid mixture) region are defined by the volume fractions of each. Although the phases are nonseparable physically, it is assumed that the volume fractions of each phase are distinguishable at a material point. In the transition region the temperature is assumed to be identical for both phases, thus by virtue of the mixture theory, the energy equation is coupled with the volume fractions, latent heat, dilatational work, plastic work of the solid phase and mechanical work of the fluid phase. Since the volume fractions and latent heat are strongly temperature dependent, determination of the temperature requires iterations. On the other hand, without formulating the equation of barycentric motion for the mixture, our continuum approach utilizes the equilibrium equations of the individual phases in describing the mechanical behaviors. Pure fluid regions are regarded as fictitious solids which lose the resistance to forces, whereas pure solid regions are regarded as fictitious fluids which loss fluidity. This approach permits the use of the same computational framework applying throughout different regions and the
"""); parts.append(PB)
parts.append(PAGE('133'))
parts.append(r"""
need to track phase interfaces are eliminated. Gaussian typed moving heat source is used to represent the welding power traveling on the surface. Sub-increment iterative scheme enhances the computational efficiency for Bodner-Partom and Walker models in describing the plastic deformations. Kinetic phase transformation during cooling is monitored by using the CCT diagram and the Avrami equation. This empirical equation is first constructed by determining the intersections of the austenite transformation curves, then supplied in conjunction with the diagram to obtain the volume fractions of the constituents. By employing finite element method, all field equations are discretized in the space and time domains. The entire welding simulation was carried out in the supercomputers.

Consistent with the objectives of the mathematical modeling, computer program implementation has been achieved which enable us to predict the evolutions of the temperature, the residual stress, the plastic zone, the molten pool zone, the molten flow motion and the microstructure during welding simulation. It is worthwhile to mention that without loss of generality, the validity of the methodology is not restricted only to the welding problems, it is also capable of simulating other material processes such as casting and glass formation which also involves solid-fluid mixture. Note that when the subroutine of the changing of the volume fractions in solid and fluid is deactivated, material processing of single phase system such as quenching, grinding, cutting, forming, etc., can be simulated without altering the methodology.

To test the computer program two hypothetic materials were used. In the elastic solid case the calculation shows zero residual stress, thus the computation was verified. A second test was to assume the materials to be welded are viscoplastic solids, the computation predicts tensile residual stress around the welded region, as it is expected. With these two initial successes a realistic run for solid-fluid
"""); parts.append(PB)
parts.append(PAGE('134'))
parts.append(r"""
model began.

In the residual stress calculation it was observed that as the molten material started to solidify, tensile stress was developed in the direction across the welding line, a local maximum value was situated near the solidified boundary. This stress keeps increasing first and then decreasing to yield the value of the residual stress as the temperature reaches the ambient. The location of the maximum of the residual stress remains to be near the solidified boundary. This fact provides sufficient evidence that the *toe crack* always initializes at the same location.

The role of phase transformation in the welding process depends on the type of welding and the carbon content of the steel. In the sample calculation we chose SAE 1525 weldable steel which has a carbon content less than 0.3 %. For this steel our simulation shows only ferrite and pearlite and a very small amount of bainite are generated. For the type of welding for which the welding line are exposed to the atmosphere in service, hydrogen cracking are likely to occur as hydrogen atom can be diffused to the ferrite-martensite interface or even grain boundaries. Thus it is desirable to control the cooling to avoid martensitic transformation. On the other hand, in the type of welding such as in resistance spot welding or electroslag welding martensitic formation does occur. It is worthwhile to point out that our computer program was designed to be general enough to cover a variety of situations.

Although higher heat input (higher $q_{max}$), more concentrated welding beam (smaller $r_b$) and slower welding velocity (lower $v$) might more or less improve the depth of the penetration, correspondingly it introduces higher tensile stress around the solidified region. Since higher tensile stress will weaken and reduce the service life of the weldment, in order to produce deeper penetration without
""")

build(parts, 'Thesis_Batch05_pp_105-134_v0.2')
