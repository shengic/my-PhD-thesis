# Batch 1 source: scans 1-15 -> book pages i-xii, 1-14
# v0.2  2026-12-19
from mkdocx import *
PB = '\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'
def PAGE(label):
    return ('\n```{=openxml}\n<w:p><w:pPr><w:jc w:val="right"/></w:pPr><w:r><w:rPr><w:sz w:val="18"/><w:color w:val="808080"/></w:rPr>'
            f'<w:t>[original page {label}]</w:t></w:r></w:p>\n```\n')
def C(text):  # centered paragraph
    return f'\n```{{=openxml}}\n<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:t xml:space="preserve">{text}</w:t></w:r></w:p>\n```\n'
def CB(text):  # centered bold
    return f'\n```{{=openxml}}\n<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{text}</w:t></w:r></w:p>\n```\n'
def TOC(rows):
    out=[]
    for r in rows:
        indent={0:0,1:360,2:720,3:1080}[r[0]]
        bold='<w:b/>' if r[0]==0 else ''
        out.append('```{=openxml}\n<w:p><w:pPr><w:spacing w:before="0" w:after="60"/><w:ind w:left="%d"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9000"/></w:tabs></w:pPr>'
                   '<w:r><w:rPr>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r><w:r><w:tab/><w:t>%s</w:t></w:r></w:p>\n```\n' % (indent,bold,r[1],r[2]))
    return '\n'.join(out)

parts=[]
# ---------------- Title page (i) ----------------
parts.append(PAGE('i (title page)'))
parts.append(CB('Modeling Welding – Predicting Residual Stress and Microstructure'))
parts.append(C(''))
parts.append(C('by I Ching Sheng'))
parts.append(C(''))
for l in ['A dissertation submitted to the','Graduate School— New Brunswick','Rutgers, The State University of New Jersey',
          'in partial fulfillment of the requirements','for the degree of','Doctor of Philosophy','Graduate Program in Mechanics',
          'Written under the direction of','Professor Yu Chen','and approved by']:
    parts.append(C(l))
for _ in range(5):
    parts.append(C('________________________________'))
parts.append(C(''))
parts.append(C('New Brunswick, New Jersey'))
parts.append(C('January, 1991'))
parts.append(PB)
# ---------------- copyright ----------------
parts.append(PAGE('copyright page'))
parts.append(C('© 1991'))
parts.append(C('I Ching Sheng'))
parts.append(C('ALL RIGHTS RESERVED'))
parts.append(PB)
# ---------------- ii ----------------
parts.append(PAGE('ii'))
parts.append(CB('ABSTRACT OF THE DISSERTATION'))
parts.append(C(''))
parts.append(CB('Modeling Welding – Predicting Residual Stress and Microstructure'))
parts.append(C(''))
parts.append(C('by I Ching Sheng, Ph.D.'))
parts.append(C('Dissertation Director: Professor Yu Chen'))
parts.append(r"""
Unlike the traditional solid/fluid interface concept, in our model the material is treated as a continuum of multiple phases with changing volume fractions of solid and fluid. The energy equation is coupled to the equilibrium equations through various mechanical work terms. The fluid is treated as thermoviscous and incompressible. The solid is thermoviscoplastic described by Bodner-Partom/Walker type of constitutive equations. Traction free boundary condition is applied on the boundary of solid while surface tension boundary condition is applied on the molten surface. On the fusion line, a moving Gaussian heat source simulates the welding. The weldment is subjected to convection and radiation boundary conditions. The microstructure due to phase transformation is handled by tracking the transient percentage of transformation from one constituent to another. It is determined by a modified Avrami equation and CCT diagram. Implementation of the mathematical model was by ALEFEM (Arbitrary Lagrangian and Eulerian Finite Element Method).

A plane perpendicular to the welding line was chosen for analysis for the solid
""")
parts.append(PB)
parts.append(PAGE('iii'))
parts.append(r"""
model and the solid-fluid model. The temperature, stress distributions, molten pool zone, plastic zone, plastic work, phase distributions, molten flow motion and grain growth orientation were displayed at various stages of welding. The influence of the the change of direction of the circulatory molten flow on the the residual stress was investigated. It was found that the positive surface tension temperature coefficient will result in a downward circulation flow along the seam, deeper penetration and lower residual tensile stress. Under the usual conditions of air cooling there would not be any martensitic transformation for weldable steel. Two computations were made for a fast cooling rate, one with phase transformation and the other without. Results show that the residual stress in the former was still higher than the case of slow cooling, even if the martensitic transformation induced some compressive stress. The residual stress has a tensile maximum near the solidified boundary, and can be reduced considerably when preheating together with postwelding annealing process was used.
""")
parts.append(PB)
# ---------------- iv ----------------
parts.append(PAGE('iv'))
parts.append(CB('Acknowledgements'))
parts.append(r"""
I am grateful to my advisor Professor Yu Chen, not only for his guidance and encouragement, but his understanding and support. From him I learned the skill and the meaning of research.

To Professor M. Denda, W. Mayo, A. N. Norris and G. J. Weng of my Ph.D. committee. I wish to express my sincere thanks for many discussions and advises they have offered me.

I would also like thank Dr. Y. Y. Li for her helpful assistance in the development of my computer program.

The financial supports of NSF and Supercomputer Fellowship, are gratefully acknowledged.
""")
parts.append(PB)
# ---------------- v ----------------
parts.append(PAGE('v'))
parts.append(CB('Dedication'))
parts.append(C(''))
parts.append(C('In memory of my Grandfather,'))
parts.append(C('Mr. Sheng, Hsin Tsai'))
parts.append(C('(August 26, 1891 — April 20, 1990).'))
parts.append(PB)
# ---------------- vi-viii TOC ----------------
parts.append(PAGE('vi'))
parts.append(CB('Table of Contents'))
parts.append(C(''))
toc=[(0,'Abstract','ii'),(0,'Acknowledgements','iv'),(0,'Dedication','iv'),(0,'List of Tables','viii'),(0,'List of Figures','ix'),
(0,'1. Introduction','1'),(0,'2. Mathematical Analysis','8'),
(1,'2.1. Arbitrary Lagrangian and Eulerian Configurations','9'),(1,'2.2. The Heat Equation and its Weighted Residual Expansion','11'),
(1,'2.3. The Virtual Work Statements for the Solid and the Fluid Phases','13'),(1,'2.4. Constitutive Equations of Solid','14'),
(1,'2.5. Constitutive Equations of Fluid','16'),(1,'2.6. Boundary Conditions of the Heat Equation','17'),(1,'2.7. Boundary Conditions for the Solid','19'),
(1,'2.8. Boundary Conditions for the Fluid','19'),(1,'2.9. Molten Solid','19'),(1,'2.10. Solidification','21'),(1,'2.11. Grain Growth Orientation','21'),
(0,'3. Discretization','22'),(1,'3.1. Discretization of the Heat Equation','23'),(1,'3.2. Time Integration','26'),(1,'3.3. Discretization of the Grain Growth Orientation','27')]
parts.append(TOC(toc)); parts.append(PB)
parts.append(PAGE('vii'))
toc=[(1,'3.4. Discretization of the Equilibrium Equation of the Solid','28'),(1,'3.5. Discretization of the Equilibrium Equation of the Fluid','31'),
(0,'4. Phase Changes and Phase Transformation','36'),(1,'4.1. Melting and Solidification','36'),(1,'4.2. Phase Transformations','37'),
(1,'4.3. Avrami Equation and CCT Diagram','38'),(1,'4.4. Microstructure and Phase Transformation Strains','43'),
(0,'5. Constitutive Models of Viscoplasticity','48'),(1,'5.1. The Bodner-Partom Model','48'),(1,'5.2. The Walker Model','50'),
(1,'5.3. Iteration Procedure and Sub-incremental Method','51'),(1,'5.4. Discretization of Bodner-Partom Model','56'),(1,'5.5. Discretization of Walker Model','56'),
(1,'5.6. Some Remarks on Bodner-Partom and Walker Models','57'),
(0,'6. Programming and Flow Chart','60'),(1,'6.1. Control data','62'),(1,'6.2. Subroutines','65'),(1,'6.3. Functions','71'),(1,'6.4. Input and Output Files','73'),
(0,'7. Material Properties','81'),(0,'8. Case Studies and Some Results','89'),(1,'8.1. Study 1: Solid Model','91'),(2,'8.1.1. Temperature','91'),
(2,'8.1.2. Stress in a Thermoelastic Solid','92'),(2,'8.1.3. Stress in a Thermoviscoplastic Solid','94'),(1,'8.2. Study 2: Solid-Fluid Model','96'),(2,'8.2.1. Temperature','97')]
parts.append(TOC(toc)); parts.append(PB)
parts.append(PAGE('viii'))
toc=[(2,'8.2.2. Molten Fluid Flow','97'),(2,'8.2.3. Shape of the Molten Pool','98'),(2,'8.2.4. Stress','99'),(2,'8.2.5. Phase Transformation','100'),
(2,'8.2.6. Temperature Effects of Latent Heat and Mechanical Work','101'),(2,'8.2.7. Grain Growth','102'),
(1,'8.3. Preheating and Postwelding Annealing Process','102'),(1,'8.4. Comparison with the Experimental Results','103'),
(0,'9. Conclusions and Future Work','132'),(1,'9.1. Conclusions','132'),(1,'9.2. Future Work','136'),
(0,'Appendix A. Quadrilaterial Element','137'),(1,'A.1. Area Element','137'),(1,'A.2. Boundary Element','140'),(1,'A.3. Gaussian Quadrature','141'),
(0,'Appendix B. Glossary of Welding Terms','143'),(0,'Appendix C. Computer Program','154'),(0,'References','242'),(0,'Vita','247')]
parts.append(TOC(toc)); parts.append(PB)
# ---------------- ix List of Tables ----------------
parts.append(PAGE('ix'))
parts.append(CB('List of Tables')); parts.append(C(''))
lot=[(1,'7.1. Data of Moving Gaussian Heat Source','83'),(1,'7.2. Surface Tension and Viscosity of Liquid Metals','83'),
(1,'7.3. Temperature Dependent Thermal Properties of Steels','84'),(1,'7.4. Thermal Properties of Metals','85'),(1,'7.5. Physical Properties of Liquid Metals','86'),
(1,'7.6. Constants of Bodner-Partom Constitutive Equation','87'),(1,'7.7. Temperature Dependent Constants of Bodner-Partom Constitutive Equation for B1900+Hf Steel','87'),
(1,'7.8. Temperature Dependent Constants of Walker Constitutive Equation for B1900+Hf','88'),(1,"7.9. Young's Moduli and Poisson's Ratios of Metals",'88'),
(1,'8.1. List of Cpu-time for Different Cases','104'),(1,'A.1. Abscissas and Weighting Factor for Gaussian Integration','142')]
parts.append(TOC(lot)); parts.append(PB)
# ---------------- x-xii List of Figures ----------------
parts.append(PAGE('x'))
parts.append(CB('List of Figures')); parts.append(C(''))
lof_x = r"""
4.1. Equilibrium Phase Diagram of $Fe-C$ .............. 45

4.2. CCT Diagram of SAE 1518-1524 Weldable Steels .............. 46

4.3. Typical Constant Cooling Curve on CCT Diagram .............. 47

4.4. Shifting Strategy for Various Cooling Curves in CCT Diagram .............. 47

5.1. Comparison of Experimental and Calculated Stress-Strain Curves of B1900+Hf Steel at Three Temperatures. .............. 59

6.1. Flow Chart: Main Program .............. 77

6.2. Flow Chart: Subroutine for Temperature .............. 78

6.3. Flow Chart: Subroutine for Solid .............. 79

6.4. Flow Chart: Subroutine for Fluid .............. 80

8.1. Geometry of the Weldment. .............. 105

8.2. FE Mesh of the Welding Plane. .............. 105

8.3. Gaussian Heat Input on $y=0$ Surface .............. 106

8.4. 2-D Temperature Distribution during Heating. (a) on $y = 0\ m$, (b) on $x = 0\ m$. .............. 107

8.5. 2-D Temperature Distribution during Cooling, (a) on $y = 0\ m$, (b) on $x = 0\ m$. .............. 108

8.6. 3-D Temperature at $t = 13\ sec$. .............. 109

8.7. 2-D Stress $\sigma^{S}_{xx}$, (a) on $y = 0\ m$, (b) on $x = 0\ m$., Thermoelastic Model during Heating (solid lines) and Cooling (dashed lines) .............. 110
"""
parts.append(lof_x); parts.append(PB)
parts.append(PAGE('xi'))
parts.append(r"""
8.8. Stress $\sigma^{S}_{xx}$ vs. Temperature $T$ at the origin $x = 0, y = 0$ (solid line) and $x = 0.01\ m$, $y = 0.0066\ m$ (dashed line), Thermoelastic Model. .............. 111

8.9. 3-D Stress $\sigma^{S}_{xx}$ at $t = 10\ sec$., (a) Thermoelastic and (b) Thermoviscoplastic Model. .............. 112

8.10. 3-D Residual Stress $\sigma^{S}_{xx}$, (a) Thermoelastic Model, (b) Thermoviscoplastic Model. .............. 113

8.11. 2-D Stress $\sigma^{S}_{xx}$, (a) on $y = 0\ m$, (b) on $x = 0\ m$., Thermoviscoplastic Model during Heating (solid lines) and Cooling (dashed lines) .............. 114

8.12. Contour Plots of (a) Plastic Zone and (b) Plastic Work. .............. 115

8.13. 2-D Temperature Distributions, (a) on $y = 0\ m$, (b) on $x = 0\ m$. Solid Model (solid line), Solid-Fluid Model (dashed line) .............. 116

8.14. Velocity Vector Plots of (a) Molten Fluid and (b) Volume Fraction Contour Plots of Solid, Calculated by Using Negative Surface Tension Temperature Coefficient. .............. 117

8.15. Velocity Vector Plots of (a) Molten Fluid and (b) Volume Fraction Contour Plots of Solid, Calculated by Using Positive Surface Tension Temperature Coefficient. .............. 118

8.16. 3-D Stress $\sigma^{S}_{xx}$ at $t = 15\ sec$., Solid-Fluid Model, (a) Negative $\frac{\partial \gamma_t}{\partial T}$, (b) Positive $\frac{\partial \gamma_t}{\partial T}$. .............. 119

8.17. 3-D Residual Stress $\sigma^{S}_{xx}$, Solid-Fluid Model, (a) Negative $\frac{\partial \gamma_t}{\partial T}$, (b) Positive $\frac{\partial \gamma_t}{\partial T}$ .............. 120

8.18. 2-D Stress $\sigma^{S}_{xx}$, Calculated by Using Negative Surface Tension Temperature Coefficient, (a) on $y = 0\ m$, (b) on $x = 0\ m$, during Heating (solid lines) and Cooling (dashed lines) .............. 121
"""); parts.append(PB)
parts.append(PAGE('xii'))
parts.append(r"""
8.19. 2-D Stress $\sigma^{S}_{xx}$, Calculated by Using Positive Surface Tension Temperature Coefficient, (a) on $y = 0\ m$, (b) on $x = 0\ m$, during Heating (solid lines) and Cooling (dashed lines) .............. 122

8.20. Stress $\sigma^{S}_{xx}$ vs. Temperature $T$ at origin, (a) Solid Model, Bodner-Partom and Walker Model, (b) Solid-Fluid Model, Bodner-Partom Model. .............. 123

8.21. 3-D Austenite Distribution (a) 27 *sec.*, (b) 28 *sec.*, (c) 29 *sec.* .............. 124

8.22. 3-D Ferrite Distribution, (a) 27 *sec.*, (b) 28 *sec.*, (c) 39 *sec.*, (d) 30 *sec.* .............. 125

8.23. 3-D Pearlite Distribution (a) 27 *sec.*, (b) 28 *sec.*, (c) 39 *sec.*, (d) 30 *sec.* .............. 126

8.24. 3-D Bainite Distribution (a) 27 *sec.*, (b) 28 *sec.*, (c) 29 *sec.* .............. 127

8.25. 2-D Surface Temperature Distributions, with and without Phase Transformation .............. 128

8.26. Comparision of the Residual Stress under Different Cooling Conditions, with and without Phase Transformation .............. 129

8.27. 2-D Normalized Grain Growth Oeientation during Solidification, at (a) 13 sec., (b) 14 sec. and (c) $\infty$ sec. .............. 130

8.28. Calculated and Measured Residual Stresses. .............. 131
"""); parts.append(PB)
# ---------------- Chapter 1 ----------------
parts.append(PAGE('1'))
parts.append(r"""
# Chapter 1  Introduction

Welding is a process in which two materials are jointed together by melting and solidification processes. Welding technology has been growing rapidly in recent years and has caught much attention of many researchers. In recent years, various fusion welding processes such as *resistance spot welding, electroslag welding, friction welding, electron beam welding, ultrasonic welding, gas welding* and *laser welding*... etc. have been well developed. The 6000 km pipelines used to transport natural gas from Ural Mountains to Western Europe, the giant 100,000 ton supertankers, the oil platforms and the aluminum liquid-gas storage tanks [22] are examples of welded construction, demonstrating the great importance of the welding technology. Analysis of the welding process can provide us a better understanding qualitatively as well quantitatively the phenomena involved, thus help to control the process in order to meet the requirements of high strength, toughness and resistance against corrosion and fatigue.

In order to melt a part of the material, a large amount of heat has to be applied on the surface of the weldment. Temperature of the material will increase due to heat conduction. Carslaw, H. S. and Jaeger, J. C. [15] are the first who derived a steady state temperature distribution of a infinite body subjected a moving point heat source. Their analysis provide a typical solution of temperature distribution during welding. In 1977 Cline, H. E. and Anthony, T. R. [20] simulated the heat source as a Gaussian type distribution moving in a infinite body and numerically
"""); parts.append(PB)
parts.append(PAGE('2'))
parts.append(r"""
determined the temperature distribution of the weldment. Their analysis however, assume the weldment is relatively large and no heat convection occurs on the welding surface.

With the aid of more advanced computers tools, numerical analysis has become an indispensable method in handling more complex engineering problems. Finite Difference Method (FDM), Finite Element Method (FEM) and Boundary Element Method (BEM) form the main methodologies because they are the most convenient and effective numerical methods in solving the boundary and initial value problems with complex geometries. The above methods have been used by researchers in determining the temperature and stress distribution among other information needed in welding simulation.

The problem of solid-fluid phase change due to melting and solidifying has been considered as a *Stefan problem* (or *Moving Boundary* or *Free Boundary problems* [21]), An interface between solid and fluid is assumed to exist and is part of the unknowns to be solved. Some simple problems have been solved analytically. However, this method can only be used in two dimensional and simple interface geometry. when steel melts there exists a transition zone between the solid and the fluid phase, usually called *Mushy Zone*, due to the effects of the impurities and the latent heat. Porter, D. A. and Easterling, K. E. [50] observed that there is formation of solidus *dentrites* in the mushy zone. Thus, in the macroscopical level, solid and fluid can be assumed co-existing during certain period of high temperature and thus no interface can be tracked. This binary mixture zone signifies a transition region between pure solid and pure fluid regions. Hence a continuum approach is much more suitable in treating the phase change in welding problems. In our analysis, we treat all the material as a continuum mixture which consists of solid and fluid phases presented by their own volume
"""); parts.append(PB)
parts.append(PAGE('3'))
parts.append(r"""
fractions. In 1965, Eringen, A. C. and Ingram, D [25], following Truesdell, C. and Toupin, R. R. [62], proposed a continuum theory of a multi-constituents medium. They assumed that phase particles can occupy the same material point. Global field equations are presented by summing up individual field equations of the constituents. Hills, R. N. et al. [32] adopted this theory to model the Mushy Zone. Their theoretical approach is quite complicated and only one dimensional freezing problem has been formulated and solved. Our approach to a binary mixture is similarly formulated. Very recently, Bennon, W. D. and Incropera, F. P. [8, 9] utilized the continuum approach and finite difference method to solve a solidification problem. Without keeping track the interfaces, they located the mushy region by the volume fractions of the phases. By exhibiting the appropriate limits of *effective* viscosity, a generalized Navier-Stokes equation was developed in describing the fluid phase when the pure solid is treat as a special fluid which loses viscousness.

Besides the temperature gradient and phase change the molten fluid in the welding pool is subjected to surface tension. The double circulation loops in the welding pool are known to be one of the major influences on the heat penetration, the structure impurities and the properties of the resultant welds. Kou, S and Wang, Y. H [39, 40, 41], Zacharia, T et al. [68, 69] found that for negative surface tension temperature coefficient the surface molten fluid flows outwardly on the surface from the center of the welding source and circulates along the pool resulting in partial penetration. On the other hand, reversing the sign of the surface tension temperature coefficient by adding surface active elements such as *S, O* and *Se* will result full penetration of the welds. This *Marangoni* convection flow is the major effects of the circulating molten flow in the welding pool. Secondary influences such as *buoyancy force* and *electromagnetic force* are found to be much less important than the influence of the Marangoni flow [39]. Zacharia,
"""); parts.append(PB)
parts.append(PAGE('4'))
parts.append(r"""
T et al. in their paper [68], considering non-autogeneous welding, give a fluid velocity fluctuations representation due to different densities of filler material and molten material. However, in their analysis the territory of the molten fluid is determined by the temperature and no information on the solid is given.

When a material is being heated nonuniformly, material at higher temperature tends to expand more than that of at lower temperature. Thus, the former will be subjected to compression. Once the heat source travels away and the temperature drops to the ambient, the vanishing of the thermal gradient will eliminate any thermal stress. Nowacki, W [48] derived analytically a steady state thermoelastic stress field in a infinite body, using Carslaw's moving heat source results [15]. Bryant, M. D. [14] and Barber J. R. [6] solved analytically by a different method the thermal stress distribution in a semi-infinite body under same boundary conditions. The stress in a semi-infinite plate subjected a Gaussian type of moving heat source was given by Sheng, I. C. and Chen, Y. [57].

Researchers on welding have limited themselves to the geometries of either infinite or semi-infinite plane and a thermoelastic material. For an intensive welding source, however, the material would be stressed beyond the elastic range and enters into plasticity. Generally speaking, the material at higher temperature undergoes a extensional plastic deformations. Due to nonlinearity the thermoplastic analysis relies on numerical methods. In recent year, Andersson, B. A. B. [3] and Karlsson, L. [37] analyzed numerically and experimentally the welding of *HT36*-steel, using FEM and von Mises type of yield function. His computed residual stress profile was different than that of the experiment. He attributed his discrepancy to *Bauschinger effect*. Papazoglou, V. J. and Masubuchi, K. [49] used ADINAT/ADINA to obtain the temperature and the residual stress respectively. In order to take into consideration the molten region, they artificially released the
"""); parts.append(PB)
parts.append(PAGE('5'))
parts.append(r"""
plastic strain once melting occurs, in addition, a dip of tensile residual stress was found and the phenomenon was explained as the effect of phase transformation. Rybicki, E. F. et al. [53, 54, 55] modeled girth welding and studied the influence of the pipe thickness. Goldak, J. and his co-researchers [29, 30, 31] provided a series of papers concerning residual stress in welding. A double ellipsoid moving heat source was used to simulate the power input. Since their only interest is in the determination of the residual stress and strain in the solid phase, as soon as the melting temperature is reached it is maintained and the material is made to behave as solid. Recently, Inoue, T. and Wang, Z. [33] proposed Perzyna typed viscoplastic constitutive equation in determining the plastic deformation. The motion of molten fluid was not shown and the transient stress distribution in the melting region was found to be too high.

During cooling two events occur, one is the volumetric dilatation and contraction during melting and solidifying and the other is the volumetric dilatation during martensitic and bainitic transformations [50]. The solidified phase transformation will introduce tensile stress due to its volume contraction while the martensitic and bainitic transformation will generate compressive stress field. In addition, the final microstructure distribution will largely effect its hardness, inhomogeneity and strength of the final welds. Utilizing Continuous Cooling Transformation (CCT) diagram, Papazoglou, V. J. and Masubuchi, K. [49] assumed the volume fractions due to martensitic transformation behave bilinearly with respect to the cooling temperature. Wang, Z. and Inoue, T. [65] expressed the volume fractions in terms of explicit functions of temperature and stress. In order to present the dilatation strain caused by martensitic transformation plasticity, Josefson, B. L. [36] simulated the phase transformation by modifying the yield stress level. He pointed out that the inclusion of an additional transformation strain is physically a better approach. Thus, the tracking of the transient
"""); parts.append(PB)
parts.append(PAGE('6'))
parts.append(r"""
microstructure distributions during cooling would be desirable.

For plastic behavior, various type of constitutive equations have been developed [34], for example, *Bodner-Partom's model* [13], *Walker's* model [63, 64], *Krieg's* model and *Schmidt-Miller's* model [34]. Unified constitutive models in determining plastic viscoplastic strains have several benefits:

- Strain rate sensitivity.

- No yield surface required.

- The internal variables are assumed to be temperature dependent.

- Bauschinger effect can be built in by *back stress* representation.^[Even though Bodner-Partom constitutive model originally does not provide in back stress, Moreno, V. and Jordan, E. H. [47] proposed a modified model in which the back stress can be included.]

Due to the availability of some material data [44, 17, 18], Bodner-Partom and Walker models are chosen in our work.

In the past the researchers paid their attention to either the solid phase or the fluid phase but not both. In our analysis welding material is assumed to have three different zones: the pure solid, the pure fluid and the solid-fluid mixture zones. The territories of the zones are defined by the volume fractions of each. Thus, the zones are considered as a continuum. Based on the mixture theory and the thermodynamical consideration, Sheng, I. C. and Chen, Y. [56] developed a fully-coupled heat equation in which the dilatational work, the plastic work of the solid phase, the mechanical work done by the molten fluid and the latent heat of the phases have been taken into account. The solid phase is assumed to behave as a thermoviscoplastic material and the liquid phase is assumed to be thermoviscous incompressible fluid. According to the curve-fitted CCT diagram,
"""); parts.append(PB)
parts.append(PAGE('7'))
parts.append(r"""
Avrami equation has been modified in order to track the microstructure distributions. Transformation plasticity due to the volumetric changes of the martensitic and bainitic transformation is also proposed.

A finite element code was developed to implement the model for the simulation. The evolution of the phase transformation, temperature field, molten pool, molten fluid motion, plastic zone and residual stress in time sequence will be presented for various parametric studies.
"""); parts.append(PB)
# ---------------- Chapter 2 ----------------
parts.append(PAGE('8'))
parts.append(r"""
# Chapter 2  Mathematical Analysis

In simulating welding the material can be treated as a continuum with three regions : pure solid, pure fluid and solid-fluid transition zones. These three region are defined by the volume fractions of the solid and the fluid phases. A material point with 100 % volume fraction of solid indicates pure solid whereas 100 % volume fraction of fluid is pure fluid (molten solid), the region with nonzero volume fractions of the solid and the fluid is the transition region (mushy zone, partially molten solid, partially solidified fluid). In the transition zone the solid and the fluid phases can co-exist at the same point. Eringen, A. C. and Ingram, D. [25] introduced a continuum in which multi-phase particles can co-occupy the same point. For such a continuum the temperature is assumed to be unique at each material point. The energy balance equation is constructed by the mixture theory and thermodynamical considerations. After the temperature has been solved, the volume fractions of the solid and the fluid are calculated from equilibrium phase diagram. Once the cooling occurs, the phase transformation kinetics is simulated by using modified Avrami equation and CCT diagram such that the microstructure distribution of the pure solid can be determined. In addition, the latent heat due to phase transformations are also generated. Since the volume fractions and the latent heat are functions of temperature, an iterative scheme is necessary.

Due to the relative weak interactions between the solid and the fluid, we further assume that the equilibrium equations of the solid and the fluid are not coupled.
"""); parts.append(PB)
parts.append(PAGE('9'))
parts.append(r"""
Therefore they can be solved separately. Since the temperature and the volume fractions have been solved, the boundaries of three regions are known. In solving the equilibrium equation of the solid, the region which is supposed to be pure fluid made to be like a solid with very low Young's modulus such that the stress is made to vanish. In the transition zone the Young's modulus decreases linearly with the temperature at each material point.

The equilibrium equation of the fluid is solved in a similar way. That is, in the region which is actually to be pure solid, the viscosity is made so high that the velocity is made to vanish. The viscosity is assumed to be decreases with the temperature in the transition zone.

Since the mechanical parameters of the solid and the fluid are solved separately, the stress components are also determined separately. Since the stress in the fluid and that in the solid are different in several order of magnitude, the stress at each material point is actually that in the solid. After welding process is finished, the whole region becomes pure solid and only stress components of the solid are presented.

## 2.1  Arbitrary Lagrangian and Eulerian Configurations

In solid mechanics, if the material undergoes finite deformation, it is more convenient to choose *Lagrangian configuration* such that the observer can keep tracking the activities of any material points. On the other hand, in fluid mechanics the tracking any specific particle is not of interest, an *Eulerian configuration* is chosen. The observers observe the particle which passes through a fixed spatial location.

In the welding problem, since the material melts and solidifies the material particles will change phase between solid and fluid. Neither Lagrangian coordinate
"""); parts.append(PB)
parts.append(PAGE('10'))
parts.append(r"""
nor Eulerian coordinate is appropriate. In order to deal with both phases and choose the proper configuration, we first define the $\xi-$ phase material derivative of a function $\Psi$

$$\frac{D^{\xi}\Psi}{Dt} = \left.\frac{\partial \Psi}{\partial t}\right|_{X^{\xi}} = \left.\frac{\partial \Psi}{\partial t}\right|_{x} + v_i^{\xi}\Psi_{,i} \qquad\qquad (2.1)$$

where $X^{\xi}(x,t)$ is the Lagrangian coordinates of $\xi$ phase, whereas $x(X,t)$ is the Eulerian coordinates, $\Psi_{,i} = \frac{\partial \Psi}{\partial x_i}$. If we now introduce an arbitrary reference phase, then the material derivative will be

$$\frac{D^{ref}\Psi}{Dt} = \left.\frac{\partial \Psi}{\partial t}\right|_{X^{ref}} = \left.\frac{\partial \Psi}{\partial t}\right|_{x} + v_i^{ref}\Psi_{,i} \qquad\qquad (2.2)$$

From (2.1) and (2.2),

$$\frac{D^{\xi}\Psi}{Dt} = \left.\frac{\partial \Psi}{\partial t}\right|_{X^{ref}} + (v_i^{\xi} - v_i^{ref})\Psi_{,i} \qquad\qquad (2.3)$$

(2.3) can be interpreted as follow. The velocity of the reference phase $v_i^{ref}$ is actually the velocity of the point the observer is tracking. If the reference phase velocity is identical to that of the phase velocity, that is, if the observer follows the $\xi-$ particle

$$v_i^{ref} = v_i^{\xi} \qquad\qquad (2.4)$$

the remaining term in (2.3) represents the Lagrangian configuration. On the other hand, if the reference phase velocity vanishes and the observer looks at a spatial point, that is, $v_i^{ref} = 0$ and it is the Eulerian configuration.

Thus, if one chooses a reference phase velocity when the material melts, it is in the Eulerian configuration and when the material solidifies, it becomes the Lagrangian configuration (the observer follows solid particle), it can be written as

$$v_i^{ref} = \varpi v_i^{S} \qquad \text{where} \begin{cases} \varpi = 1 & \text{for pure solid region} \\ \varpi = 0 & \text{for pure fluid region} \end{cases} \qquad\qquad (2.5)$$
"""); parts.append(PB)
parts.append(PAGE('11'))
parts.append(r"""
For convenience, we can choose $\varpi$ to be a continuous function through the regions, hence it must be

$$0 < \varpi < 1 \qquad\qquad (2.6)$$

within the transition region. The most simplest form of $\varpi$ which satisfies (2.5) and (2.6) is the volume fraction of solid $c^{S}$. Thus we choose

$$v_i^{ref} = c^{S} v_i^{S} \qquad\qquad (2.7)$$

Therefore, the material derivative of pure solid phase yields

$$\frac{D^{S}\Psi}{Dt} = \left.\frac{\partial \Psi}{\partial t}\right|_{X^{ref}} \qquad\qquad (2.8)$$

whereas the material derivative of the pure fluid phase becomes

$$\frac{D^{F}\Psi}{Dt} = \left.\frac{\partial \psi}{\partial t}\right|_{X^{ref}} + v_i^{F}\Psi_{,i} \qquad\qquad (2.9)$$

Or more general,

$$\frac{D^{F}\Psi}{Dt} = \left.\frac{\partial \psi}{\partial t}\right|_{X^{ref}} + (v_i^{F} - c^{S} v_i^{S})\Psi_{,i} \qquad\qquad (2.10)$$

$$\frac{D^{S}\Psi}{Dt} = \left.\frac{\partial \Psi}{\partial t}\right|_{X^{ref}} + c^{F} v_i^{S}\Psi_{,i} \qquad\qquad (2.11)$$

where $c^{F} = 1 - c^{S}$ is the volume fraction of the fluid phase. Since (2.10) and (2.11) satisfy both extreme cases (pure solid (2.8) and pure fluid (2.9)), we assume that they are applicable in all three regions.

## 2.2  The Heat Equation and its Weighted Residual Expansion

For the pure solid state, the heat equation is given as [43]

$$(K^{S}T_{,i})_{,i} + \sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - 3\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + \hat{Q}^{S} = \rho^{S}c^{S}_{v}\frac{D^{S}T}{Dt} \qquad\qquad (2.12)$$

where $K^{S}$ denotes the conductivity of solid phase and $\hat{Q}^{S}$ represents the *latent heat* of solid, $\kappa^{S}$ is the bulk modulus of solid and $c^{S}_{v}$ is the specific heat of solid. The
"""); parts.append(PB)
parts.append(PAGE('12'))
parts.append(r"""
second and third term indicate the effects of viscoplastic work and dilatational work on the temperature field respectively. For pure thermoviscous fluid, it is given by [24]

$$(K^{F}T_{,i})_{,i} + \sigma^{F}_{ij}v^{F}_{i,j} + \hat{Q}^{F} = \rho^{F}c^{F}_{v}\frac{D^{F}T}{Dt} \qquad\qquad (2.13)$$

In general, if the material contains not only solid phase but also fluid phase, Sheng, I. C. and Chen, Y. [56] have shown that heat equation can be written as

$$\begin{aligned}
&(c^{S}K^{S}T_{,i})_{,i} + (c^{F}K^{F}T_{,i})_{,i} + c^{S}(\sigma^{S}_{ij} - \rho^{S}\hat{u}^{S}_{i}\hat{u}^{S}_{j})\dot{\epsilon}^{vp}_{ij} + c^{F}(\sigma^{F}_{ij} - \rho^{F}\hat{u}^{F}_{i}\hat{u}^{F}_{j})v^{F}_{i,j} + \\
&c^{S}\rho^{S}g n_i \hat{u}^{S}_{i} + c^{F}\rho^{F}g n_i \hat{u}^{F}_{i} - 3c^{S}\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F} + c^{S}\rho^{S}\frac{D^{S}v^{S}_{i}}{Dt}\hat{u}^{S}_{i} + \\
&c^{F}\rho^{F}\frac{D^{F}v^{F}_{i}}{Dt}\hat{u}^{F}_{i} = c^{S}\rho^{S}c^{S}_{v}\frac{D^{S}T}{Dt} + c^{F}\rho^{F}c^{F}_{v}\frac{D^{F}T}{Dt} \qquad\qquad (2.14)
\end{aligned}$$

where $\hat{u}^{S}_{i}$ and $\hat{u}^{F}_{i}$ denote the diffusive velocity of the solid phase and the fluid phase respectively, whereas $n_i = -\delta_{iz}$ and $g$ is the gravitational acceleration. We further assume that the work done associated with the diffusive motions are negligible comparing with other work terms. This assumption will reduce the heat equation (2.14) to the following

$$\begin{aligned}
&(c^{S}K^{S}T_{,i})_{,i} + (c^{F}K^{F}T_{,i})_{,i} + c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - 3c^{S}\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{F}\sigma^{F}_{ij}v^{F}_{i,j} + \\
&c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F} = c^{S}\rho^{S}c^{S}_{v}\frac{D^{S}T}{Dt} + c^{F}\rho^{F}c^{F}_{v}\frac{D^{F}T}{Dt} \qquad\qquad (2.15)
\end{aligned}$$

Assuming that the boundaries are subjected to heat input ($q_n$), heat convection ($q_c$) and radiation ($q_r$) on $\Gamma_q$

$$q = -K\frac{\partial T}{\partial n} = (q_n + q_c + q_r) \qquad on \quad \Gamma_q \qquad\qquad (2.16)$$

and

$$T = \bar{T} \qquad on \quad \Gamma_T \qquad\qquad (2.17)$$

where $\bar{T}$ is the prescribed temperature on the boundary $\Gamma_T$. $K$ is referred as the conductivity of the mixture, obeying the mixture rule:

$$K = c^{S}K^{S} + c^{F}K^{F} \qquad\qquad (2.18)$$
"""); parts.append(PB)
parts.append(PAGE('13'))
parts.append(r"""
Applying the weight residual procedure to (2.15) and (2.17) yields

$$\begin{aligned}
&\int_{\Omega} W\left((c^{S}K^{S}T_{,i})_{,i} + (c^{F}K^{F}T_{,i})_{,i} + c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - 3c^{S}\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii}\right)d\Omega + \\
&\int_{\Omega} W(c^{F}\sigma^{F}_{ij}v^{F}_{i,j} + c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F})d\Omega - \int_{\Omega} W\left(c^{S}\rho^{S}c^{S}_{v}\frac{D^{S}T}{Dt} + c^{F}\rho^{F}c^{F}_{v}\frac{D^{F}T}{Dt}\right)d\Omega \\
&+ \int_{\Gamma_q} \overline{W}\left(q - (q_n + q_c + q_r)\right)d\Gamma = 0 \qquad\qquad (2.19)
\end{aligned}$$

where $W$ and $\overline{W}$ are defined as the weighting functions in the domain $\Omega$ and on the boundary $\Gamma_q$ intergals respectively. Note that the whole boundary $\Gamma$ is the union of $\Gamma_T$ and $\Gamma_q$, the former is prescribed with the temperature $T$, and the latter, the heat $q$. Applying Divergence theorem, (2.19) become

$$\begin{aligned}
&-\int_{\Gamma_q + \Gamma_T} W q\, d\Gamma - \int_{\Omega} W_{,i}(c^{S}K^{S}T_{,i} + c^{F}K^{F}T_{,i})d\Gamma + \\
&\int_{\Omega} W\left(c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - 3c^{S}\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{F}\sigma^{F}_{ij}v^{F}_{i,j} + c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F}\right)d\Omega - \\
&\int_{\Omega} W\left(c^{S}\rho^{S}c^{S}_{v}\frac{D^{S}T}{Dt} + c^{F}\rho^{F}c^{F}_{v}\frac{D^{F}T}{Dt}\right)d\Omega + \int_{\Gamma_q}\overline{W}\left(q - (q_n + q_c + q_r)\right)d\Gamma = 0 \qquad\qquad (2.20)
\end{aligned}$$

Taking the weighting function $\overline{W}$ to be $W$ and assuming that it satisfies $W = 0$ on $\Gamma_T$, we have

$$\begin{aligned}
&\int_{\Omega} W(c^{S}\rho^{S}c^{S}_{v}\frac{D^{S}T}{Dt} + c^{F}\rho^{F}c^{F}_{v}\frac{D^{F}T}{Dt})d\Omega + \int_{\Omega} W_{,i}(c^{S}K^{S}T_{,i} + c^{F}K^{F}T_{,i})d\Omega = \\
&\int_{\Omega} W\left(c^{S}\sigma^{S}_{ij}\dot{\epsilon}^{vp}_{ij} - 3c^{S}\kappa^{S}\gamma^{S}T\dot{\epsilon}^{e}_{ii} + c^{F}\sigma^{F}_{ij}v^{F}_{i,j} + c^{S}\hat{Q}^{S} + c^{F}\hat{Q}^{F}\right)d\Omega - \\
&\int_{\Gamma_q} W(q_n + q_c + q_r)d\Gamma \qquad\qquad (2.21)
\end{aligned}$$

## 2.3  The Virtual Work Statements for the Solid and the Fluid Phases

The virtual work of solid reads

$$\begin{aligned}
\delta W^{S} = \int_{\Omega}\sigma^{S}_{ij}\delta\epsilon^{S}_{ij}d\Omega &= \int_{\Gamma_{tS}} t^{S}_{i}\delta u^{S}_{i}d\Gamma - \int_{\Omega}\rho^{S}\frac{D^{S}v^{S}_{i}}{Dt}\delta u^{S}_{i}d\Omega + \\
&\int_{\Omega}(\hat{\rho}^{S}(\hat{v}^{S}_{i} - v^{S}_{i}) + \hat{P}^{S}_{i})\delta u^{S}_{i}d\Omega + \int_{\Omega}\rho^{S}g n_i\delta u^{S}_{i}d\Omega \qquad\qquad (2.22)
\end{aligned}$$
"""); parts.append(PB)
parts.append(PAGE('14'))
parts.append(r"""
and for fluid state is

$$\begin{aligned}
\delta W^{F} = \int_{\Omega}\sigma^{F}_{ij}\delta\dot{\epsilon}^{F}_{ij}d\Omega &= \int_{\Gamma_{tF}} t^{F}_{i}\delta v^{F}_{i}d\Gamma - \int_{\Omega}\rho^{F}\frac{D^{F}v^{F}_{i}}{Dt}\delta v^{F}_{i}d\Omega + \\
&\int_{\Omega}(\hat{\rho}^{F}(\hat{v}^{F}_{i} - v^{F}_{i}) + \hat{P}^{F}_{i})\delta v_{i}d\Omega + \int_{\Omega}\rho^{F}g n_i\delta v^{F}_{i}d\Omega \qquad\qquad (2.23)
\end{aligned}$$

$t^{S}_{i}$ and $t^{F}_{i}$ are the traction components of solid and fluid acting on the boundaries of $\Gamma_{tS}$ and $\Gamma_{tF}$. $\hat{\rho}^{S}$ and $\hat{\rho}^{F}$ denote the rates of mass transfer of the solid and fluid phases, $\hat{v}^{S}_{i}$ and $\hat{v}^{F}_{i}$ are the velocity component of $\hat{\rho}^{S}$ and $\hat{\rho}^{F}$, $\hat{P}^{S}_{i}$ and $\hat{P}^{F}_{i}$ the momenta transfer designate of the solid and fluid phases respectively. The momenta $\hat{P}^{S}_{i}$ and $\hat{P}^{F}_{i}$ are assumed to be about due to chemical reaction, in welding simulation since no chemical reactions occur in the mixture region, they are set to vanish. We further assume that the intrinsic velocities ($\hat{v}^{S}_{i}$ and $\hat{v}^{F}_{i}$) of the transferred mass ($\hat{\rho}^{S}$ and $\hat{\rho}^{F}$) to be the same as the phase velocities ($v^{S}_{i}$ and $v^{F}_{i}$), the inertia term and the body force term of the solid phase to be negligible. Thus (2.22) and (2.23) can be written as

$$\delta W^{S} = \int_{\Omega}\sigma^{S}_{ij}\delta\epsilon^{S}_{ij}d\Omega = \int_{\Gamma_{tS}} t^{S}_{i}\delta u^{S}_{i}d\Gamma \qquad\qquad (2.24)$$

and

$$\delta W^{F} = \int_{\Omega}\sigma^{F}_{ij}\delta\dot{\epsilon}^{F}_{ij}d\Omega = \int_{\Gamma_{tF}} t^{F}_{i}\delta v^{F}_{i}d\Gamma - \int_{\Omega}\rho^{F}\frac{D^{F}v^{F}_{i}}{Dt}\delta v^{F}_{i}d\Omega + \int_{\Omega}\rho^{F}g n_i\delta v^{F}_{i}d\Omega \qquad\qquad (2.25)$$

Replacing the material derivative $\frac{D^{F}v^{F}_{i}}{Dt}$ by using (2.10), (2.25) becomes

$$\begin{aligned}
\delta W^{F} = \int_{\Omega}\sigma^{F}_{ij}\delta\dot{\epsilon}^{F}_{ij}d\Omega &= \int_{\Gamma_{tF}} t^{F}_{i}\delta v^{F}_{i}d\Gamma - \int_{\Omega}\rho^{F}\left(\frac{\partial v^{F}_{i}}{\partial t} + (v^{F}_{j} - c^{S}v^{S}_{j})v^{F}_{i,j}\right)d\Omega + \\
&\int_{\Omega}\rho^{F}g n_i\delta v^{F}_{i}d\Omega \qquad\qquad (2.26)
\end{aligned}$$

## 2.4  Constitutive Equations of Solid

The total strain component of solid $\epsilon^{S}_{ij}$ is defined by

$$\epsilon^{S}_{ij} = \frac{1}{2}(u^{S}_{i,j} + u^{S}_{j,i}) \qquad\qquad (2.27)$$
""")

build(parts,'Thesis_Batch01_pp_i-xii_1-14_v0.2')
