# Three-plane output ideal exclusion

Date: 2026-10-27. Author: Lacia research team. Status: a uniform actual first-equation theorem and a three-plane source-ideal criterion, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or independent review was used.

The [two-plane output theorem](two-plane-output-ideal-exclusion.md) extends to three-planes. The additional quotient kernels require a new step: multiplication by the symplectic form on the six-dimensional carrier and dual-carrier space eliminates an intermediate output component. The top primitive rows also have small invisible source modules; lower primitive rows charge those modules explicitly. All coefficient bounds below concern the entire fixed-plane bad family, permitting proper symplectic degeneration.

## Statement

Put

$$
q=2p+5,\qquad N=6p+12,\qquad \dim W=N,
\qquad H_0=X^p,\qquad T_\eta=H_0^{-1}\eta,
\tag{1}
$$

where $X$ is a fixed nondegenerate symplectic two-form. For $F\subset W$, let $(F)$ denote its exterior ideal. Define

$$
R_p=\binom{2p-3}{p-1},\qquad
G_p=3(N-3)=18p+27.
\tag{2}
$$

**Three-plane theorem.** For every $p\ge8$, equivalently odd $q\ge21$, one nonempty open of actual coefficients satisfies

$$
\boxed{
T_\eta^{-1}\bigl((F)^{2p+6}\bigr)=H_0F
\quad\text{for every three-plane }F\subset W.
}
\tag{3}
$$

The complete bad coefficient image has codimension strictly greater than

$$
\boxed{\frac{79}{240}R_p+1-G_p>0.}
\tag{4}
$$

The assertion also holds on a nonempty open of full actual pairs $(H,\eta)$ on which the middle map of $H$ is invertible, with $H_0F$ replaced by $HF$. No secondary cycle equation is assumed in (3).

## Quotient gap

Fix any three-plane and put $Q=W/F$, so $\dim Q=6p+9$. The ordinary multiplication tensor

$$
\Lambda^{2p+5}Q\otimes\Lambda^{2p+1}Q
\longrightarrow\Lambda^{4p+6}Q
\tag{5}
$$

has irreducible general-linear slots. Its source-normalized rank-stratum slope satisfies

$$
\lambda_{\mathrm{gap}}
=\frac{\binom{6p+9}{2p+1}}{\binom{6p+9}{2p+5}}
+\frac{\binom{6p+9}{2p+1}}{\binom{6p+9}{2p+3}}
<\left(\frac23\right)^4+\left(\frac23\right)^2
=\frac{52}{81}<\frac23
\qquad(p\ge3).
\tag{6}
$$

Each adjacent binomial ratio is less than $2/3$. Every nonzero source slice has rank at least

$$
R_{\mathrm{gap}}=\binom{4p+8}{2p+5}
\ge R_p\binom{2p+11}{p+6}>3R_p,
\tag{7}
$$

by a coordinate-complement restriction and one Vandermonde summand. The standard projective rank-stratum incidence therefore bounds failure of injection in (5) by codimension strictly greater than $R_p+1$. This is a full coefficient estimate for each fixed plane, independent of its symplectic type.

## Isotropic quotient and primitive row

First let $F=\langle x_1,x_2,x_3\rangle$ be isotropic. Choose dual vectors and write

$$
W=F\oplus A\oplus R,\qquad
R=\langle y_1,y_2,y_3\rangle,
\qquad \dim A=M=6p+6=2m,\quad m=3p+3,
\tag{8}
$$

$$
X=L+K,\qquad K=\sum_{i=1}^3x_i y_i,\qquad Q=A\oplus R.
\tag{9}
$$

Here $L$ is symplectic on $A$. Carrier degree means degree in $F$, and radical degree means degree in $R$. Write $C_i,D_i$ for the carrier-degree-$i$ parts of the actual source and output in

$$
H_0d=\eta c,\qquad d\in(F),\qquad \eta_0=\eta\bmod F.
\tag{10}
$$

The quotient gap gives $C_0=0$; by hypothesis $D_0=0$. For $i=1,2,3$, the radical-degree-three part of the cokernel of the carrier-$i$ multiplication by $L^p$ is

$$
\mathcal T_i
=\det R\otimes
\bigoplus_{b=1}^iL^{p-b}P_A^{2p+3-i+2b}.
\tag{11}
$$

Indeed, the output domain there has body degree $2p+3-i$, the target has body degree $4p+3-i$, and the target Lefschetz exponents below $p$ are exactly $p-i,\ldots,p-1$.

Projection of multiplication by $\eta_0$ defines the three actual rows

$$
\mathcal R_{1,\eta_0}:\Lambda^{2p}Q/\mathbb CL^p\longrightarrow\mathcal T_1,
\qquad
\mathcal R_{i,\eta_0}:\Lambda^{2p+1-i}Q\longrightarrow\mathcal T_i
\quad(i=2,3).
\tag{12}
$$

The scalar omitted in the first row is always killed because its product lies in the image of $L^p$.

## Residual output mechanism

Assume the first row is injective. The carrier-degree-one equations make each coefficient of $C_1$ a scalar multiple of $L^p$. Subtract the corresponding forced pair

$$
(c,d)\longmapsto(c-H_0v,d-\eta v),\qquad v\in F.
\tag{13}
$$

Then $C_1=0$ and $L^pD_1=0$. Lefschetz decomposition gives

$$
D_1=P+LQ_1+Z,
\tag{14}
$$

where

$$
P\in F\otimes P_A^{2p+5},\qquad
Q_1\in F\otimes P_A^{2p+3},\qquad
Z\in F\otimes R\otimes P_A^{2p+4}.
\tag{15}
$$

There are no kernel components of higher radical degree. The carrier-degree-two equation is

$$
L^pD_2+pL^{p-1}KD_1=\eta_0C_2.
\tag{16}
$$

The correction on the left has radical degree at most two, so its projection to (11) for $i=2$ vanishes. Injectivity of the second row therefore gives $C_2=0$.

Now project (16) to carrier degree two, radical degree two, and the primitive cokernel $L^{p-1}P_A^{2p+4}$. This yields

$$
KZ=0.
\tag{17}
$$

The space $F\oplus R$ is symplectic of dimension six with form $K$. Its Lefschetz isomorphism

$$
K:\Lambda^2(F\oplus R)\xrightarrow{\sim}\Lambda^4(F\oplus R)
\tag{18}
$$

restricts to an isomorphism from bidegree $(1,1)$ to bidegree $(2,2)$. Consequently $Z=0$. This is the additional residual constraint absent from the two-plane argument.

Since $L^{p-1}P=0$, equation (16) now gives

$$
D_1=P+LQ_1,
\qquad
D_2=V-pKQ_1,
\qquad V\in\Lambda^2F\otimes P_A^{2p+4}.
\tag{19}
$$

Thus $D_1$ has radical degree zero and $D_2$ has radical degree at most one. The carrier-degree-three equation is

$$
L^pD_3+pL^{p-1}KD_2
+\binom p2L^{p-2}K^2D_1
=\eta_0C_3.
\tag{20}
$$

Every displayed correction has radical degree at most two. Projection to $\mathcal T_3$ therefore gives the uncontaminated third row. If that row is injective, then $C_3=0$. The entire normalized source is now zero, and the actual middle isomorphism gives $d=0$. Hence the original pair was precisely the forced pair in (13).

## Restricted top row and invisible module

Use the actual coefficient subspaces

$$
\mathcal B_j=\Lambda^{3-j}R\otimes P_A^{2p+2+j},
\qquad 0\le j\le3.
\tag{21}
$$

For row $i$, retain first its top component, meaning the summand with exponent $p-1$ in (11):

$$
\det R\otimes L^{p-1}P_A^{2p+5-i}.
\tag{22}
$$

Under (21), the top tensor in row one has no source kernel. In row two its identically invisible source space is

$$
K_2=\det R\otimes\mathbb CL^{p-2},\qquad e_2:=\dim K_2=1.
\tag{23}
$$

In row three the invisible source space is

$$
K_3=
\Lambda^2R\otimes\mathbb CL^{p-2}
\ \oplus\
\det R\otimes L^{p-3}A,
\qquad e_3:=\dim K_3=M+3=6p+9.
\tag{24}
$$

These assertions concern the restricted coefficient tensor (21). They do not assert that the same spaces vanish under full coefficients or under the full rows (12).

Here are explicit nonzero couplings on all remaining source irreducibles. Choose body highest-weight vectors of the forms

$$
\begin{array}{c|c|c|c}
\text{row}&\text{body source}&|I|&|J|\\ \hline
1&L^{p-t}x_I&2t-j&t-1\\
2&L^{p-1-t}x_I&2t+1-j&t\\
3&L^{p-1-t}x_I&2t-j&t
\end{array}
\tag{25}
$$

Take $J\subset I$ and a set $T$ outside $I$, with $|T|=2p+2+j-|J|$. The coefficient $y_Jx_T$ lies in the body factor of (21). Its product has a nonzero projection onto the component (22) with primitive factor $x_{I\setminus J}x_T$. After factoring out this all-$x$ vector, the remaining polynomial in symplectic pairs has degree $p-1$ and positive coefficients, so its projection to the invariant line $\mathbb CL^{p-1}$ on the complementary pairs is nonzero. Distinct choices of $(J,T)$ give distinct primitive torus weights.

The resulting slice ranks are at least

$$
\begin{aligned}
\rho_{1,t,j}
&=\binom{2t-j}{t-1}\binom{3p+3-2t+j}{p-t},\\
\rho_{2,t,j}
&=\binom{2t+1-j}{t}\binom{3p+2-2t+j}{p-t},\\
\rho_{3,t,j}
&=\binom{2t-j}{t}\binom{3p+3-2t+j}{p+1-t}.
\end{aligned}
\tag{26}
$$

Only values with nonnegative source degree and $J\subset I$ are used. Row one omits the forced scalar. In rows two and three, the failures of $J\subset I$ are exactly (23), (24). For the vector summand in (24), multiplication of a primitive coefficient by one vector has only primitive levels zero and one, so it has no top component (22).

For $p\ge5$, every allowed rank in (26) is at least $R_p$. One direct scalar verification is as follows. In rows one and two the first binomial has successive ratio at most four, while the second has ratio $b(a-b)/(a(a-1))<2a/[9(a-1)]$ with $a>9$. Thus the ranks decrease with $t$. The first row ends at a rank at least $\binom{2p-3}{p-1}$. The second row ends at a rank at least

$$
(p+4)\binom{2p-4}{p-1}>R_p.
\tag{27}
$$

The same argument applies to row three except possibly the first step at $j=3,t=3$. For $j=3,t\ge4$, the first ratio is at most $21/5$; the only step requiring this larger bound has $a>15$, so the full ratio is still less than one. The possible additional endpoint has rank

$$
\binom{3p}{p-2}\ge\binom{2p-2}{p-2}>R_p,
\tag{28}
$$

while the final endpoint is bounded below by

$$
\binom{2p-5}{p-1}\binom{p+5}{2}>R_p.
\tag{29}
$$

The source complements to (23), (24) are multiplicity-free under $\operatorname{Sp}(A)\times\operatorname{GL}(R)$, with distinct highest weights. Highest-weight degeneration therefore extends the slice bound $R_p$ to every nonzero source in those complements.

## Gram bound and exceptional source cost

Put

$$
B=\binom M{2p},\qquad
a_j=\dim P_A^{2p+2+j}\quad(0\le j\le3).
\tag{30}
$$

For $p\ge5$, adjacent primitive dimensions increase through these four degrees, and

$$
a_0>3B,\qquad a_1>6B,\qquad a_2>10B.
\tag{31}
$$

The first two bounds follow from

$$
\frac{a_0}{B}
=\frac{(4p+6)(4p+5)}{(2p+2)(2p+1)}-1>3,
\qquad
\frac{a_1}{B}=6+\frac8{2p+1}.
\tag{32}
$$

For the third,

$$
\frac{a_2}{B}
=\frac{p(6p+7)(4p+5)}{(p+2)(p+1)(2p+1)}>10,
\tag{33}
$$

because the numerator minus ten times the denominator is $4p^3-12p^2-35p-20>0$ for $p\ge5$. Primitive monotonicity follows from the adjacent-dimension formula; its smallest ratio here is

$$
\frac{a_3}{a_2}
=\frac{(4p+4)(2p-2)}{(2p+5)2p}>1
\qquad(p\ge4).
\tag{34}
$$

Each source degree decrement contributes a binomial ratio less than $1/2$. Hence the respective top-tensor source dimensions, after omitting the invisible summands, satisfy

$$
b_1<\frac{27}{8}B,\qquad
b_2<\frac{27}{16}B,\qquad
b_3<\frac{27}{32}B.
\tag{35}
$$

Normalize each source irreducible summand to have Gram operator one under the compact group. Each coefficient block in (21) and each target in (22) is irreducible. The radical multiplicities cancel in the coefficient Gram scalar, leaving body-source dimension divided by $a_j$. The usual three-slot tensor rank-stratum estimate thus gives affine source rank-stratum slopes

$$
\boxed{
\lambda_1<\frac13+\frac{27}{80}=\frac{161}{240},\qquad
\lambda_2<\frac16+\frac9{32}=\frac{43}{96},\qquad
\lambda_3<\frac1{12}+\frac9{32}=\frac{35}{96}.
}
\tag{36}
$$

This uses the same established Gram normalization and rank-stratum lemma as the two-plane theorem.

To charge the invisible modules, write a source as $h+k$, where $h$ lies in the top-tensor complement and $k\in K_i$. A rank-$r$ affine stratum of $h$ has dimension at most $\lambda_i r$. Adding $k$ and projectivizing costs at most $\lambda_i r+e_i-1$ dimensions. Vanishing of the full row still imposes at least $r$ coefficient conditions: its restriction to (21), followed by (22), is precisely the top tensor on $h$. Thus this branch has coefficient codimension at least

$$
(1-\lambda_i)R_p-e_i+1.
\tag{37}
$$

The branch $h=0$ must also be charged. For a nonzero source in $K_2$, the lower target $L^{p-2}P_A^{2p+5}$ receives the coefficient block $P_A^{2p+5}$ injectively, giving rank $a_3>R_p$.

For a source in $K_3$ whose $\Lambda^2R$ component is nonzero, varying $R\otimes P_A^{2p+4}$ maps onto the lower target $\det R\otimes L^{p-2}P_A^{2p+4}$, giving rank $a_2>R_p$. If that component is zero, the source is $\det R\,L^{p-3}v$ with $v\ne0$ in $A$. Choose a symplectic complement $A'$ to the pair containing $v$. Restrict coefficients to $P_{A'}^{2p+5}$; their products with $v$ are primitive and survive in the lower target $L^{p-3}P_A^{2p+6}$. This gives rank

$$
\dim P_{A'}^{2p+5}
>\frac14\binom{6p+4}{2p+5}
\ge\frac14R_p\binom{4p+7}{p+6}>R_p.
\tag{38}
$$

The primitive fraction exceeds $1/4$ for $p\ge3$; after clearing its denominator this is $8p^2-15p-20>0$. Consequently the entire $h=0$ branch has codimension greater than $R_p-e_i+1$, which is stronger than (37).

Taking $e_1=0$, the complete fixed-plane row-failure bounds are therefore

$$
\begin{aligned}
\operatorname{codim}(\text{row 1 failure})
&>\frac{79}{240}R_p+1,\\
\operatorname{codim}(\text{row 2 failure})
&>\frac{53}{96}R_p,\\
\operatorname{codim}(\text{row 3 failure})
&>\frac{61}{96}R_p-6p-8.
\end{aligned}
\tag{39}
$$

The coefficient directions (21) are actual subspaces. Extending to full $\eta_0$ preserves the slice-rank lower bounds used in this incidence argument; pulling back along the surjection $\eta\mapsto\eta_0$ preserves codimension. Thus (39) bounds the full coefficient failure loci, including the invisible source branches.

## Entire bad family and moving plane

For $p\ge8$, both the second and third bounds in (39) exceed the first. For example their differences reduce to

$$
\frac{107}{480}R_p>1,
\qquad
\frac{49}{160}R_p>6p+9.
\tag{40}
$$

These hold at the scalar endpoint $p=8$ and persist because $R_{p+1}/R_p=4-2/p>3$, while the linear comparison terms grow by less than two. The quantitative quotient gap (7) also has a larger codimension. The residual argument (13)--(20) therefore proves that the entire fixed-isotropic-plane bad coefficient locus has codimension strictly greater than

$$
\frac{79}{240}R_p+1.
\tag{41}
$$

No coefficient open was discarded in obtaining this bound.

For an arbitrary three-plane, use the actual source quotient and output map

$$
\Lambda^{2p+1}W/H_0F
\longrightarrow\Lambda^{2p+6}(W/F),
\qquad[c]\longmapsto T_\eta(c)\bmod F.
\tag{42}
$$

It is well-defined since $T_\eta(H_0F)=\eta F\subset(F)$. Projectivizing both coefficient and source gives a proper bad family over $\operatorname{Gr}(3,W)$, so its bad coefficient fiber dimension is upper semicontinuous.

A three-plane has symplectic restriction rank zero or two. Every rank-two plane is a symplectic translate of a member of

$$
\langle x_1,x_2+\epsilon y_1,x_3\rangle,
\tag{43}
$$

whose limit is isotropic. Thus the isotropic bad fiber is at least as large as every other fiber. Bound (41) applies to all planes; allowing them to move costs $G_p=3(N-3)$.

At $p=8$, the resulting scalar margin in (4) is $7897/20>0$. The same successive-ratio comparison proves positivity for every $p\ge8$. This proves (3)--(4).

For full $H$, multiplication $H:W\to\Lambda^{2p+1}W$ is injective on its middle-isomorphism open. Hence $HF$ has constant rank three, and (42), with $H_0$ replaced by $H$, remains a map of source-quotient bundles. The corresponding proper coefficient incidence is closed and misses the established witness at $H_0$. Its complement gives the full-pair assertion.

## Three-plane source ideal criterion

For a three-plane define

$$
\mathcal A_F=(F)^{2p+1}/H_0F.
\tag{44}
$$

These spaces form a vector bundle over $\operatorname{Gr}(3,W)$. Let $Z\subset\mathbb P(\mathcal A)$ be any closed relative projective source family of total dimension $D$, including the plane parameter. Put

$$
S_p^{(3)}=\binom{4p+3}{2p+2}.
\tag{45}
$$

**Source-ideal consequence.** If $p\ge8$ and $D<S_p^{(3)}$, generic actual $\eta$ at $H_0$ has no extra secondary source class in $Z$.

To prove it, choose a complement $Q$ of $F$, a nonzero $\xi_F\in\det F$, and the actual free block

$$
\eta=\eta_{\mathrm{low}}+\xi_F\psi,
\qquad \psi\in\Lambda^{2p+2}Q.
\tag{46}
$$

For every source $c\in(F)$, the added coefficient annihilates $c$ literally. Thus the full output $d=H_0^{-1}(\eta c)$ is independent of $\psi$. On the open from (3), every nonzero class modulo $H_0F$ has $d_0=d\bmod F\ne0$.

The carrier-degree-three part of the actual secondary equation $\eta d=0$ is affine in $\psi$, with linear part

$$
\psi\longmapsto\psi d_0.
\tag{47}
$$

All other actual terms remain as its affine right side. Since $\dim Q=6p+9$ and $\deg d_0=2p+6$, a nonzero coordinate of $d_0$ leaves a complement of dimension $4p+3$. Restriction to that complement gives rank at least $S_p^{(3)}$.

The nonzero-output branch therefore has coefficient codimension at least $S_p^{(3)}-D$. The zero-output branch lies in the complete first-equation bad image bounded in (4). In particular the full bad source image has codimension at least

$$
\min\left\{\frac{79}{240}R_p+1-G_p,\ S_p^{(3)}-D\right\}>0.
\tag{48}
$$

Forced translations by $H_0F$ add $\eta F$ to $d$, leaving $d_0$ unchanged, and preserve secondary-kernel membership. Thus the criterion is intrinsic to (44). It requires a common three-dimensional source ideal, not a common linear factor. No additional full-$H$ promotion for an arbitrary fixed quotient family $Z$ is asserted here.

## Scope

The new first-equation theorem controls every three-plane output ideal and every actual source, independently of the secondary cycle condition. Its essential extra step is the six-dimensional Lefschetz constraint (18), together with explicit lower-row charges for the invisible source modules. The resulting free-coefficient criterion treats source families in a three-plane ideal while retaining one coefficient and all affine offsets.

The argument does not establish a higher-plane output theorem. Further carrier degrees introduce additional coupled output kernels, and the first-row dimension and Gram margins change substantially. No conclusion about the complete secondary kernel or R-charge concentration follows.
