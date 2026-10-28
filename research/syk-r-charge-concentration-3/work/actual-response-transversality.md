# Boundary of separate response tests after actual base division

Date: 2026-10-28. Status: a limitation of the proved fixed-target estimate, not an impossibility theorem for coupled transversality. The accepted universal-syzygy proofs are unchanged.

The full theorem in [global-obstruction-closure.md](global-obstruction-closure.md) proves injectivity of the response map $\Psi$ modulo $D$. A universal syzygy after actual base division remains a nonzero element of

$$
\operatorname{im}\Psi\cap
\operatorname{Hom}(\operatorname{Sym}^2\mathcal A,C_\gamma Z).
\tag{1}
$$

The fixed-target avoidance estimate used for bounded operator families cannot establish (1) by simply treating arbitrary operators at more independent fixed coefficient tests.

## Size of one unrestricted response space

Fix a nonzero critical coefficient $\theta\in E_{2s}/\mathbb CD$. As an unrestricted linear map $L:\mathcal A\to P$ varies, its value $L\theta$ can be prescribed arbitrarily. Hence

$$
\operatorname{span}\{m(\theta,L\theta):L\}
=\theta(E_{2s}/\mathbb CD)\subset T.
$$

The inherited full-source evaluation floor, used in [zero-free-rank.md](zero-free-rank.md), gives

$$
\dim\theta(E_{2s}/\mathbb CD)\ge
R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2}.
\tag{2}
$$

The proved actual-base avoidance theorem handles prescribed target subspaces of dimension strictly below

$$
\kappa_s=\mu_sB_s,\qquad
\mu_s=\frac34-\frac{(3s+2)(2s+1)}{(4s+5)(4s+3)},
\qquad
B_s=\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3}.
$$

Consecutive Catalan ratios give the exact comparison

$$
\boxed{
\frac{\kappa_s}{R_s}-1
=-\frac{16s^4+64s^3-226s^2-517s-240}
{4(s-1)(s+4)(4s+3)(4s+5)}.}
\tag{3}
$$

For $s=z+4$, its numerator is

$$
16z^4+320z^3+2078z^2+4843z+2268>0.
$$

Thus, for every $s\ge4$, even this one fixed critical test has an unrestricted response space larger than the budget covered by the avoidance theorem.

This does not show that the actual base intersects that response space, nor that a universal syzygy survives. It shows only that the stated sufficient estimate does not apply to the full operator space at such a test. Adding more tests while treating their response spaces separately does not fix that missing hypothesis. A genuinely coupled argument could still exploit the fact that all responses come from the same $L$.

## A coupled constraint that remains available

If an actual universal $L$ exists, polarization gives

$$
F_\theta L(\eta)+F_\eta L(\theta)=0
\qquad\text{in }\bar T.
$$

Let $U_L=\operatorname{im}L$. For $\theta\in\ker L$, this implies

$$
F_\theta U_L=0.
$$

Therefore the actual coefficient action on $U_L$ factors through $L$ itself. There is a well-defined alternating bilinear map

$$
\beta_L:\Lambda^2U_L\longrightarrow\bar T,
\qquad
\beta_L(L\theta,L\eta)=F_\theta L\eta.
\tag{4}
$$

Well-definedness follows because changing either coefficient lift by $\ker L$ changes no product; alternation is the polarized identity. In particular,

$$
\operatorname{rank}\left[
\mathcal A\longrightarrow\operatorname{Hom}(U_L,\bar T)
\right]\le\dim U_L.
\tag{5}
$$

The actual evaluation floor further forces $\dim U_L\ge d_s+1$ for a nonzero rank-one-pencil universal syzygy, as already proved for its transfer in the zero-free-rank note. Thus the unresolved operator must generate a large source subspace whose entire coefficient action factors through an alternating tensor of the same source dimension.

No general exclusion of such an actual subspace is proved here. A successful continuation needs a coupled expansion or rigidity theorem for (4)--(5), or an incidence bound directly on the full response intersection (1). The absence of the decomposable primitive dual orbit in the generic base annihilator remains an additional, separately proved limitation of the isotropic descent proof.
