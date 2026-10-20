# The intrinsic linear annihilator and its literal primary ideal

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory deduction, not independently reviewed. At the first even seed, the lower cohomology gap alone makes every degree-one cohomological annihilator a simultaneous literal factor of one representative. For a fixed subspace \(L\), this gives an exact identification with lower-degree cohomology of the physical quotient coefficient \(\beta\bmod L\). It assumes no genericity or lower gap for that quotient.

The primary two-planes supplied solely by these literal factor ideals form a nondominant family for every odd \(q\ge3\), on a common nonempty coefficient open. Additional primary annihilators can still occur through cohomological relations. They remain outside this image bound, so no new RC parameter follows.

The unit [entry](../ENTRY.md) was read in full. Existing lower-gap results are used at their accepted status. No exterior multiplication matrix was constructed, and no accepted proof was independently reviewed.

## Setting

Let \(q\ge3\) be odd, let \(V\) have dimension \(n=3q+1\), and let

\[
\beta\in\Lambda^qV,\qquad
H_\beta^j=0\quad(j<q+1).
\tag{1}
\]

All vector spaces are over \(\mathbb C\). Write \(H=H_\beta^{q+1}\). For a nonzero class \(a\in H\), define its intrinsic degree-one annihilator

\[
L(a)=\{v\in V:[va]=0\}.
\tag{2}
\]

The action in (2) is the actual exterior action on cohomology. In particular, \(L(a)\) is a linear subspace of \(V\).

The gap (1) implies that

\[
\beta:\Lambda^1V\longrightarrow\Lambda^{q+1}V,
\qquad
\beta:\Lambda^2V\longrightarrow\Lambda^{q+2}V
\tag{3}
\]

are injective. It also gives

\[
\ker(\beta:\Lambda^3V\longrightarrow\Lambda^{q+3}V)
=
\begin{cases}
0,&q\ge5,\\
\mathbb C\beta,&q=3.
\end{cases}
\tag{4}
\]

These low-degree consequences, rather than an independent generic matrix model, drive the argument.

## Simultaneous factor theorem

For a subspace \(0\ne L\subset V\), put

\[
\operatorname{Ann}_H(L)=\{a\in H:[va]=0\text{ for every }v\in L\}.
\]

Every class in \(\operatorname{Ann}_H(L)\) has a cycle representative \(\alpha\) satisfying

\[
v\alpha=0\quad(v\in L).
\tag{5}
\]

Equivalently, if \(k=\dim L\), then

\[
\alpha\in
\det(L)\wedge\Lambda^{q+1-k}(V/L)
\subset\Lambda^{q+1}V.
\tag{6}
\]

The representative is unique when \(k\ge2\). When \(k=1\), two such representatives differ by a scalar multiple of \(\beta v\), where \(L=\mathbb Cv\).

### Primitive relation

Choose any cycle representative \(\widetilde a\) of \(a\). For each \(v\in L\), there is a unique \(b_v\in\Lambda^2V\) with

\[
v\widetilde a=\beta b_v,
\tag{7}
\]

by (3). Uniqueness makes \(v\mapsto b_v\) linear.

Multiplying (7) by \(v\), and multiplying the equations for \(v,w\) by \(w,v\), respectively, gives

\[
\beta(vb_v)=0,\qquad
\beta(vb_w+wb_v)=0.
\tag{8}
\]

For \(q\ge5\), equation (4) immediately gives

\[
vb_v=0,\qquad vb_w+wb_v=0.
\tag{9}
\]

For \(q=3\), the first expression in (8) is a scalar multiple of \(\beta\). Its product with \(v\) is zero, whereas \(v\beta\ne0\) for \(v\ne0\), by (3). Hence that scalar is zero.

Likewise, for independent \(v,w\), the second expression is a scalar multiple of \(\beta\) and is killed by \(vw\). Since \(\beta(vw)\ne0\) by injectivity on \(\Lambda^2V\), its scalar is zero. The dependent case follows from the first relation. Thus (9) holds for \(q=3\) as well.

### Common primitive

An elementary exterior syzygy says that a linear map

\[
b:L\longrightarrow\Lambda^2V
\]

satisfying (9) has the form

\[
b_v=vc\qquad(v\in L)
\tag{10}
\]

for one \(c\in V\).

To see this, choose a basis \(v_1,\ldots,v_k\) of \(L\). The relation \(v_i b_{v_i}=0\) gives \(b_{v_i}=v_i c_i\). The mixed relation becomes

\[
v_iv_j(c_j-c_i)=0,
\]

so \(c_j-c_i\in\langle v_i,v_j\rangle\). For \(k=1\), take \(c=c_1\). For \(k\ge2\), choose \(c\) congruent to \(c_1\) modulo \(v_1\) and to \(c_2\) modulo \(v_2\); this is possible by their displayed relation. For \(i\ge3\), comparison with both \(c_1\) and \(c_2\) gives \(c_i-c\in\mathbb Cv_i\). Therefore \(v_i c_i=v_i c\) for every \(i\), proving (10).

Since \(q\) is odd, (7) and (10) give

\[
v(\widetilde a+\beta c)
=\beta vc+v\beta c=0.
\]

Thus \(\alpha=\widetilde a+\beta c\) is the representative in (5).

For uniqueness, suppose two representatives satisfying (5) differ by \(\beta u\), where \(u\in V\). Then \(\beta vu=0\) for every \(v\in L\). Injectivity in (3) gives \(vu=0\), hence

\[
u\in\bigcap_{0\ne v\in L}\mathbb Cv.
\]

This intersection is zero for \(k\ge2\), and equals \(L\) for \(k=1\). This proves both uniqueness statements.

## Exact quotient identification

Let \(\bar\beta_L\in\Lambda^q(V/L)\) denote the actual quotient of \(\beta\). Multiplication by \(\det L\) gives a canonical isomorphism

\[
\boxed{\quad
\operatorname{Ann}_{H_\beta^{q+1}}(L)
\cong
\det L\otimes
H_{\bar\beta_L}^{q+1-k}(V/L),
\qquad k=\dim L\ge1.
\quad}
\tag{11}
\]

Here negative-degree cohomology is zero. To prove (11), choose a basis volume \(\ell\in\det L\). For \(\alpha=\ell\eta\), the cycle equation is exactly

\[
\beta\alpha=0
\quad\Longleftrightarrow\quad
\bar\beta_L\eta=0.
\tag{12}
\]

The factor theorem proves surjectivity onto the left side. For \(k\ge2\), the source degree \(q+1-k\) is less than \(q\), so it has no incoming boundaries; uniqueness of the representative proves injectivity. For \(k=1\), the only source boundaries are scalar multiples of \(\bar\beta_L\), and the corresponding representatives differ precisely by the boundary \(\beta v\). This proves the remaining case.

No statement that the quotient cohomology on the right vanishes is used. In particular, (11) applies at exceptional quotient coefficients as well as generic ones.

Taking \(L=L(a)\) for \(a\ne0\) gives

\[
0\le\dim L(a)\le q+1.
\tag{13}
\]

If \(k\ge1\), the representative \(\alpha\) in the theorem has literal degree-one annihilator exactly \(L(a)\): any additional vector killing \(\alpha\) would kill its cohomology class. Equivalently, the residual form \(\eta\) in (12) has no nonzero linear factor in \(V/L(a)\).

One intrinsic dimension is consequently impossible:

\[
\dim L(a)\ne q.
\tag{14}
\]

Indeed, for \(k=q\), the residual form \(\eta\) has degree one and is nonzero, so \(\ell\eta\) has an additional linear factor outside \(L\).

## Literal coefficient ideal

If \(L=L(a)\ne0\), the representative in (6) is killed by the exterior ideal generated by \(L\). In primary and secondary degrees this gives

\[
\begin{aligned}
I_L^{q-1}
&=L\wedge\Lambda^{q-2}V
\subseteq\ker(A\mapsto[Aa]),\\
I_L^{q-2}
&=L\wedge\Lambda^{q-3}V
\subseteq\ker(D\mapsto[Da]).
\end{aligned}
\tag{15}
\]

Their dimensions are exactly

\[
\dim I_L^r=\binom nr-\binom{n-k}{r}.
\tag{16}
\]

For comparison with the primary parameter space, assume \(\beta\) is concise and set

\[
J_\beta=\{\iota_\xi\beta:\xi\in V^*\},
\qquad
\mathcal A=\Lambda^{q-1}V/J_\beta,
\qquad
m_0=\binom n{q-1}-n.
\tag{17}
\]

The contraction identity makes \(J_\beta\) annihilate every cohomology class. Put

\[
j_L=\dim(J_\beta\cap I_L^{q-1}).
\]

Then the image \(\bar I_L^{q-1}\subset\mathcal A\) has dimension

\[
d_L=\binom n{q-1}-\binom{n-k}{q-1}-j_L.
\tag{18}
\]

In particular, the actual evaluation ranks satisfy

\[
\begin{aligned}
\sigma_1(a)
&\le \binom{n-k}{q-1}-n+j_L,\\
\sigma_2(a)
&\le \binom{n-k}{q-2}.
\end{aligned}
\tag{19}
\]

No zero-intersection assertion is made in (18). The intersection can be substantial, and will be used explicitly in the cubic endpoint below.

## Primary plane image

Consider the primary planes supplied solely by (15), namely

\[
P\in\operatorname{Gr}(2,\mathcal A),
\qquad
P\subseteq\bar I_{L(a)}^{q-1}
\quad\text{for some }a\ne0.
\tag{20}
\]

For odd \(q\ge5\), even allowing every \(k\)-plane \(L\subset V\), rather than only the actual spaces \(L(a)\), gives a nondominant image for every \(1\le k\le q+1\).

Put

\[
t_k=\binom n{q-1}-\binom{n-k}{q-1}.
\]

The spaces \(I_L^{q-1}\) form a rank-\(t_k\) vector bundle on \(\operatorname{Gr}(k,V)\). Its relative Grassmannian of two-planes has dimension

\[
k(n-k)+2(t_k-2).
\tag{21}
\]

On the open where a lifted plane projects injectively modulo \(J_\beta\), projection defines a map to \(\operatorname{Gr}(2,\mathcal A)\). Every plane contained in some \(\bar I_L^{q-1}\) has such a lift. Thus the closure of the image has codimension at least

\[
\begin{aligned}
F_q(k)
&=2(m_0-2)-k(n-k)-2(t_k-2)\\
&=2\left[\binom{n-k}{q-1}-n\right]-k(n-k).
\end{aligned}
\tag{22}
\]

Using the closure avoids an unnecessary assertion that the images \(\bar I_L^{q-1}\) form a vector bundle when \(j_L\) jumps.

For \(1\le k\le q+1\), both

\[
\binom{n-k}{q-1}\ge\binom{2q}{q-1},
\qquad
k(n-k)\le2q(q+1)
\]

hold. Therefore

\[
F_q(k)\ge
2\left[\binom{2q}{q-1}-q^2-4q-1\right]>0
\qquad(q\ge5\text{ odd}).
\tag{23}
\]

For \(q=5\), the last lower bound is \(328\). For \(q\ge7\), unimodality gives

\[
\binom{2q}{q-1}\ge\binom{2q}{2}=2q^2-q,
\]

and \(q^2-5q-1>0\), proving (23). Thus the finite union over all possible nonzero intrinsic linear annihilators remains nondominant, independently of the dimensions of the quotient cohomology groups in (11).

### Cubic endpoint

For \(q=3,n=10\), formula (22) gives

\[
F_3(1)=43,\qquad F_3(2)=20,\qquad F_3(3)=1.
\tag{24}
\]

The intrinsic case \(k=3\) is impossible by (14). For \(k=4\), the representative is a nonzero decomposable four-form \(\det L\). Its cycle condition is

\[
\beta\bmod L=0.
\tag{25}
\]

Let \(X_\beta\subset\operatorname{Gr}(4,V)\) be the locus in (25). For fixed \(L\), it imposes \(\binom63=20\) independent linear conditions on \(\beta\), while \(\dim\operatorname{Gr}(4,10)=24\). The universal incidence is a vector bundle of dimension \(\dim\Lambda^3V+4\). Consequently, for \(\beta\) in a nonempty full-coefficient open,

\[
\dim X_\beta\le4,
\tag{26}
\]

where the empty case is permitted.

If \(\beta\) is concise and \(L\in X_\beta\), every contraction by a covector in \(L^\perp\) belongs to \(I_L^2\), since contraction by that covector preserves the ideal generated by \(L\). These give six independent elements of \(J_\beta\cap I_L^2\). Hence

\[
\dim\bar I_L^2
\le
\left[\binom{10}{2}-\binom62\right]-6
=24.
\tag{27}
\]

Stratifying \(X_\beta\) by the dimension of this image, the resulting plane image has dimension at most

\[
4+\dim\operatorname{Gr}(2,24)=48.
\]

The full primary-plane Grassmannian has dimension

\[
\dim\operatorname{Gr}(2,35)=66.
\]

Thus the \(k=4\) image has codimension at least \(18\). Together with (24) and (14), the entire cubic family in (20) has codimension at least \(18\) on the intersection of the lower-gap, concise, and generic fiber-dimension opens. Each is nonempty, so their intersection is nonempty.

## Scope

The exact theorem (11) identifies the degree-one annihilator with actual quotient cohomology and removes ambiguity about simultaneous factor representatives. Equations (22)–(27) then show that all primary planes arising only from the ideal generated by these factors lie in a proper closed subset after taking closure.

This does not control the full primary annihilator

\[
K_a=\ker\!\left(
\mathcal A\longrightarrow H_\beta^{2q},
\quad A\longmapsto[Aa]
\right).
\]

In general, \(\bar I_{L(a)}^{q-1}\) may be a proper subspace of \(K_a\). A primary plane can annihilate \(a\) through additional relations without lying in the literal ideal image bounded here. The secondary correction also remains part of the physical extension problem. The surviving target is therefore the extra cohomological annihilator and its primary-plane image, rather than the portion forced by degree-one ideal closure.
