# Joint strong-symbol socle vanishing

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform generic joint strong-symbol theorem and penultimate socle vanishing for every odd \(q\ge5\), awaiting independent review. The coefficients are unrestricted actual exterior forms. The proof uses all effective Lefschetz levels in the deleted coefficient spaces; restricting those spaces to their highest primitive summands loses the inequality needed here. The established single-coefficient Hodge socle theorem is not rederived.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation is used.

## Statement

Let

\[
q=2s+3\ge5,\qquad \dim W=6s+6,\qquad
E=\Lambda W,\qquad D=L^s,\qquad F=E/(D),
\tag{1}
\]

where \(L\) is symplectic. Let the actual coefficient pair range over the full space

\[
(\alpha,\beta)\in E_{2s+2}\oplus E_{2s+3}.
\tag{2}
\]

**Theorem.** There is a nonempty Zariski-open subset of (2) on which

\[
\boxed{\qquad
\operatorname{Soc}\bigl(E/(D,\alpha,\beta)\bigr)_{4s+1}=0.
\qquad}
\tag{3}
\]

More precisely, for such a pair, if linear families \(u:W\to F_{2s}\), \(w:W\to E_{2s-1}\), and a constant \(t\in F_{4s+1}\) satisfy

\[
vt=\alpha u(v)+\beta w(v)\quad\text{in }F_{4s+2}
\qquad(v\in W),
\tag{4}
\]

then there are constant forms \(a\in E_{2s-1}\), \(b\in E_{2s-2}\) with

\[
\boxed{\qquad
u(v)=va\text{ in }F,\qquad
w(v)=vb,\qquad
t=\alpha a-\beta b\text{ in }F.
\qquad}
\tag{5}
\]

The sign in the last expression is the odd sign from \(\beta vb=-v\beta b\). No injectivity assumption on the global joint multiplication map is needed to prove (3) or (5).

## Deleted joint map

Fix a nonzero \(e\in W\), choose its symplectic dual \(f\), and write

\[
W=V\oplus\langle e,f\rangle,\qquad
L=L_V+ef,\qquad
N=\dim V=6s+4,\qquad m=N/2=3s+2,\qquad d=L_V^s.
\tag{6}
\]

After quotienting by \(e\), write

\[
\bar\alpha=A+fB,\qquad
\bar\beta=C+fE_0,\qquad
\bar u=u_0+fu_1,\qquad
\bar w=w_0+fw_1.
\tag{7}
\]

Here the four coefficient degrees are

\[
\deg A=\deg E_0=2s+2,\qquad
\deg B=2s+1,\qquad \deg C=2s+3.
\]

Their effective coefficient spaces are

\[
\mathcal A=\Lambda^{2s+2}V/(d\Lambda^2V),\qquad
\mathcal B=\Lambda^{2s+1}V/(dV),\qquad
\mathcal C=\Lambda^{2s+3}V/(d\Lambda^3V),
\tag{8}
\]

with independent copies of \(\mathcal A\) for \(A,E_0\). Every coefficient tuple in these spaces is represented by the actual global forms \(\alpha=A+fB\), \(\beta=C+fE_0\). Thus the coefficient slots are genuinely independent restrictions of the actual pair.

The quotient \(\Lambda V/(d)\) has top degree \(4s+1\), equal to \(L_V^{s-1}P_V^{2s+3}\). Let \(\pi\) denote the top quotient map followed by removal of \(L_V^{s-1}\). The deleted joint map is

\[
\boxed{\begin{aligned}
\mathcal M_{A,B,E_0,C}:\quad&
\bigl(\Lambda^{2s}V/\mathbb Cd\bigr)
\oplus\Lambda^{2s-1}V
\oplus\Lambda^{2s-1}V
\oplus\Lambda^{2s-2}V
\longrightarrow P_V^{2s+3},\\
&(u_0,u_1,w_0,w_1)
\longmapsto\pi(Bu_0+Au_1+E_0w_0-Cw_1).
\end{aligned}}
\tag{9}
\]

The coefficient quotients in (8) act trivially on this map, as they should.

**Deleted injection lemma.** For every \(s\ge1\), map (9) is injective on a nonempty Zariski-open subset of its actual coefficient space.

## Primitive support

All the channels in (9) have the same triangular primitive support. The Lefschetz decompositions are

\[
\begin{aligned}
\Lambda^{2s}V/\mathbb Cd
&=\bigoplus_{j=1}^{s}L_V^{s-j}P_V^{2j},\\
\Lambda^{2s-1}V
&=\bigoplus_{j=0}^{s-1}L_V^{s-1-j}P_V^{2j+1},\\
\Lambda^{2s-2}V
&=\bigoplus_{j=0}^{s-1}L_V^{s-1-j}P_V^{2j},
\end{aligned}
\tag{10}
\]

and

\[
\begin{aligned}
\mathcal B&=\bigoplus_{a=1}^{s}L_V^{s-a}P_V^{2a+1},\\
\mathcal A&=\bigoplus_{a=2}^{s+1}L_V^{s+1-a}P_V^{2a},\\
\mathcal C&=\bigoplus_{a=2}^{s+1}L_V^{s+1-a}P_V^{2a+1}.
\end{aligned}
\tag{11}
\]

For each corresponding coefficient/source channel, its primitive coupling to \(P_V^{2s+3}\) is nonzero exactly when

\[
a+j\ge s+1.
\tag{12}
\]

Necessity follows because a product cannot have primitive degree larger than the sum of the two primitive input degrees. To prove sufficiency, write those degrees as \(c_0,d_0\), and set

\[
h=\frac{c_0+d_0-(2s+3)}2=a+j-s-1,\qquad
r=s-1-h=2s-a-j.
\]

In all the stated ranges, \(0\le h\le\min(c_0,d_0)\) and \(r\ge0\). Choose a primitive source monomial on \(d_0\) distinct pair indices. Choose the coefficient monomial with opposite orientation at exactly \(h\) of those indices and with its remaining \(c_0-h\) generators on fresh indices. Both monomials are primitive. Their product has \(h\) full pairs and a primitive singleton factor of degree \(2s+3\).

There are exactly \(r\) unused pair indices, because the symplectic half-dimension is \(3s+2\). The total Lefschetz power from the two inputs is precisely \(r\). Only the unused indices survive in this power, and their full pairs complete the \(s-1\) neutral pairs. The product is therefore a nonzero multiple of \(L_V^{s-1}\) times the primitive singleton factor. This proves activity in every supported block, including the scalar primitive source in the last channel.

For the first channel, reindex the coefficient by \(k=s+1-a\), leaving source index \(j=1,\ldots,s\). For each other channel, use coefficient index \(k=s+2-a\) and source index \(j'=j+1\). In every case the exact support becomes

\[
1\le k\le j\le s.
\tag{13}
\]

## Invariant balancing

The coefficient dimensions strictly decrease with \(k\), and the source dimensions strictly increase with \(j\). For completeness, the primitive dimension ratio is

\[
\frac{\dim P_V^d}{\dim P_V^{d-2}}
=\frac{N-2d+2}{N-2d+6}
\frac{(N-d+4)(N-d+3)}{d(d-1)}.
\tag{14}
\]

Both positive factors decrease with \(d\) over the relevant range. At its largest value \(d=2s+3\), this ratio is

\[
\frac{2s(4s+5)}{(s+2)(2s+3)}>1,
\]

since the numerator minus denominator is \(3(2s^2+s-2)>0\) for \(s\ge1\). Thus the required monotonicities hold for all channels.

Use invariant Hermitian metrics. For a channel with total source dimension \(b_0\) and coefficient dimension \(a_0\), prescribe source mass equal to the dimension of each source irreducible and coefficient mass \((b_0/a_0)\) times the dimension of each coefficient irreducible. For every proper prefix, increasing source dimensions and decreasing coefficient dimensions give

\[
\frac{\text{source prefix dimension}}{b_0}
<\frac{r}{s}
<\frac{\text{coefficient prefix dimension}}{a_0}.
\tag{15}
\]

These are the strict transport inequalities for the triangular support (13). They give positive masses on every supported block. Entropy minimization relative to the original nonzero block norms realizes those masses by coefficient and source metric rescalings, exactly as in the established [full primitive multiplication argument](20261025-fixed-column-primitive-moment-map.md#invariant-balancing). The target is irreducible and has one fixed invariant metric. At \(s=1\), there is one block per channel and no prefix condition.

Apply the balancing separately to all four coefficient/source channels. Different channels use orthogonal coefficient slots and orthogonal source slots. Thus their source and coefficient Gram operators have no cross terms, even when two slots are isomorphic representations. The common target Gram is scalar by irreducibility, and its scalar is determined by total trace.

Write

\[
\begin{aligned}
u&=\binom N{2s}-1,&
v&=\binom N{2s-1},&
w&=\binom N{2s-2},\\
b&=\binom N{2s+1}-N,&
a&=\binom N{2s+2}-\binom N2,&
c&=\binom N{2s+3}-\binom N3,\\
t_0&=\binom N{2s+3}-\binom N{2s+1}.&&&
\end{aligned}
\tag{16}
\]

The balanced Gram operators are therefore

\[
G_{\rm source}=I,\qquad
G_{\mathcal B}=\frac ubI,\qquad
G_{\mathcal A,A}=G_{\mathcal A,E_0}=\frac vaI,\qquad
G_{\mathcal C}=\frac wcI,\qquad
G_{\rm target}=\frac{u+2v+w}{t_0}I.
\tag{17}
\]

The [joint deleted Gram bound](20261027-joint-deleted-gram-bound.md) proves uniformly, with all displayed quotient subtractions retained,

\[
\boxed{\qquad
\theta_s=
\max\left(\frac ub,\frac va,\frac wc\right)
+\frac{u+2v+w}{t_0}
<\frac{10}{11}<1
\qquad(s\ge1).
\qquad}
\tag{18}
\]

In particular, the simple bounds on both terms are already strictly below \(1/2\). The decisive target identity is

\[
t_0-2(u+2v+w)
=2+\frac{2(s-1)(6s+5)}{(2s+1)(4s+5)}
\binom N{2s}>0.
\tag{19}
\]

## Actual coefficient incidence

Apply the established three-slot Gram criterion to the actual tensor (9). On a smooth conic source stratum whose coefficient-to-target evaluation has rank \(r\), differentiating a local coefficient-kernel section makes the tensor vanish on tangent source times coefficient kernel times target left kernel. With source Gram \(I\), the commuting slot projections and (17) give

\[
\dim(\text{source stratum})\le\theta_s r.
\tag{20}
\]

For a fixed projective source of evaluation rank \(r\), equation (9) imposes exactly \(r\) linear conditions on the actual coefficient tuple. Projectivizing the stratum subtracts one dimension. Since \(\theta_s<1\), every bad incidence has dimension smaller than the coefficient space. Finite smooth rank stratification and proper projection over the projective source prove generic injection of (9).

This is the same actual-tensor incidence principle used in the full primitive and Hodge coefficient theorems. Here the new ingredients are the four effective coefficient spaces (8), their complete triangular support, and the strict bound (18). No coefficient matrix is chosen independently on separate primitive summands.

## Fixed vector divisibility

In \(\Lambda V/(d)\), the degree-\(4s+2\) terms \(Au_0+Cw_0\) vanish because they are above the top degree. The remaining \(f\) coefficient of \(\alpha u+\beta w\) is exactly

\[
Bu_0+Au_1+E_0w_0-Cw_1.
\]

Thus the deleted injection lemma gives a nonempty rank-open condition on the full global pair such that

\[
\boxed{\begin{gathered}
\alpha u+\beta w\in(e,D)\\
\Longrightarrow\quad
u\in eE_{2s-1}+\mathbb CD,\qquad
w\in eE_{2s-2}.
\end{gathered}}
\tag{21}
\]

The induced domain for this condition is fixed:

\[
\frac{E_{2s}}{eE_{2s-1}+\mathbb CD}
\oplus
\frac{E_{2s-1}}{eE_{2s-2}},
\]

and the target is \(E_{4s+2}/(eE_{4s+1}+DE_{2s+2})\). Hence (21) is a polynomial rank-open condition on (2), not only on the particular coefficient slice in (7).

The symplectic group is transitive on \(W\setminus\{0\}\), and the full coefficient space (2) is stable under it. Therefore (21) holds on a nonempty open for every prescribed nonzero vector \(e\).

## Global reconstruction

Choose a finite set of nonzero vectors in \(W\) whose evaluations determine all homogeneous polynomials of degree two and three on \(W\). Intersect the finitely many opens (21). The intersection is nonempty in the irreducible coefficient space (2). Fix a pair in it and a solution of (4), and choose a linear ambient lift \(\widetilde u(v)\) of \(u(v)\).

At every selected vector, (21) implies

\[
v\widetilde u(v)\in\mathbb C vD,\qquad vw(v)=0.
\tag{22}
\]

The second expression is quadratic. The proportionality in the first is detected by the cubic tensor

\[
(v\widetilde u(v))\otimes(vD)
-(vD)\otimes(v\widetilde u(v)).
\tag{23}
\]

Interpolation therefore makes both statements valid for every \(v\in W\). Since \(v\mapsto vD\) is injective, the proportionality factor in the first statement is a linear polynomial \(c(v)\): choose linear functionals sending \(vD\) to the respective coordinates of \(v\); their greatest common divisor is one, so the rational proportionality factor is polynomial, and its degree is one.

Consequently

\[
v(\widetilde u(v)-c(v)D)=0,\qquad vw(v)=0
\]

as polynomial exterior forms. Wedge Koszul exactness below exterior top degree gives constant \(a\in E_{2s-1}\), \(b\in E_{2s-2}\) with

\[
\widetilde u(v)-c(v)D=va,\qquad w(v)=vb.
\tag{24}
\]

Substitution into (4) yields

\[
v(t-\alpha a+\beta b)=0\quad\text{in }F_{4s+2}
\qquad(v\in W).
\tag{25}
\]

The [penultimate Lefschetz symbol](20261025-fixed-column-linear-primitive-symbol.md#actual-multiplication-image) is injective on \(F_{4s+1}\) for every \(s\ge1\). Explicitly, its two primitive summands are represented by contraction of \(P^{2s+5}\) and primitive wedge of \(P^{2s+3}\), with the first absent at \(s=1\). Thus (25) gives \(t=\alpha a-\beta b\) in \(F\), proving (5).

For a socle class in \(E/(D,\alpha,\beta)\), take a representative \(t\in F_{4s+1}\). Its products \(vt\) lie in the image of the fixed linear map
\((u,w)\mapsto\alpha u+\beta w\). A linear section of that image supplies linear families \(u(v),w(v)\) satisfying (4), even without global joint injectivity. Conclusion (5) makes \(t\) zero in the joint quotient. This proves (3).

## Scope

The conclusion holds generically in the unrestricted actual coefficient pair for every odd \(q\ge5\). It may be intersected with any other nonempty open in that full pair space, including the established joint-multiplication and full-forced opens. No assertion is made that this new open meets a separately prescribed smaller coefficient family.

The theorem supplies the joint socle input for the compatible quadratic obstruction. Translating that input into the obstruction module, with its gauges and signs, is a separate exact bridge; the present proof does not bypass that bridge.
