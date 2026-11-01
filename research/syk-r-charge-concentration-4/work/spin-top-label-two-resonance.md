# The exact nontriangle top-chain resonance in second label two

Date: 2026-11-01. Status: a new uniform classification and construction, pending independent review. In every positive-depth second-label-two block, the nontriangle top auxiliary chain of the fixed irreducible spin net has a raw kernel precisely on the family \(n=4s+8\). Its kernel tensor is explicit and has coefficient rank exactly three. The companion [triangle theorem](label-two-triangle.md) excludes every remaining triangle head, so together these notes classify all highest top auxiliary three-chain raw sources. This is not a classification of the whole projective rank-three kernel locus.

The unit [entry](../ENTRY.md) was reread in full. This is a limitation of one actual witness, not a generic-net defect or an RC counterexample. All computations below are symbolic in \(n,s\), and retain the entire Cartan target. No finite physical-parameter enumeration or numerical exterior rank calculation is used.

## Actual source and complete top-chain row

Let \(n=2h\ge8\), \(U=\operatorname{Sym}^n\mathbb C^2\), and retain the actual alternating spin net

\[
\Omega_*=xF-yH-zE.
\]

In body second label two and depth \(s\ge1\), the critical source is the free space

\[
(M_{s,2})_s=S_s\otimes\operatorname{Sym}^2\langle e,f\rangle.
\]

Its quadratic target is the complete quotient by the coefficients \(R_j\) of

\[
(x+2ty+t^2z)^{s+1}(e+tf)^2
=\sum_jt^jR_j,
\tag{1}
\]

multiplied by \(S_1\). No relation is removed.

Put \(\delta=t_2-t_1\), \(\tau=t_1+t_2\), \(p=t_1t_2\). The full top auxiliary three-chain has coefficients

\[
A=b\delta^3+\tfrac12p\delta,
\qquad B=-\tfrac12\tau\delta,
\qquad C=\delta,
\tag{2}
\]

and body coefficients satisfying

\[
E_B\gamma=0,\qquad E_B\beta=\gamma,
\qquad E_B\theta=\beta.
\tag{3}
\]

The complete actual raw equations are (4)–(5) of [spin-top-body.md](spin-top-body.md). In particular, for \(b\ne0\), they force

\[
x^2\gamma=xy\gamma=x^2\beta=0.
\]

The full null window makes \(x\gamma=0\), and its unique highest critical line in second label two is \(\mathbb Cx^se^2\). Normalize

\[
\gamma=x^se^2.
\tag{4}
\]

The calculation below also applies to \(b=0\) whenever \(\gamma\) is this null highest line. The other possible highest lines at \(b=0\) are deliberately retained outside this note.

## Complete null-head coefficient system

Write the full successor and second successor as

\[
\beta=P x^{s-1}ye^2+Q x^sef,
\tag{5}
\]

\[
\theta=a_1x^{s-1}ze^2+a_2x^{s-2}y^2e^2
+a_3x^{s-1}yef+a_4x^sf^2.
\tag{6}
\]

At \(s=1\), the absent second monomial means \(a_2=0\); it is not an extra source coordinate. Equations (3) give

\[
P+Q=1,
\qquad 2a_1+2a_2+a_3=P,
\qquad a_3+2a_4=Q.
\tag{7}
\]

Set

\[
r=-\frac{2b(n-6)}{n-2},
\qquad Q=\frac{1-r}{s+2},\qquad P=1-Q,
\]

\[
Z=\frac{n-4}{2(n-1)},
\qquad T=\frac{12b+(n-4)/2}{n(n-1)}.
\tag{8}
\]

The first surviving raw row gives \(x\beta=r y\gamma\). In the next target weight use the independent vectors

\[
U_1=x^syz e^2,
\qquad U_2=x^{s-1}y^3e^2.
\]

The complete Cartan quotient gives

\[
\begin{aligned}
y^2\beta&=-\tfrac Q2U_1+(P-\tfrac{2s}3Q)U_2,\\
xy\theta&=(a_1-\tfrac12a_3+(s+1)a_4)U_1
+(a_2-\tfrac{2s}3a_3+\tfrac{2s(s+1)}3a_4)U_2.
\end{aligned}
\tag{9}
\]

The fifth actual row is therefore exactly

\[
\begin{aligned}
a_1-\tfrac12a_3+(s+1)a_4&=T+\tfrac12ZQ,\\
a_2-\tfrac{2s}3a_3+\tfrac{2s(s+1)}3a_4
&=-Z(P-\tfrac{2s}3Q).
\end{aligned}
\tag{10}
\]

Together, the last two equations of (7) and (10) have determinant \(2(s+3)(2s+3)/3\ne0\). Their unique solution can be recorded compactly as

\[
\begin{aligned}
a_3&=\frac{(3+6Z)P-6T+igl((s+1)(2s+3)-(4s+3)Z\bigr)Q}
{(s+3)(2s+3)},\\
a_4&=\tfrac12(Q-a_3),\\
a_1&=T+\tfrac12(s+2)a_3-\tfrac12(s+1-Z)Q,\\
a_2&=\tfrac12P-a_1-\tfrac12a_3.
\end{aligned}
\tag{11}
\]

All denominators in (8)–(11) are nonzero throughout \(n\ge8,s\ge1\). In particular no physical endpoint \(s=h-1\) is divided away.

## The final target row and its exact compatibility

At the next target weight, use the seven free monomials

\[
\begin{array}{lll}
V_1=x^sz^2e^2,&V_2=x^{s-1}y^2ze^2,&V_3=x^{s-2}y^4e^2,\\
V_4=x^syzef,&V_5=x^{s-1}y^3ef,&V_6=x^{s+1}zf^2,\quad V_7=x^sy^2f^2.
\end{array}
\]

At \(s=1\), \(V_3\) is absent. The three entire relation rows are \(zR_2,yR_3,xR_4\). They give the exact reductions

\[
\begin{aligned}
V_4&=-\tfrac14V_1-sV_2-\tfrac{s(s-1)}3V_3-\tfrac{2s}3V_5,\\
V_6&=2s(s+1)V_2+\tfrac43s(s+1)(s-1)V_3+\tfrac83s(s+1)V_5,\\
V_7&=\tfrac14V_1-\tfrac{s(s-1)}3V_3-\tfrac{4s}3V_5.
\end{aligned}
\tag{12}
\]

Thus \(V_1,V_2,V_3,V_5\) form a target basis for \(s\ge2\), and \(V_1,V_2,V_5\) do at \(s=1\). The final actual row

\[
(1-6b)z^2\gamma-n yz\beta+n xz\theta+n(n-2)y^2\theta=0
\]

has coefficients

\[
\begin{aligned}
F_1&=1-6b+na_1+\tfrac14n^2a_4,\\
F_2&=n\bigl(-P+a_2+(n-2)a_1+2s(s+2)a_4\bigr),\\
F_3&=n\bigl((n-2)a_2+\tfrac13s(s-1)(4s+8-n)a_4\bigr),\\
F_5&=n\bigl((n-2)a_3+\tfrac43s(2s+5-n)a_4\bigr).
\end{aligned}
\tag{13}
\]

After (11), each \(F_i\) is affine linear in \(b\). Direct elimination, retaining the exact rational normalization in (13), gives the identity

\[
\boxed{
(\partial_bF_1)F_2|_{b=0}-(\partial_bF_2)F_1|_{b=0}
=-\frac{9n(n-4)(n-2)(n+2s)(4s+8-n)(n+2s+2)}
{8(n-1)^2(s+2)(s+3)(2s+3)}.}
\tag{14}
\]

Equations (8), (11), and (13) give a complete short algebraic certificate for (14); no matrix instance is sampled. If \(F_1=F_2=0\), their affine-linear coefficient determinant vanishes. Every factor in (14), except \(4s+8-n\), is nonzero in the stated range. Therefore

\[
\boxed{n=4s+8.}
\tag{15}
\]

This necessary condition includes \(s=1\), since it uses the independent actual target coordinates \(V_1,V_2\), not the absent \(V_3\).

At (15), the four coefficients simplify to

\[
\begin{aligned}
F_1&=\frac{9(-2b+2s+3)}{4s+7},\\
F_2&=\frac{12(2s+1)(-2b+2s+3)}{4s+7},\\
F_3&=\frac{16(s-1)(s+1)(-2b+2s+3)}{4s+7},\\
F_5&=\frac{8(4s+5)(-2b+2s+3)}{4s+7}.
\end{aligned}
\]

Consequently the only possible parameter is

\[
\boxed{b=\frac{2s+3}{2}.}
\tag{16}
\]

In particular the null-head triangle \(b=0\) is excluded. The nonnull triangle is not discarded by this argument.

## The actual uniform kernel

Substituting (15)–(16) into (8) and (11) gives

\[
\boxed{
\begin{aligned}
\gamma={}&x^se^2,\\
\beta={}&-\frac{s}{s+2}x^{s-1}ye^2
+\frac{2(s+1)}{s+2}x^sef,\\
\theta={}&-\frac{s(3s+5)}{2(s+2)(s+3)}x^{s-1}ze^2
+\frac{2s(s+1)}{(s+2)(s+3)}x^{s-1}yef
+\frac{3(s+1)}{(s+2)(s+3)}x^sf^2.
\end{aligned}}
\tag{17}
\]

The coefficient \(a_2\) is zero, so (17) remains a genuine source at \(s=1\). Direct raising gives (3).

For completeness, every actual raw row is zero, not merely the selected compatibility conditions. The leading rows use \(x\gamma=0\) and

\[
x\beta=-(2s+1)y\gamma,
\qquad
x^2\theta=\frac{4(s+1)^2}{s+2}y^2\gamma.
\tag{18}
\]

The third row vanishes because

\[
b(n-6)+\tfrac12(n-2)(-2s-1)=0.
\]

The fourth row vanishes by

\[
-24b+\tfrac12(n-2)(n-4)
-n(2n-5)(2s+1)
+n(n-1)\frac{4(s+1)^2}{s+2}=0.
\tag{19}
\]

In (9), the explicit successor has

\[
xy\theta=\tfrac12U_1+\frac{2s(s+1)}{3(s+2)}U_2,
\qquad
y^2\beta=-\frac{s+1}{s+2}U_1-\frac{s(4s+7)}{3(s+2)}U_2,
\]

which makes the fifth row zero. The final row is zero by (13)–(16). Equivalently, before quotienting, it is the following full linear combination of actual Cartan columns:

\[
-\frac{12(s+1)(3s+4)}{(s+2)(s+3)}zR_2
-\frac{12(s-2)(2s+3)}{(s+2)(s+3)}yR_3
+\frac{24(2s+3)}{(s+2)(s+3)}xR_4.
\tag{20}
\]

Therefore

\[
\boxed{A\otimes\gamma+B\otimes\beta+C\otimes\theta
\in\ker\Lambda^2\Omega_*}
\tag{21}
\]

for every \(s\ge1\), with (2), (15), (16), and (17). Its three body weights and its three auxiliary weights are distinct. Both coefficient triples are independent, so its coefficient rank is exactly three.

In physical parameters, the family is

\[
h=2s+4,\qquad q=4s+9,\qquad s\ge1.
\tag{22}
\]

The full symplectic body channel has first label \(a_0=s+3\), second label two, and occurs in exterior degree \(q-1\). Thus every member is an admissible actual raw body channel, with its complete symplectic multiplicity factor available. The diagonal highest weight of (21) is \(2n+2s-4\), giving total spin \(n+s-2=5s+6\). At least its entire irreducible \(\operatorname{SL}_2\) orbit lies in the fixed-witness raw kernel; no assertion that it is the whole kernel is made.

## Auxiliary geometry and exact response size

Let \(u_i=u^{n-i}v^i\), with wedge normalization matching the antisymmetric two-variable polynomial convention. The auxiliary coefficient space in (21) is

\[
K=\left\langle
\frac{2s+3}{2}u_0\wedge u_3-(3s+4)u_1\wedge u_2,
\ -\frac12u_0\wedge u_2,
\ u_0\wedge u_1
\right\rangle.
\tag{23}
\]

It has full support \(\langle u_0,u_1,u_2,u_3\rangle\). The Plücker quadratic on \(\mathbb P(K)\) is a nonzero multiple of the square of the first coordinate. Thus it contains a double decomposable line, but the whole three-space is not decomposable and has no common vector factor. Its decomposable line is rooted at the nilpotent Pfaffian point \([u_0]\).

For this same spin net,

\[
\boxed{c(K)=7.}
\tag{24}
\]

To see this, grade auxiliary chart polynomials by total degree. The response degrees are one through five. Their dimensions are respectively \(1,1,2,2,1\). In degrees one and two, \(HH C\) and \(FH C\) are nonzero. In degree three, \(FF C\) is proportional to \(p\delta\), while \(HH A\) has nonzero \(\delta^3\) coefficient \(bn(n-6)\). In degree four, \(FF B\) is proportional to \(p\tau\delta\), while \(FH A\) has nonzero \(\tau\delta^3\) coefficient \(bn(n-3)\). In degree five, \(FF A\ne0\). These exhaust the possible response rows, proving (24).

The example therefore lies inside the low-response regime relevant to the current rank-three problem. It cannot be dismissed using the separate full generic injection of the depth-zero adjacent block \(M_{0,2}\).

## Precise limitation and next interface

For the nontriangle top chain, the preceding calculation is a classification: a raw kernel forces (15)–(17), up to the original common source normalization. It also excludes the triangle when its highest body coefficient is the null line \(x^se^2\). The companion [triangle proof](label-two-triangle.md) excludes its remaining highest lines \(\theta_s\) and \(\zeta_s\), retaining every short-depth source boundary. Hence the displayed resonance is the sole highest top-chain possibility in positive second-label-two depth.

There is a useful full-kernel multiplicity consequence at the resonance. The absolute maximum total spin in \(\Lambda^2V_n\otimes(M_{s,2})_s\) is \(n+s\), while the resonance has \(T=n+s-2\). Every highest tensor in that entire total-spin block has coefficient rank at most three: only the three body weights \(2s+2,2s,2s-2\) occur, the corresponding auxiliary weight-space dimensions are \(2,1,1\), and the highest body weight space is one-dimensional. The highest equations give exactly the full top-chain family (2)–(3), with its lower-rank degenerations. The completed classification therefore proves that the raw kernel contains exactly one copy of total spin \(T\). The two higher total-spin blocks have coefficient rank at most one and two at highest weight, respectively, so the fixed-spin lower-rank theorem makes their kernels zero. Lower total-spin blocks have not been determined here.

The existence of (21) concerns the fixed equivariant net. A different actual net or a genuine transverse perturbation can remove it; no generic survival is established. An attempted deformation must retain the full target cokernel and all other kernel components. The displayed single highest tensor does not by itself identify a first-order obstruction or a complete normal slice.

No eta cycle is imposed, and no incoming boundary or higher corrected differential is removed. The family does not constitute a first-wall cohomology counterexample or a disproof of RC.
