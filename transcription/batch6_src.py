# Batch 6 source: scans 76-89 -> book pages 135-154, 241-247
# v0.1  2026-12-19
from mkdocx import *
from mkdocx import _esc

def GL(term, body):
    """Glossary entry: bold term, hanging indent."""
    return (f'\n```{{=openxml}}\n<w:p><w:pPr><w:ind w:left="720" w:hanging="720"/><w:spacing w:after="120"/></w:pPr>'
            f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{_esc(term)} </w:t></w:r>'
            f'<w:r><w:t xml:space="preserve">{_esc(body)}</w:t></w:r></w:p>\n```\n')

def VITA(year, body):
    return (f'\n```{{=openxml}}\n<w:p><w:pPr><w:ind w:left="1440" w:hanging="1440"/><w:spacing w:after="160"/></w:pPr>'
            f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{_esc(year)}</w:t></w:r><w:r><w:tab/>'
            f'<w:t xml:space="preserve">{_esc(body)}</w:t></w:r></w:p>\n```\n')

def REF(n, body):
    """Reference entry [n] with hanging indent; body is pandoc markdown (italics allowed)."""
    return f'\n[{n}] {body}\n'

parts=[]
# ---------------- 135 ----------------
parts.append(PAGE('135'))
parts.append(r"""
resulting in too high tensile stress, the control of the Marangoni flow is the key to reach the objectives. Since the direction of the circulation depends on the surface tension temperature coefficient, two different computations were made to compare the effects of the coefficients. The results of computation in the welding pool shape and the circulation flow agreed qualitatively with the statements above. It was also found that the positive coefficient, resulting in downward circulation flow along the seam, deeper penetration, narrower molten surface area, provides a much lower residual tensile stress. Hence the utilization of a positive value will give better result. our study shows that use of preheating and annealing is also beneficial in reducing the overall tensile residual stress.

Since the choice of the constitutive equations is an important factor in developing the model, we made comparison studies in the computational aspects of the Bodner-Partom and Walker models. The magnitude of the residual stress calculated from Walker model is slightly lower than that of Bodner-Partom's. The difference is understandable as the Bodner-Partom model does not include Bauchinger effects. Also, since we found that the Walker model requires a much longer iteration time than that of Bodner-Partom model, only latter model was implemented for the solid-fluid material in dealing with its high strain rate (normally $0.01 \sim 0.5\ sec^{-1}$ in the transition region).

The fact that the residual stress calculations by our solid-fluid model, using Andersson's experimental data, showed a remarkable agreement with his measured values, strongly suggests that the solid-fluid model simulates the details in a welding problems in a more realistic way.
"""); parts.append(PB)
# ---------------- 136 ----------------
parts.append(PAGE('136'))
parts.append(r"""
## 9.2  Future Work

Even though the mathematical model could be formulated in three dimensional geometry, in view of cpu-time the program was constructed for two dimensional geometry. For a two dimensional model due to the off-plane constraints the temperature as well as the stress are overestimated. Therefore, a three dimension model would be desirable to simulate the welding process more precisely.

With reference to the softening behaviors of the solid at elevated temperature, infinitesimal strain calculation might be inadequate. Hence a finite deformation formulation would be desirable to more closely describe the large plastic deformations during welding. The current computer program would be modified to suit without too great efforts.

Some improvements in the determination of the volume fractions of the phase transformation would be in order. The current method of constructing the empirical function $\Im$ uses only the cooling time, the temperature and two exponents $\alpha$ and $\beta$ evaluated through the CCT diagram could be improved if more experimental data are made available. Furthermore, the shifting strategy described in the thesis in evaluating the volume fractions during the cooling processing need some experimental verifications.

Parametric studies should be made to vary the beam size, the welding velocity, the cooling conditions for different materials and geometries in closing the most appropriate processing parameters in order to minimize the residual stress effect.

In presenting multitudes of the output of the simulation it is desirable to develop the picture animation to illustrate the history of the complete processing events.
"""); parts.append(PB)
# ---------------- 137 ----------------
parts.append(PAGE('137'))
parts.append(r"""
# Appendix A  Quadrilaterial Element

## A.1  Area Element

In Finite Element Formulation, if the interpolation formulas defined both for the geometric and the parameters (such as displacements of solid, temperature and fluid velocities) are identical, that is, they are using the same shape functions, it is said to be isoparametric. If the geometric interpolation functions are of lower order than the parameters', the element is called subparametric. If the reverse is true, the element is called superparametric [35]. Considering an single quadrilaterial element in global coordinates with four coordinates $(x_i, y_i), i = 1,2,3,4$ shown in figure , we transform global coordinates into so called local coordinates $(\xi_i, \eta_i), i = 1,2,3,4$ (or called dimensionless natural coordinates). The transformed element in the local coordinate forms a square element which four corners located at $(-1,-1), (1,-1), (1,1)$ and $(-1,1)$. Thus, the interpolation can be expressed as

$$\begin{aligned}
x &= \frac{1}{4}[(1-\xi)(1-\eta)x_1 + (1+\xi)(1-\eta)x_2 + (1+\xi)(1+\eta)x_3 + \\
&\qquad (1-\xi)(1+\eta)x_4] \\
y &= \frac{1}{4}[(1-\xi)(1-\eta)y_1 + (1+\xi)(1-\eta)y_2 + (1+\xi)(1+\eta)y_3 + \\
&\qquad (1-\xi)(1+\eta)y_4] \qquad\qquad (A.1)
\end{aligned}$$

in short, we write

$$x = \sum_{i=1,4}^{4} N_i x_i, \qquad y = \sum_{i=1,4}^{4} N_i y_i \qquad\qquad (A.2)$$
"""); parts.append(PB)
# ---------------- 138 ----------------
parts.append(PAGE('138'))
parts.append(r"""
where.

$$\begin{aligned}
N_1 &= \frac{1}{4}(1-\xi)(1-\eta), \qquad N_2 = \frac{1}{4}(1+\xi)(1-\eta) \\
N_3 &= \frac{1}{4}(1+\xi)(1+\eta), \qquad N_4 = \frac{1}{4}(1-\xi)(1+\eta) \qquad\qquad (A.3)
\end{aligned}$$

These expression give the global coordinates in terms of local coordinates of the quadrilaterial. Note that the local coordinates $(\xi, \eta)$ cannot be expressed in terms of the global coordinates $(x, y)$ explicitly due to (A.3) are bilinear. For any continuously differential function $f(x,y)$ in the element, the chain rule of differentiation yield

$$\begin{aligned}
\frac{\partial f}{\partial \xi} &= \frac{\partial f}{\partial x}\frac{\partial x}{\partial \xi} + \frac{\partial f}{\partial y}\frac{\partial y}{\partial \xi} \\
\frac{\partial f}{\partial \eta} &= \frac{\partial f}{\partial x}\frac{\partial x}{\partial \eta} + \frac{\partial f}{\partial y}\frac{\partial y}{\partial \eta} \qquad\qquad (A.4)
\end{aligned}$$

or

$$\begin{bmatrix} \frac{\partial f}{\partial \xi} \\[4pt] \frac{\partial f}{\partial \eta} \end{bmatrix}_{2\times 1} = \begin{bmatrix} \frac{\partial x}{\partial \xi} & \frac{\partial y}{\partial \xi} \\[4pt] \frac{\partial x}{\partial \eta} & \frac{\partial y}{\partial \eta} \end{bmatrix}_{2\times 2} \begin{bmatrix} \frac{\partial f}{\partial x} \\[4pt] \frac{\partial f}{\partial y} \end{bmatrix}_{2\times 1} = \mathbf{J}_{2\times 2}\begin{bmatrix} \frac{\partial f}{\partial x} \\[4pt] \frac{\partial f}{\partial y} \end{bmatrix}_{2\times 1} \qquad\qquad (A.5)$$

If the opposite approach and differentiate $f$ with respect to $x$ and $y$, we have

$$\begin{bmatrix} \frac{\partial f}{\partial x} \\[4pt] \frac{\partial f}{\partial y} \end{bmatrix}_{2\times 1} = \begin{bmatrix} \frac{\partial \xi}{\partial x} & \frac{\partial \eta}{\partial x} \\[4pt] \frac{\partial \xi}{\partial y} & \frac{\partial \eta}{\partial y} \end{bmatrix}_{2\times 2} \begin{bmatrix} \frac{\partial f}{\partial \xi} \\[4pt] \frac{\partial f}{\partial \eta} \end{bmatrix}_{2\times 1} = \mathbf{J}^{-1}_{2\times 2}\begin{bmatrix} \frac{\partial f}{\partial \xi} \\[4pt] \frac{\partial f}{\partial \eta} \end{bmatrix}_{2\times 1} \qquad\qquad (A.6)$$

Where the matrix $\mathbf{J}$ denotes Jacobian matrix. Substituting (A.1) into (A.5), the Jacobian matrix can be decomposed into

$$\begin{aligned}
\mathbf{J}_{2\times 2} = \begin{bmatrix} \frac{\partial x}{\partial \xi} & \frac{\partial y}{\partial \xi} \\[4pt] \frac{\partial x}{\partial \eta} & \frac{\partial y}{\partial \eta} \end{bmatrix}_{2\times 2} &= \begin{bmatrix} -\frac{1}{4}(1-\eta) & \frac{1}{4}(1-\eta) & \frac{1}{4}(1+\eta) & -\frac{1}{4}(1+\eta) \\[4pt] -\frac{1}{4}(1-\xi) & -\frac{1}{4}(1+\xi) & \frac{1}{4}(1+\xi) & \frac{1}{4}(1-\xi) \end{bmatrix}_{2\times 4} \\
&\quad \begin{bmatrix} x_1 & y_1 \\ x_2 & y_2 \\ x_3 & y_3 \\ x_4 & y_4 \end{bmatrix}_{4\times 2} = (\mathbf{D_L})_{2\times 4}(\mathbf{C_N})_{4\times 2} \qquad\qquad (A.7)
\end{aligned}$$
"""); parts.append(PB)
# ---------------- 139 ----------------
parts.append(PAGE('139'))
parts.append(r"""
Writting $\mathbf{J}^{-1}_{2\times 2}$ in terms of $\mathbf{J}_{2\times 2}$,

$$\mathbf{J}^{-1}_{2\times 2} = \frac{\mathbf{J}^{a}_{2\times 2}}{|\mathbf{J}_{2\times 2}|} = \frac{1}{|\mathbf{J}_{2\times 2}|}\begin{bmatrix} \frac{\partial y}{\partial \eta} & -\frac{\partial y}{\partial \xi} \\[4pt] -\frac{\partial x}{\partial \eta} & \frac{\partial x}{\partial \xi} \end{bmatrix}_{2\times 2} \qquad\qquad (A.8)$$

where $\mathbf{J}^{a}_{2\times 2}$ denotes the adjoint matrix of $\mathbf{J}_{2\times 2}$ and $|\mathbf{J}_{2\times 2}|$ is its determinant which is

$$|\mathbf{J}_{2\times 2}| = \frac{\partial y}{\partial \eta}\frac{\partial x}{\partial \xi} - \frac{\partial y}{\partial \xi}\frac{\partial x}{\partial \eta} \qquad\qquad (A.9)$$

Replacing function $f$ by shape functions $N_i, i = 1,2,3,4$ with the help of (A.3) and (A.8), (A.7) finally becomes

$$\begin{aligned}
\frac{\partial N_1}{\partial x} &= \frac{1}{4|\mathbf{J}|}[-(1-\eta)J_{22} + (1-\xi)J_{12}] \\
\frac{\partial N_2}{\partial x} &= \frac{1}{4|\mathbf{J}|}[(1-\eta)J_{22} + (1+\xi)J_{12}] \\
\frac{\partial N_3}{\partial x} &= \frac{1}{4|\mathbf{J}|}[(1+\eta)J_{22} - (1+\xi)J_{12}] \\
\frac{\partial N_4}{\partial x} &= \frac{1}{4|\mathbf{J}|}[-(1+\eta)J_{22} - (1-\xi)J_{12}] \\
\frac{\partial N_1}{\partial y} &= \frac{1}{4|\mathbf{J}|}[(1-\eta)J_{21} - (1-\xi)J_{11}] \\
\frac{\partial N_2}{\partial y} &= \frac{1}{4|\mathbf{J}|}[-(1-\eta)J_{21} - (1+\xi)J_{11}] \\
\frac{\partial N_3}{\partial y} &= \frac{1}{4|\mathbf{J}|}[-(1+\eta)J_{21} + (1+\xi)J_{11}] \\
\frac{\partial N_4}{\partial y} &= \frac{1}{4|\mathbf{J}|}[(1+\eta)J_{21} + (1-\xi)J_{11}] \qquad\qquad (A.10)
\end{aligned}$$

which is useful formulae in discretizating the equilibrium equations. For any two dimensional area integral

$$\int_{\Omega} F(x,y)\,dxdy \qquad\qquad (A.11)$$

after substituting the shape function representations, (A.11) can be transformed into

$$\int_{-1}^{1}\int_{-1}^{1} F(\xi,\eta)|J_{2\times 2}(\xi,\eta)|d\xi d\eta \qquad\qquad (A.12)$$
"""); parts.append(PB)
# ---------------- 140 ----------------
parts.append(PAGE('140'))
parts.append(r"""
## A.2  Boundary Element

In the formulation of either temperature or displacement fields, some boundary integral are involved, similar to the interpolation of domain element, we interpolate the values according to its the boundary values $f_I$ at $(x_I, y_I)$ and $f_{II}$ at $(x_{II}, y_{II})$ by

$$f = f_I N_I + f_{II} N_{II} \qquad\qquad (A.13)$$

where the shape functions are defined by

$$N_I = \frac{1}{2}(1-\xi), \qquad N_{II} = \frac{1}{2}(1+\xi) \qquad\qquad (A.14)$$

where

$$\xi = \frac{2l - l_o}{l_o} \qquad\qquad (A.15)$$

where

$$\begin{aligned}
l_o &= \sqrt{(x_I - x_{II})^2 + (y_I - y_{II})^2} \\
l &= \sqrt{(x - x_I)^2 + (y - y_{II})^2} \qquad\qquad (A.16)
\end{aligned}$$

The corresponding Jacobian is

$$|J_{1\times 1}| = \frac{l_o}{2} \qquad\qquad (A.17)$$

Similarly, for any boundary integral

$$\int_{\Gamma} f(l)\,d\Gamma \qquad\qquad (A.18)$$

it can be replaced as

$$\int_{-1}^{1} f(\xi)\frac{l_o}{2}d\xi \qquad\qquad (A.19)$$

Since the Finite Element formulation always ends up with either domain interval or boundary integral form, besides, the appearance of the determinant of $\mathbf{J}$ in denominator position lead to the impossibility of integrating explicitly, thus, the numerical integration turns out to be the unique method to solve them.
"""); parts.append(PB)
# ---------------- 141 ----------------
parts.append(PAGE('141'))
parts.append(r"""
## A.3  Gaussian Quadrature

It is suggested that one of the most accurate and convenient numerical methods is Gaussian Quadrature. ^[We limit the case that the integrals have no singular behaviors within the intervals.] According to the method, the integral (A.12) can be approximated as

$$\int_{-1}^{1}\int_{-1}^{1} F(\xi,\eta)|J_{2\times 2}(\xi,\eta)|d\xi d\eta \simeq \sum_{i=1}^{n}\sum_{j=1}^{n} R_i R_j f(\xi_i,\eta_j)|J_{2\times 2}(\xi_i,\eta_j)| \qquad\qquad (A.20)$$

where $R_i$ and $R_j$ are weighting factors for the integration points $(\xi_i, \eta_j)$. Similarly, (A.19) is approximated as

$$\int_{-1}^{1} f(\xi)\frac{l_o}{2}d\xi \simeq \sum_{i=1}^{n} R_i f(\xi_i)\frac{l_o}{2} \qquad\qquad (A.21)$$

Table A.1 list some values of integrating points (Abscissas) and weighting factors for different number $n$.
"""); parts.append(PB)
# ---------------- 142  Table A.1 ----------------
parts.append(PAGE('142'))
parts.append(CB('Table A.1: Abscissas and Weighting Factor for Gaussian Integration'))
parts.append(r"""
$$\int_{-1}^{1} f(x)dx \simeq \sum_{i=1}^{n} R_i f(x_i)$$
""")
parts.append(C('Abscissas = ±xᵢ (Zeros of Legendre Polynomials)'))
rows=[('n = 2',''),
('0.57735 02691 89626','1.00000 00000 00000'),
('n = 3',''),
('0.00000 00000 00000','0.88888 88888 88889'),
('0.77459 66692 41483','0.55555 55555 55556'),
('n = 4',''),
('0.33998 10435 84856','0.65214 51548 52546'),
('0.86113 63115 94053','0.34785 48451 37454'),
('n = 5',''),
('0.00000 00000 00000','0.56888 88888 88889'),
('0.53846 93101 05683','0.47862 86704 99366'),
('0.90617 98459 38664','0.23692 68850 56189'),
('n = 6',''),
('0.23861 91860 83197','0.46791 39345 72691'),
('0.66120 93864 66265','0.36076 15730 48139'),
('0.93246 95142 03152','0.17132 44923 79170'),
('n = 7',''),
('0.00000 00000 00000','0.41795 91836 73469'),
('0.40584 51513 77397','0.38183 00505 05119'),
('0.74153 11855 99394','0.27970 53914 89277'),
('0.94910 79123 42759','0.12948 49661 68870')]
tbl='\n| $\\pm x_i$ | $R_i$ |\n|:---:|:---:|\n'
for a,b in rows:
    tbl += (f'| *{a}* | |\n' if b=='' else f'| {a} | {b} |\n')
parts.append(tbl); parts.append(PB)
# ---------------- 143-153 Glossary ----------------
parts.append(PAGE('143'))
parts.append(r"""
# Appendix B  Glossary of Welding Terms

Described by [7], the following welding terms is to explain the meaning of terms commonly used in welding technology:
""")
G=[
('Arc blow','In arc welding, the deflection of the arc by magnetic induced by the welding current or residual magnetism in the workpiece.'),
('Arc welding','A fusion welding process wherein the source of heat is an electric arc.'),
('Argon arc welding','A fusion welding process wherein the source of heat is an electric arc struck between an argon shielded non-consumable tungsten electrode and the work. The filler wire, if required, is added separately.'),
('Atomic hydrogen welding','A fusion welding process wherein hydrogen is dissociated in an arc struck between two tungsten electrodes afterwards recombining to supply the welding heat. The filler wire is add separately.'),
('Autogeneous welding','Fusion welding without a filler metal addition, in which the weld metal is provided by melting of the parent material.'),
('Backward welding','A fusion welding technique in which the source of heat is directed towards the already deposited weld.'),
('Backing bar','A bar of material used for backing up a joint during welding to control penetration at the root and not contiguous with the weld.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('144'))
G=[
('Backing strip','A strip of metal used for backing up a joint during welding and which may or may not be left on after welding.'),
('Backing run','See Sealing run.'),
('Backstep welding','Welding in which increments of a run are deposited in a direction opposite to the general direction of welding.'),
('Bead-on-plane weld','A single run of weld metal deposited on an unbroken surface.'),
('Braze welding','A joining process whereby a brazing type of filler is deposited in a prepared joint using a gas welding technique.'),
('Bronze welding','A joining process whereby a brazing type of filler is deposited in a prepared joint using a arc welding technique. The term is often mistakenly used to describe braze welding operations.'),
('Butt weld','A weld between two members lying approximately in the same plane and not over-lapping.'),
('Carbon arc welding','A fusion welding process wherein the source of heat is an arc struck between the work and a non-consumable carbon electrode. A filler wire may or may not be used. A shielding gas may also be employed.'),
('Carbon dioxide welding','A carbon dioxide shielded metal arc welding process using a continuous consumable bar wire electrode.'),
('Chain intermittent fillet welding','Two lines of intermittent fillet welding on either side of a joint wherein in the fillet welds on one side are opposite those on the other side.'),
('Cold welding','pressure welding at room temperature.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('145'))
G=[
('constant potential power source','A power source, the output voltage/ampere characteristic of which is substantially parallel to the current axis. Ideal for self-adjusting arc welding.'),
('Controlled arc welding','Metal arc welding in which the arc length is kept constant by controlling, from the arc voltage, the rate of feed of the consumable electrode.'),
('Controlled tungsten arc welding','Tungsten arc welding in which the the arc length is controlled from the arc voltage.'),
('Corner weld','An outside weld between two members approximatedly at right angles forming an L.'),
('Cover glass','A clear glass, sometimes gelatin coated, used in welders\u2019 helmets and had shields to protect the filter glass from spatter and fumes.'),
('Crater','A depression left in the weld metal at the termination of a run.'),
('Diffusion bonding','A joining process wherein the component part are held together under a pressure two low to caused significant plastic deformation, generally at an elevated temperature. The resultant atomic diffusion causes bonding, sometimes which the formation of a liquid phase.'),
('Dip transfer','A mode of particle transfer in gas-shielded metal arc welding wherein use is made of controlled short circuits between electrode and pool.'),
('Downhand weld','see Flat position weld.'),
('Drooping characteristic power source','A power source, the output voltage of which falls as current demand increases. Necessary for metal arc welding and controlled-arc welding.'),
('Edge weld','A weld between the edges of two or more parallel and faying members.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('146'))
G=[
('Electrogas welding','A vertical butt welding process using a gas-shielded consumable electrode to deposit metal into a molten pool held in place by moving dams which move upwards are the joint is made.'),
('Electron beam welding','A fusion welding process employing a high voltage focused electron beam.'),
('Electro-slag welding','A vertical butt welding process for thick steel in which the filler metal electrode is melted in a rising bath of conducting slag held in position by moving dams.'),
('Explosive welding','A pressure welding process employing the energy from the controlled explosion of sheet explosive to effect joining.'),
('Face of welding','The exposed surface of a fusion weld on the side from which welding was carried out.'),
('Faying surface','That surface of a member which is in contact with another member to which it is to be joined.'),
('Filler wire','Metal to be added in making a weld, usually in the form of a bare or flux-coated wire.'),
('Fillet weld','A weld of approximatedly triangular cross section between two members approximately at right angles to each other.'),
('Filter glass','A dark colored glass used to cut down the radiation from a fusion welding process to assist vision and protect the eyes of the welding operator.'),
('Flash butt welding','A resistance welding process wherein coalescence is produced by the heat obtained from resistance to the flow of a heavy electric current between two lightly abutting surfaces and by the application of substantial pressure upon attainment of welding temperature.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('147'))
G=[
('Flat position weld','A fusion weld in which the weld face is approximately horizontal and uppermost.'),
('Forge welding','A group of welding processes wherein coalescence is produced by applying pressure or blows to material rendered plastic by heating.'),
('Forward welding','A fusion welding technique in which the source of heat is directed ahead of the already deposited weld.'),
('Friction welding','A hot pressure welding process in which frictional heat is produced by rotating one component of the joint against a stationary mating surface under slight pressure. An upset force is applied when rotation is stopped.'),
('Fusion boundary','The boundary between weld metal and parent metal in fusion weld.'),
('Fusion welding','All welding processes in which the weld made by fusion of parent metal by means of externally appled heat but without hammering or pressure. Filler wire may or may not be applied.'),
('Gas welding','A fusion welding process in which the source of heat is the is the combustion of gas.'),
('Hammer welding','A forge welding process in which the welding pressure is obtained by means of hammer blows.'),
('Heat affected zone','The parent material alongside a weld which is heated during the welding operation.'),
('High frequency induction welding','A resistance welding process wherein coalescence is produced by the application of pressure to edges heated by the skin effect of high frequency alternating current.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('148'))
G=[
('High frequency injection','The superimposing of high frequency voltage on the alternation current used in argon-arc welding to ensure that the arc will restrike at the beginning of electrode positive half-cycles.'),
('Horizontal vertical welding','A weld made in such a position that the longitudinal axis of the weld is approximately horizontal and the plane of the weld face is approximately vertical.'),
('Inert gas metal arc welding','A group of fusion welding processes in which the source of heat is an electric arc struck between the work and an inert gas shielded, continuous, consumable electrode which acts as filler metal.'),
('Interpass temperature','In a multiple pass weld, the lowest temperature of the deposited weld metal before the next pass is started.'),
('Lap weld','A fillet weld between two overlapping members.'),
('Laser welding','A fusion welding process employing the energy from the excitation of an optical laser.'),
('Leg of a fillet weld','The distance from the root of the joint to the toe of a fillet weld.'),
('Manual metal arc welding','Metal arc welding using a flux-coated wire or rod electrode, under manual control.'),
('Metal arc welding','An arc welding process in which the metal electrode forms the filler metal.'),
('MIG (metal inert gas) welding','See inert gas metal arc welding.'),
('Nugget','The fusion zone of a spot, seam or projection weld.'),
('Overhead position weld','A weld make on a surface lying horizontally or at an angle not more than 45° to the horizontal, the weld being made from'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('149'))
parts.append(r"""
the underside of the parts jointed. Alternatively a weld carried out on the underside of a joint.
""")
G=[
('Overlap','Protrusion of weld beyond the bond at the toe of the weld.'),
('Penetration','The maximum depth a groove weld extends from its face into a joint, exclusive of reinforcement. In resistance welding, the distance from the interface to the edge of the weld nugget measureed on a cross section through the center of the weld and normal to the surface.'),
('Plasma arc','An arc which is constricted mechanically or magnetically to produce a high heat concentration over a small area.'),
('Plug weld','A fusion weld made in a hole formed in one of the parts of a lapped joint to attach the other part.'),
('Positional welding','Welding carried out in all positions other than the normal flat position.'),
('Pressure welding','A process of joining metals in which the surfaces to be joined are brought into closed contact by pressure either cold or heated below the melting point.'),
('Projection welding','A resistance welding process in which current and pressure concentration for making a weld is achieved by means of small projections usually raised on one of the work-pieces.'),
('Pulsed welding','Gas-shielded arc welding in which the current is periodically varied between two levels for controlled times and at controlled frequency.'),
('Reinforcement','Weld metal in a butt weld lying outside the plane joining the toes of the weld.'),
('Resistance butt welding','A resistance welding process in which the parts to be joined are butted together under pressure while current is allowed to flow'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('150'))
parts.append(r"""
until a predetermined temperature is attained and metal at the interface is upset and a weld produced.
""")
G=[
('Resistance welding','A generic term covering those welding processes in which the welding heat is produced by the electrical resistance of the weldment and interfacial contact resistance during passage of the welding current.'),
('Reverse polarity','In direct current welding, the arrangement of current supply wherein the work is made the negative pole and the electrode the positive pole of the welding circuit. The term is misleading, and it is preferable to refer to polarity.'),
('Roller spot welding','A spot welding process using a maching similar to that used in seam welding. Pressure is appled continuously and current intermittently.'),
('Root','(a) The zone in the preparation for V, U, J and bevel butt welds, in the neighborhood of and including the gap. This is also regarded as the root of the weld. (b) The zone between the prepared edges adjacent to a backing strip in an open square butt weld. This is also regarded as the root of the weld. (c) The zone, in parts to be fillet welded, in the neighborhood of the actual or projected intersection of the fusion faces.'),
('Root face','That portion of the groove face adjacent to the root and normal to the face of the weld.'),
('Root gap','The separation between the members to be joined at the root of a joint.'),
('Run-on and run-off tags','Small pieces of metal tacked to a weldment at the beginning and end of weld to facilitate avoidance of undercutting at free edges.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('151'))
G=[
('Sealing run','A weld heat laid along the back of groove weld.'),
('seam welding','A resistance welding process in which continuous weld is produced in overlapped sheets by means of two electrode wheels or between an electrode wheel and an electrode bar. The electrode wheels provide continuous pressure and current flow is intermittent with accurately timed periods.'),
('Self-adjusting arc welding','Metal arc welding in which the consumable electrode is fed into the arc at a constant speed with a high current density, any alteration in arc length being corrected by naturally occurring changes in the burn-off rate.'),
('Series welding','The making of two spot or seam welds or two or more projection welds simultaneously with electrodes forming a series circuit.'),
('SIGMA','See Inert gas metal arc welding.'),
('Size of weld','(a) Butt weld- The joint penetration. (b) Fillet weld- The leg length of the largest isosceles right-angled triangle which can be inscribed within the fillet weld cross section.'),
('Spot welding','A resistance welding process in which overlapping parts are welded at one or more spots by means of shaped electrodes which give a high current density at the welding point and maintain mechanical pressure on the weld during and after current flow.'),
('Spray transfer','A transfer mode in gas-shielded metal arc welding, wherein metal transfers from the electrode to the weld pool as a steam of droplets.'),
('Staggered intermittent fillet welding','Two lines of intermittent fillet welding on either side of a joint wherein the fillet welds on one wide are staggered relative to the fillet welds on the other side.'),
('Stitch welding','A spot welding process in which the welds overlap.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('152'))
G=[
('Straight polarity','In direction current welding, the arrangement of current supply wherein the work is made the positive pole and the electrode the negative pole of the welding circuit. The term is misleading, and it is better to refer to actual polarity.'),
('Stringer bead','A weld bead deposited without appreciable transverse oscillation of the electrode.'),
('Strip cladding','A method of surfacing components by automatic submerged arc or gas-shielded arc welding, using a consumable electrode in the form of a strip rather than wire.'),
('Submerged arc welding','Arc welding in which a bar wire consumable electrode is used, the arc being enveloped in a powdered flux, some of which fuses to for a protective slag covering the weld.'),
('Surge injection','A means of arc re-ignition whereby a timed uni-directional medium voltage surge is applied across the arc gap. Used in a.c. argon-arc welding.'),
('Tack weld','A short weld used in assembly of parts and for preventing distortion during welding.'),
('Thermit welding','A fusion welding process where the heat for fusion is obtained from liquid steel resulting from a thermit reaction, the steel so produced being used as the added metal.'),
('Throat of a fillet weld','(a) Theoretical. The distance from the beginning of the root of the joint perpendicular to the hypotenuse of the largest right-angled triangle heat can be inscribed within the fillet weld cross section. (b) Actual. The shortest distance from the root of a fillet weld to its face.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
parts.append(PAGE('153'))
G=[
('TIG (tungsten inert gas) welding','Arc welding using a non-consumable tungsten electrode, surrounded by an inert gas shield. (See Argon arc welding).'),
('Toe of weld','The junction between the face of a weld and the parent metal.'),
('Touch welding','A metal arc welding technique employing flux coated electrodes of special type, whereby the tip of the rod is rested on the parent metal during welding.'),
('Undercut','A groove melted into the parent metal at the toe of a weld and left unfilled by weld metal.'),
('Vertical position weld','A weld made in such a position that the longitudinal axis of the weld is approximately vertical.'),
('weaving','The deposition of a weld with transverse oscillation of the electrode.'),
('Weldment','An assembly whose component parts are joined by welding.'),
('Weld metal','That portion of metal which has been molten during welding.'),
]
parts += [GL(t,b) for t,b in G]; parts.append(PB)
# ---------------- 154 Appendix C ----------------
parts.append(PAGE('154'))
parts.append(r"""
# Appendix C  Computer Program
""")
parts.append(r"""
```{=openxml}
<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:rPr><w:i/><w:color w:val="808080"/></w:rPr><w:t xml:space="preserve">[Transcriber's note: pages 155–240 of the program listing are not present in the scanned copy; only the final listing page (241) follows.]</w:t></w:r></w:p>
```
"""); parts.append(PB)
# ---------------- 241 ----------------
parts.append(PAGE('241'))
parts.append(r"""
```
 4301      common/dump/begin,end
 4302      open(21,file='fem2.dump',form='unformatted')
 4303      write(21)id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
 4304     .        nvid,pnvid,cname,epcase
 4305      write(21)nnode,nelem,time,dtime,nbc,nbcq,nbct
 4306      write(21)xcod,ycod,iel
 4307      write(21)theta,gtheta,ptheta,dtheta,ptk3
 4308      write(21)bcq,itbd,ielt,valuet
 4309      write(21)strnph,pstrnph,dstrnph,dvf,va,vb,vf,vp,vm,tmax
 4310      write(21)sbc,svalue,fbc,fvalue
 4311      write(21)du,psu
 4312      write(21)fv,cfk,pfk
 4313      write(21)ssigmxx,ssigmyy,ssigmxy,ssigmzz
 4314      write(21)dstrnxx,dstrnyy,dstrnxy,dstrnzz,
 4315     .        dstrnexx,dstrneyy,dstrnexy,dstrnezz,
 4316     .        dstrnpxx,dstrnpyy,dstrnpxy,dstrnpzz,pwork
 4317      write(21)tstrnexx,tstrneyy,tstrnexy,tstrnezz,
 4318     .        tstrnpxx,tstrnpyy,tstrnpxy,tstrnpzz,
 4319     .        tstrnxx,tstrnyy,tstrnxy
 4320      write(21)fsigmxx,fsigmyy,fsigmxy,fsigmzz
 4321      write(21)fstrnxx,fstrnyy,fstrnxy,fstrnzz
 4322      write(21)omegaxx,omegayy,omegaxy,omegazz
 4323      close (21)
 4324      stop
 4325      end
 4326
 4327
 4328      subroutine chcek(cid,nstatus,niterate)
 4329      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
 4330     .        nvid,pnvid,cname,epcase
 4331      character*20 cid,nstatus
 4332      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
 4333      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
 4334     .        dtheta(nmax),ptk3(nmax),tk3(nmax)
 4335      error0=1.e-04
 4336      error=abs((theta(1)-ptheta(1))/ptheta(1))
 4337      do 10 i=2,nnode
 4338      error=dmax1(error,abs((theta(i)-ptheta(i))/ptheta(i)))
 4339 10   continue
 4340      if(error.gt.error0)nstatus='diverge'
 4341      if(error.le.error0)nstatus='converge'
 4342      niterate=niterate+1
 4343      return
 4344      end
```
"""); parts.append(PB)
# ---------------- 242-246 References ----------------
parts.append(PAGE('242'))
parts.append(CB('References')); parts.append(C(''))
R=[
(1,"*User's Manual, IMSL MATH/LIBRARY, VOLUME 1.*"),
(2,"*User's Manual, IMSL MATH/LIBRARY, VOLUME 2.*"),
(3,"B. A. B. Andersson. Thermal Stresses in a Submerged-Arc Welded Joint Considering Phase Transformations. *Journal of Engineering Materials and Technology*, 100:356–362, October 1978."),
(4,"M. F. Ashby and K. F. Easterling. The Transformation Hardening of Steel Surfaces by Laser Beams-I. Hypo-Eutectoid Steels. *ACTA Metall.*, 32:1935–1948, 1984."),
(5,"M. Atkins. *Atlas of Continuous Cooling Transformation Diagrams for Engineering Steels*. American Society for Metals, Ohio, 1979."),
(6,"J. R. Barber. Thermoelastic Displacements and Stresses Due to a Heat Source Moving over the Surface of Half Plane. *Journal of Applied Mechanics*, 51:636–640, September 1984."),
(7,"T. Baumeister, E. A. Avallone, and B. T. III. *Marks' Standard Handbook for Mechanical Engineers*. McGraw-Hill Book Company, 8 edition, 1978."),
(8,"W. D. Bennon and F. P. Incropera. A Continuum Model for Momentum, Heat and Species Transport in Binary Solid-Fluid Phase Change System – I. Model Formulation. *Int. J. Heat Mass Transfer*, 30., No. 10:2161–2170, 1987."),
(9,"W. D. Bennon and F. P. Incropera. A Continuum Model for Momentum, Heat and Species Transport in Binary Solid-Fluid Phase Change System – II. Application to Solidification in a Rectangular Cavity. *Int. J. Heat Mass Transfer*, 30., No. 10:2171–2178, 1987."),
(10,"S. R. Bodner. Comments on Anisotropic Plastic Flow and Incompressibility. *International Journal of Engineering Science*, 21:211–215, 1983."),
(11,"S. R. Bodner. *Review of A Unified Elastic-Viscoplastic Theory (The Bodner Equations)*. Grant Number: AFOSR-84-0042, Air Force Office of Scientific Research/NA, October 1984."),
(12,"S. R. Bodner and A. Merzer. Viscoplastic Constitutive Equations for Copper with Strain Rate History and Temperature Effects. *Journal of Engineering Material and Technology*, 100:388–394, Oct. 1978."),
(13,"S. R. Bodner and Y. Partom. A Large Deformation Elastic-Viscoplastic Analysis of a Thick-Walled Spherical Shell. *Journal of Applied Mechanics*, 39:751–757, Sept. 1972."),
]
parts += [REF(n,b) for n,b in R]; parts.append(PB)
parts.append(PAGE('243'))
R=[
(14,"M. D. Bryant. Thermoelastic Solutions for Thermal Distributions Moving over Half Space Surfaces and Application to the Moving Heat Source. *Journal of Applied Mechanics*, 55:87–92, March 1988."),
(15,"H. S. Carslaw and J. C. Jaeger. *Conduction of Heat in Solids*. Oxford University Press, 2nd edition, 1959."),
(16,"C. L. Chan, J. Mazumder, and M. M. Chen. Three-Dimensional Axisymmetric Model for Convection in Laser-Melted Pools. *Material Science and Technology*, 3:306–311, April 1987."),
(17,"K. S. Chan, S. R. Bodner, and U. S. Lindholm. Phenomenological Modeling of Hardening and Thermal Rceovery in Metals. *Journal of Engineering Materials and Technology*, 110:1–8, 1988."),
(18,"K. S. Chan, U. S. Lindholm, S. R. Bodner, and K. P. Walker. High Temperature Inelasitc Deformation Under Uniaxial Loading: Theory and Experiment. *Journal of Engineering Materials and Technology*, 111:345–353, 1989."),
(19,"M. J. Cieslak and J. L. Jellison. A perspective on welding science. *MRS Bulletin*, pages 32–38, Feb., 1989."),
(20,"H. E. Cline and T. R. Anthony. Heat Treating and Melting Material with a Scanning Laser or Electron Beam. *Journal of Applied Physics*, 48:3895–3900, September 1977."),
(21,"J. Crank. *Free and Moving Boundary Problems*. Clarendon Press, Oxford, 1984."),
(22,"K. E. Easterling. *Introduction to the Physical Metallurgy of Welding*. Butterworths & Co., 1983."),
(23,"E. R. G. Eckert and R. M. Drake. *Analysis of Heat and Mass Transfer*. McGraw-Hill, New York, 1972."),
(24,"A. C. Eringen. *Mechanics of continua*. John Wiley & Sons, Inc., 1967."),
(25,"A. C. Eringen and D. Ingram. A Continuum Theory of Chemically Reacting Media–I. *International Journal of engineering Science*, 3:197–211, 1965."),
(26,"R. N. Frick. *Analysis of Forming Material with Strain Rate Sensitivity*. PhD thesis, Rutgers University, New brunswick, New Jersey, 1986."),
(27,"G. H. Gallagher et al. *Finite Element in Fluids – Volume 4*. John Wiley & Sons, 1975."),
(28,"C. F. Gerald and P. O. Wheatley. *Applied Numerical Analysis*. Addisio¡n-Wesley Publishing Company, 3 edition, 1984."),
(29,"J. Goldak, M. McDill, A. Oddy, R. House, X. Chi, and M. Bibby. Computational Heat Transfer for Weld Mechanics. In S. A. David, editor, *Advances in Welding Science and Technology*, pages 15–20, Metals Park, Ohio, 1987. ASM International, International Conference on Trends in Welding Research."),
]
parts += [REF(n,b) for n,b in R]; parts.append(PB)
parts.append(PAGE('244'))
R=[
(30,"J. Goldak, A. Oddy, M. McDill, A. Chakravarti, M. Bibby, and R. House. Progress in Computing Residual Stress and Strain in Welds. In S. A. David, editor, *Advances in Welding Science and Technology*, pages 523–527, Metals Park, Ohio, 1987. ASM Internation, International Conference on Trends in Welding Research."),
(31,"J. Goldak, B. Patel, M. Bibby, and J. E. Moore. Computational Weld Mechanics. September 1985. Invited Opening Paper for AGARD Workshop – Structures and Material 61-th Panel Meeting, Oberammergau, Germany."),
(32,"R. N. Hills. A Thermodynamically Consistent Model of A Mushy Zone. *Quartly Journal of Applied Mechanics and Mathematics*, 36:505–539, 1983."),
(33,"T. Inoue and Z. Wang. Viscoplastic Constitutive Relation incorporating Phase Transformation–Application to Welding. *Material Science and Technology*, 1:899–903, 1985."),
(34,"G. H. James, P. K. Imbrie, P. S. Hill, D. H. Allen, and W. E. Haisler. An Experimental Comparison of Several Current Viscoplastic Constitutive Models at Elevated Temperature. *Journal of Engineering Materials and Technology*, 109:130–139, April 1987."),
(35,"P. R. Johnston. *Finite Elemnts for Structural Analysis*. Prentice-Hall Civil Engineering and Engineering Mechanics Series, 1984."),
(36,"B. L. Josefson. Effects of Transformation Plasticity on Welding Residual Stress Fields in Thin-Walled Pipes and Thin Plates. *Material Science and Technology*, 1:904–908, October 1985."),
(37,"L. Karlsson. Thermal Stresses in Welding. In R. B. Hetnarski, editor, *Thermal Stresses I*, pages 300–389. Elsevier Science Publishers B. V., 1986."),
(38,"N. Kikuchi. *Finite Element Methods in Mechanics*. Cambridge University Press, 1986."),
(39,"S. Kou and Y. H. Wang. Computer simulation of Convection in Moving Arc Weld Pools. *Metallurgical Transactions A*, pages 2271–2277, December 1986."),
(40,"S. Kou and Y. H. Wang. Three-Dimensional Convection in Laser Melted Pools. *Metallurgical Transactions A*, pages 2265–2270, December 1986."),
(41,"S. Kou and Y. H. Wang. Weld Pool Convection and Its Effect. *Welding Journal*, pages 63–s–70–s, March 1986."),
(42,"Z.-B. Kuang and S. N. Atluri. Temperature Field Due to a Moving Heat Source: A Moving Mesh Finite Element Analysis. *Journal of Applied Mechanics*, 52:274–280, 1985."),
(43,"Y. Y. Li. *Simulation of the Evolution of Residual Stress and Microstructure during Quenching*. PhD thesis, Rutgers University, New brunswick, New Jersey, 1987."),
]
parts += [REF(n,b) for n,b in R]; parts.append(PB)
parts.append(PAGE('245'))
R=[
(44,"U. S. Lindholm, K. S. Chan, S. R. Bodner, R. M. Weber, K. P. Walker, and B. N. Cassenti. *Constitutive Modeling for Isotropic Materials (HOST) (Second Annual Status Report)*. NASA CR–174980, Southwest Research Institute, San Antonio, CA, July 1985."),
(45,"A. Merzer. Steady and Transient Creep Behavior Based on Unified Constitutive Equations. *Journal of Engineering Materials and Technology, Transactions of the ASME*, 104:18–25, Jan. 1982."),
(46,"A. Merzer and S. R. Bodner. Analytical Formulation of a Rate and Temperature Dependent Stress - Strain Relation. *Journal of Engineering Materials and Technology*, 101:254–257, July 1979."),
(47,"V. Moreno and H. Jordan. Prediction of Material Thermomechanical Response with a Unified Viscoplastic Constitutive Model. *International Journal of Plasticity*, 2:223–245, 1986."),
(48,"W. Nowacki. *International Series of Monographs in Aeronautics and Astronautics, Division I: Solid and Structural Mechanics, Volume 3, Thermoelasticity*. Addison-Wesley Publishing Company, Inc., 1962."),
(49,"V. J. Papazoglou and K. Masubuchi. Numerical Analysis of Thermal Stresses during Welding Including Phase Transformation Efects. *Journal of Pressure Vessel Technology*, 104:198–203, August 1982."),
(50,"D. A. Porter and K. E. Easterling. *Phase Transformations in Metals and Alloys*. Van Nostrand Reinhold (International), 1980."),
(51,"A. M. Rajendran, S. J. Bless, and D. S. Dawicke. Evaluation of Bodner-Partom Model Parameters at High Strain Rate. *Journal of Engineering Materials and Technology*, 108:75–80, Jan. 1986."),
(52,"R. E. Reed-Hill. *Physical Metallurgy Principles*. Van Nostrand Co., New York, 1973."),
(53,"E. F. Rybicki and P. A. Mcguire. A Computational Model for Improving Weld Residual Stresses in Small Diameter Pipes by Induction Heating. *Journal of Pressure Vessel Technology*, 103:294–299, August 1981."),
(54,"E. F. Rybicki, P. A. McGuire, E. Merrick, and J. Wert. The Effect of Pipe Thickness on Residual Stresses due to Girth Welds. *Journal of Pressure Vessel Technology*, 104:204–209, August 1982."),
(55,"E. F. Rybicki, D. W. Schmueser, R. W. Stonesifer, J. J. Groom, and H. W. Mishler. A Finite-Element Model for Residual Stresses and Deflections in Girth-Butt Welded Pipes. *Journal of Pressure Vessel Technology*, 100:256–262, August 1978."),
(56,"I. C. Sheng and Y. Chen. Modeling Welding and Predicting Temperature Distribution. In *High Energy Beam Manufacturing Technologies, PED – 001.41*. ASME Winter Conference, ASME Pub., 1989."),
]
parts += [REF(n,b) for n,b in R]; parts.append(PB)
parts.append(PAGE('246'))
R=[
(57,"I. C. Sheng and Y. Chen. Thermoelastic Analysis for a Semi-Infinite Plane Subjected to a Moving Gaussian Heat Source. to appear in Journal of Thermal Stresses, 1991."),
(58,"R. E. Smelser and O. Richmond. Constitutive Model Effects on Stresses and Deformations. In A. F. Giamei and G. J. Abbaschian, editors, *Modeling and Control of Casting and Welding Processes IV*, pages 313–328, 1988."),
(59,"C. J. Smithells and E. A. Brandes, editors. *Metals Reference Book*. Butterworths, 5th edition, 1976."),
(60,"R. Tekriwal and J. Mazumder. Finite Element Analysis of Three-Dimensional Transient Heat Transfer in GMA Welding. *Welding Journal*, pages 150–s–156–s, 1988."),
(61,"R. Tekriwal and J. Mazumder. Three-Dimensional Finite Element Analysis of Multi-Pass GMA Welding. In A. F. Giamei and G. J. Abbaschian, editors, *Modeling and Control of Casting and Welding Processes IV*, pages 167–176, 1988."),
(62,"C. Truesdell and R. A. Toupin. Kinematics of Diffusion in a Heterogeneous Medium. In S. Flugge, editor, *Handbuch der Physik, The Classical Field Theories III/1*, pages 468 –474. Spring-Verlag, 1960."),
(63,"K. P. Walker and D. A. Wilson. Representation of Hastelloy-X Behavior at Elevated Temperature with a Functional Theory of Viscoplasticity. San Francisco, California, 1980. ASME Pressure Vessels Conference."),
(64,"K. P. Walker and D. A. Wilson. Creep Crack Growth Predictions in INCO 718 Using a Continuum Damage Model. Cleveland, Ohio, 1984. Proceedings of the 2nd Symposium on Nonlinear Constitutive Relations for High Temperature Applications."),
(65,"Z. Wang and T. Inoue. Coupling between Stress, Temperature, and Metallic Structures during Processes Involving Phase Transformations. *Materials Science and Technology*, 1:845–850, 1985."),
(66,"J. H. Weiner and B. A. Boley. Elasto-Plastic Thermal Stresses in a Solidifying Body. *Journal of Mechaniccs and Physics of Solids*, 11:145–154, 1963."),
(67,"T. Zacharia, A. H. Eraslan, and D. K. Aidun. WELDER: A Computer Code for Simulating Welding Processes. In A. F. Giamei and G. J. Abbaschian, editors, *Modeling and Control of Casting and Welding Processes IV*, pages 177–185, 1988."),
(68,"T. Zacharia, A. H. Eraslan, and D. K. Aidun. Modeling of Non-Autogenous Welding. *Welding Journal*, pages 18–s–27–s, January 1988."),
(69,"T. Zacharia, A. H. Eraslan, and D. K. Aidun. Modeling of Autogenous Welding. *Welding Journal*, pages 53–s–62–s, March 1988."),
]
parts += [REF(n,b) for n,b in R]; parts.append(PB)
# ---------------- 247 Vita ----------------
parts.append(PAGE('247'))
parts.append(CB('Vita')); parts.append(C('')); parts.append(CB('I Ching Sheng')); parts.append(C(''))
V=[
('1958','Born March 29, in Pingtung, Taiwan, The Republic of China.'),
('1977','Attended Feng-Chia University, Taichung, Taiwan, The Republic of China, majored in Mechanical Engineering.'),
('1981','B.S. in Mechanical Engineering, Feng-Chia University, Taichung, Taiwan, The Republic of China.'),
('1981-83','Served in the Army, Taiwan, The Republic of China.'),
('1983-84','Teaching Assistant, Graduate School of Mechanical Engineering, Feng-Chia University, Taichung, Taiwan, The Republic of China.'),
('1985','Attended Rutgers University, New Brunswick, New Jersey, majored in Mechanics and Material Science.'),
('1986-87','Teaching Assistant and research assistant, Department of Mechanics and Material Science, Rutgers University, New Brunswick, New Jersey.'),
('1987','M.S. in Department of Mechanics and Material Science, Rutgers University, New Brunswick, New Jersey.'),
('1985-88','System Operator, College of Engineering, Rutgers University, New Brunswick, New Jersey.'),
('1987-90','Supercomputer Fellowship (sponsored by John von Neumann National Supercomputer Center (JvNC)) and Research Assistant, Department of Mechanics and Material Science, Rutgers University, New Brunswick, New Jersey.'),
('1990','Ph.D in Department of Mechanics and Material Science, Rutgers University, New Brunswick, New Jersey.'),
]
parts += [VITA(y,b) for y,b in V]

build(parts, 'Thesis_Batch06_pp_135-154_241-247_v0.2')
