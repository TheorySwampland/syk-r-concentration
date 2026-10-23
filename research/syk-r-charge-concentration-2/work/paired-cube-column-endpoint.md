# Endpoint of the paired-cube column residual

Date: 2026-10-23. Author: Lacia research team.

Status: a theoretical endpoint witness for the actual residual system, not independently reviewed. The proof handles the endpoint degrees omitted by the upper primitive-channel argument. It does not by itself supply the generic bridge from a common column class to this residual system.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, numerical multiplication rank, or enumeration was used. The scalar dimension identities below establish representation-theoretic incidence bounds, not numerical exterior-matrix certificates.

## Residual system

Retain the coefficient slice of [the paired-cube witness](paired-cube-zero-compatibility-witness.md):

\[
q=2s+3,\quad
W=H\oplus U_1\oplus U_2\oplus U_3,\quad
\dim H=6s+2,\quad \dim U_i=2,
\]

\[
L=x+\eta_1+\eta_2+\eta_3,
\qquad
\beta=x\gamma_0+\sum_i\eta_i\gamma_i+\sum_\sigma t_\sigma\delta_\sigma,
\tag{1}
\]

where \(\gamma_i\in\mathcal P_H^{2s+1}\), \(\delta_\sigma\in\mathcal P_H^{2s}\), and the eight \(t_\sigma\) select one vector from each \(U_i\). Write

\[
I=\bigcap_{i=1}^3\operatorname{Ann}(\eta_i).
\]

Every monomial in \(I\) occupies each of the three planes, and \(L|_I=x\). For \(s\ge2\), let \(\pi_T\) be the projection

\[
\Lambda^{2q-4}W
=L^{s-1}\Lambda^{q+1}W\oplus T,
\qquad T=\ker L.
\]

Consider the actual residual equations

\[
\boxed{\quad
\beta b=xr,\qquad
\pi_T(\beta h+r)=0,
\quad
h\in\Lambda^{q-4}W,
\ b\in I^{q-2},
\ r\in I^{2q-4}.
\quad}
\tag{2}
\]

For \(s=1\), the second condition is vacuous because \(L^{s-1}=1\) and \(T=0\).

The forced solutions are

\[
\boxed{\quad
(h,b,r)=(L^{s-1}v-u,\ xu,\ \beta u),
\qquad v\in W,\quad u\in I^{q-4}.
\quad}
\tag{3}
\]

**Theorem.** For each endpoint \(s\in\{1,2,3\}\), equivalently \(q\in\{5,7,9\}\), a nonempty coefficient open in the actual slice (1) has only the forced solutions (3).

The proof first forces \(b\in xI^{q-4}\). The change

\[
(h,b,r)\longmapsto(h+u,\ b-xu,\ r-\beta u)
\tag{4}
\]

preserves (2). After removing such a \(b\), one has \(xr=0\), hence \(Lr=0\). The accepted zero-compatibility witness then gives \(h\in L^{s-1}W\) and \(r=0\), proving (3). Thus it suffices to force divisibility of \(b\) by \(x\).

## Primitive part with three single planes

The quotient \(I^{q-2}/xI^{q-4}\) has components indexed by the number \(k\) of planes contributing one vector. The \(k=3\) component has eight coefficients

\[
b_\sigma\in\mathcal P_H^{2s-2}.
\]

In \(\beta b=xr\), the coefficient of \(\eta_1\eta_2\eta_3\), modulo multiplication by \(x\), gives

\[
\boxed{\quad
\Pi_{\mathcal P_H^{4s-2}}
\left(\sum_\sigma\delta_\sigma b_\sigma\right)=0.
\quad}
\tag{5}
\]

The other contribution to this coefficient is already divisible by \(x\). The primitive target in (5) exists precisely at the two endpoints under consideration, since \(4s-2\le3s+1\) for \(s=2,3\).

For a generic actual tuple of eight \(\delta_\sigma\), the row map

\[
(\mathcal P_H^{2s-2})^8\longrightarrow\mathcal P_H^{4s-2},
\qquad (b_\sigma)\longmapsto
\Pi\left(\sum_\sigma\delta_\sigma b_\sigma\right)
\tag{6}
\]

is injective at both endpoints. Here is the full incidence criterion. Its coefficient, single-source, and target dimensions are

\[
a=\dim\mathcal P_H^{2s},\quad
b=\dim\mathcal P_H^{2s-2},\quad
c=\dim\mathcal P_H^{4s-2}.
\]

All three representation slots of the row tensor are irreducible under the compact symplectic group and the unitary group mixing the eight rows, so their Gram operators are scalar. The coupling is nonzero: wedge highest-weight isotropic forms on disjoint index sets of sizes \(2s\) and \(2s-2\). Their union has size \(4s-2\), at most the symplectic rank, and the product is already primitive.

The differentiated rank-stratum estimate has slope

\[
\theta=\frac ba+\frac{8b}{c}.
\]

The exact primitive-dimension identities give

\[
\begin{array}{c|c|c|c|c}
s&a&b&c&\theta\\ \hline
2&910&90&2002&459/1001\\
3&33915&4655&58786&511/663
\end{array}
\tag{7}
\]

Both slopes are less than one. Every nonzero source tuple has positive coefficient rank, because the equivariant map from a single irreducible source slot to \(\operatorname{Hom}(\mathcal P_H^{2s},\mathcal P_H^{4s-2})\) is nonzero and hence injective. Projectivizing a rank-\(\rho\) source stratum bounds its dimension by \(\theta\rho-1\), while its vanishing imposes \(\rho\) independent coefficient conditions. The bad coefficient incidence is therefore proper, proving (6).

Equation (5) forces every primitive \(b_\sigma\) to vanish. Thus the entire \(k=3\) component of \(b\) is divisible by \(x\).

## Paired component

It suffices first to set all \(\delta_\sigma=0\) in the joint \(\{k=1,2\}\) block. Its residual map is linear on fixed finite-dimensional quotient spaces after removing (3); injectivity is an open rank condition. Once proved at this specialization, it remains a nonempty open when the degree-three coefficients are restored. This is the same block-preservation and openness used in the zero-compatibility witness.

For \(k=2\), suppress the two fixed single vectors and denote the remaining paired form by \(\eta\). Write

\[
b=\eta b_1,\qquad
h=h_0+\eta h_1,\qquad
r=\eta(\gamma_0b_1+t),\qquad xt=0.
\]

The body degrees of \(b_1,h_0,h_1\) are \(2s-3,2s-3,2s-5\). Put \(A=s-1\). The \(\mathcal P_H^{2s+2}\) quotient equation is

\[
\Pi\left[
\gamma_0(xh_1+b_1-Ah_0)+\gamma_i h_0
\right]=0.
\tag{8}
\]

The free term \(t\) has primitive degree \(2s+4\), so it does not contribute to (8). The accepted two-row primitive injection in the companion witness forces

\[
h_0=0,\qquad b_1=-xh_1.
\tag{9}
\]

For \(s=2\), the \(h_1\) degree is negative, so \(b_1=0\). For \(s=3\), (9) gives the required divisibility directly.

For \(k=1\), suppress the fixed single vector and write the two paired forms as \(\eta_a,\eta_b\). Then

\[
b=\eta_a\eta_b b_{ab},\qquad
h=h_0+\eta_a h_a+\eta_b h_b+\eta_a\eta_b h_{ab}.
\]

At both endpoints, multiplication by \(x\) is injective in body degree \(4s-3\), so \(\beta b=xr\) gives \(r=\eta_a\eta_b\gamma_0b_{ab}\). The lower three-row primitive equation forces the following three actual expressions to vanish:

\[
\begin{aligned}
H_0&=sA h_0-Ax(h_a+h_b)+x^2h_{ab}+xb_{ab},\\
H_a&=-Ah_0+xh_b,\\
H_b&=-Ah_0+xh_a.
\end{aligned}
\tag{10}
\]

These are the zero-compatibility coefficients with the additional term \(xb_{ab}\) in the top position. At \(s=2\), the \(h_{ab}\) degree is negative. Equations (10) give \(h_0=tx\), \(h_a=h_b=t\), and then \(b_{ab}=0\).

At \(s=3\), write \(h_0=xv\). Equations (10) become

\[
h_a=h_b=2v,\qquad b_{ab}=2v-xh_{ab}.
\tag{11}
\]

The upper component antisymmetric in the two paired planes gives

\[
\Pi_{\mathcal P_H^{2s+3}}\bigl((\gamma_a-\gamma_b)v\bigr)=0,
\tag{12}
\]

with product Lefschetz exponent \(s-3\). A generic coefficient in \(\mathcal P_H^{2s+1}\) makes this map injective on

\[
\Lambda^{2s-4}H/\mathbb Cx^{s-2}
\]

for every \(s\ge3\). To see this uniformly, its source summands are \(x^{s-2-j}\mathcal P_H^{2j}\), \(1\le j\le s-2\); the highest-weight product with \(j-1\) paired contractions gives nonzero coupling to \(\mathcal P_H^{2s+3}\). With \(M=\binom{6s+2}{2s+1}\), the coefficient dimension is greater than \(3M/4\), the source dimension is less than \(M/32\), and

\[
\frac{\dim\mathcal P_H^{2s+3}}M
=\frac{6(2s+1)(s-1)}{(2s+2)(2s+3)}>1.
\]

Balancing the inequivalent source summands gives incidence slope less than \(7/96\). The usual projective rank-stratum argument proves the assertion. Applied to (12) at \(s=3\), it gives \(v\in\mathbb Cx\), and (11) yields \(b_{ab}\in\mathbb Cx\).

Thus all \(k=1,2\) components of \(b\) are divisible by \(x\). At the specialization \(\delta=0\), the remaining kernel after this divisibility is removed by the accepted \(\{k=1,2\}\) zero-compatibility block. Hence the required quotient residual map is injective there, and its nonempty open persists after the degree-three coefficients are restored.

## The remaining paired volume

The \(k=0\) component of \(b\) is

\[
\eta_1\eta_2\eta_3 b_0,
\qquad b_0\in\Lambda^{2s-5}H.
\]

It is absent for \(s=2\). After the preceding steps and gauge (4), this already gives \(b=0\), so zero compatibility completes that endpoint.

For \(s=3\), one has \(b_0\in H\). Remove the \(x\)-divisible components of \(b\) by (4). Use the notation

\[
x_I=x^{|I|}h_I,\qquad x_\varnothing=h_\varnothing
\]

for the zero-single sector of \(h\). The middle four-row equations of the zero-compatibility witness are unchanged in their two difference components, and give

\[
x_i=2x_\varnothing,\qquad x_{12}=x_{13}=x_{23}=y.
\]

The top source \(h_{123}\) has negative body degree, while the residual adds the modified top amplitude

\[
z=x^2b_0.
\]

The remaining middle equation is exactly the accepted mixed primitive row, with

\[
U=z-2y+4x_\varnothing,
\qquad V=y-2x_\varnothing.
\tag{13}
\]

The eight even inputs are the three-single coefficients of \(h\), modulo their scalar symplectic powers. All coefficients remain the actual \(\gamma_0,\gamma_1+\gamma_2+\gamma_3,\delta_\sigma\). The mixed-row theorem forces \(U=V=0\). First \(V=0\) gives \(y=2x_\varnothing\); then \(U=0\) gives \(z=0\). Ambient injectivity of \(x^2\) on \(H\) gives \(b_0=0\). Zero compatibility again finishes the residual system.

## Identity-factor endpoint

For \(s=1\), \(q=5\), the body has symplectic rank four and \(L^{s-1}=1\). The space \(I^{q-2}=I^3\) consists of eight three-single monomials with scalar coefficients \(b_\sigma\), whereas \(I^{q-4}=I^1=0\).

The paired-volume component of \(\beta b=xr\) says

\[
\sum_\sigma\delta_\sigma b_\sigma\in\mathbb Cx.
\]

Each \(\delta_\sigma\) lies in \(\mathcal P_H^2\). Choose the eight coefficients linearly independent in this primitive space, whose dimension is twenty-seven. The displayed equation forces \(b=0\). Now \(xr=0\), and every component of \(r\in I^6\) has body degree at most three. Multiplication by \(x\) is injective in all those degrees, so \(r=0\). Finally \(h\in\Lambda^1W=W=L^0W\) is exactly the forced source.

## One coefficient open

The eight-row top-primitive injection, the paired-block injection, the auxiliary odd-row injection, the accepted mixed row, and the zero-compatibility witness are nonempty rank opens in the same irreducible coefficient slice. The maps taking \((\gamma_i)\) to a required pair, triple, or difference are surjective. The paired block is proved first at \(\delta=0\), then retained by openness; the top-primitive row uses the independent \(\delta_\sigma\). Thus these opens intersect.

This proves (3) for all three endpoints. The argument retains the equation \(\beta b=xr\), the actual projected lift, and the same coefficient tuple throughout. Its use in full four-column separation additionally requires the separate generic reduction to (2).
