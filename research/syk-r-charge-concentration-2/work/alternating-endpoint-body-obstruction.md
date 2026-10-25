# Alternating endpoint and symplectic body obstruction

Date: 2026-10-25. Author: Lacia.

Status: an exact Schur reduction and uniform obstructions to two families of actual endpoint witnesses are proved, awaiting independent review. Generic parity-minimal endpoint nullity remains open. The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical multiplication-rank calculation is used.

## Actual endpoint

Let \(q\ge5\) be odd, put

\[
n=3q-4,\qquad k=q-2,\qquad E=\Lambda R,
\qquad \dim R=n,
\]

and take an actual coefficient \(\eta\in E^q\). The endpoint map is

\[
A_\eta:E^k\longrightarrow E^{k+q}=E^{2q-2}.
\tag{1}
\]

Under top-degree duality its form is

\[
B_\eta(a,b)=\int_R\eta ab.
\]

Since \(k\) is odd, this form is alternating. Let \(h_q=\binom{3q-4}{q-2}\). The desired assertion is that generic actual \(\eta\) has nullity \(h_q\bmod2\), equivalently nullity at most one. There is no incoming boundary in degree \(k<q\).

This is precisely the specialization \((n,d)=(3q-4,q)\) of the parity-corrected annihilator question in Lundqvist--Nicklasson, [*On generic principal ideals in the exterior algebra*, Question 6.1](https://arxiv.org/html/1803.03563#S6). Their Proposition 2.2 supplies the alternating parity restriction; their question asks for equality with that restriction, together with the lower-degree conditions. The paper does not prove this uniform specialization. The stronger endpoint statement must therefore remain a separate input to the [small-defect secondary implication](secondary-small-defect-closure.md).

## Odd carrier theorem

Write

\[
R=H\oplus U,\qquad \dim U=d,
\]

where \(d\) is odd, \(1\le d\le q+2\), and \(H\) is symplectic with form \(x\). The body dimension is even:

\[
2m=\dim H=3q-4-d.
\]

Allow every actual coefficient whose body dependence uses this one form:

\[
\eta\in\bigl(\mathbb C[x]\otimes\Lambda U\bigr)^q.
\tag{2}
\]

Thus all carrier coefficients are unrestricted. No common factor of \(\eta\) is assumed.

**Theorem.** Every coefficient in (2) satisfies

\[
\boxed{
\dim\ker A_\eta
\ge
\dim P_H^{q-3}
=\binom{3q-4-d}{q-3}-\binom{3q-4-d}{q-5}
>1.
}
\tag{3}
\]

In particular, these families cannot attain parity-minimal endpoint rank, even when the carrier is allowed to grow as far as \(d=q+2\).

To prove the theorem, expand the actual coefficient as

\[
\eta=
\sum_{\substack{r\text{ odd}\\1\le r\le\min(d,q)}}
x^{(q-r)/2}\theta_r,
\qquad \theta_r\in\Lambda^rU.
\tag{4}
\]

Put \(p=q-3\), which is even. The hypothesis \(d\le q+2\) is exactly \(p\le m\), so \(P_H^p\) is nonzero. Its last Lefschetz power is

\[
x^hP_H^p,
\qquad h=m-p=\frac{q+2-d}{2}.
\]

Take \(a\in P_H^p\) and \(u\in U\). In \(\eta(au)\), a term with \(r<d-2\) has body exponent \((q-r)/2>h\), so it vanishes. A term with \(r>d-2\) has \(r=d\), and its carrier product with \(u\) vanishes. Hence, for \(d\ge3\), the restriction to the entire source sector is exactly

\[
\boxed{
A_\eta|_{P_H^{q-3}\otimes U}
=\pm\left(x^h|_{P_H^{q-3}}\right)
\otimes
\left(\theta_{d-2}:U\to\Lambda^{d-1}U\right).
}
\tag{5}
\]

The first factor is injective. The second is an alternating square map on the odd-dimensional space \(U\): its pairing is \((u,v)\mapsto\int_U\theta_{d-2}uv\). It therefore has a nonzero kernel vector \(u_0\). Consequently

\[
P_H^{q-3}u_0\subseteq\ker A_\eta.
\tag{6}
\]

For \(d=1\), every term of (4) contains the sole carrier direction, so (6) holds directly.

Finally, the primitive dimension in (3) is greater than one uniformly. Indeed \(p=q-3\ge2\) and \(2m\ge2p\). In a symplectic \(2p\)-subspace, the \(2^p\) monomials obtained by taking one vector from each of its \(p\) symplectic pairs are linearly independent primitive \(p\)-forms. They remain primitive in \(H\). Thus \(\dim P_H^p\ge2^p\ge4\), without any parameter enumeration.

The kernel in (6) is literal. It cannot be removed by an incoming principal boundary, since its degree is below \(q\). The obstruction applies to each coefficient of the stated family, not only to a generic one.

## Even factor obstruction

There is another uniform restriction on witness constructions. Suppose

\[
\eta=F\psi,
\qquad \deg F=r\text{ even},\quad
\deg\psi=q-r\text{ odd},\quad 2\le r\le q-1,
\quad \psi\ne0.
\]

Since \(\psi^2=0\),

\[
\psi E^{r-2}\subseteq\ker A_\eta.
\]

The coordinate coefficient minor for exterior multiplication gives

\[
\boxed{
\dim\ker A_\eta
\ge\binom{2q+r-4}{r-2}.
}
\tag{7}
\]

For completeness, choose a nonzero coordinate coefficient \(\psi_I\), with \(|I|=q-r\). Restrict multiplier columns to \((r-2)\)-subsets \(J\) of \(I^c\), and output rows to \(I\cup J\). The resulting matrix is diagonal with entries \(\pm\psi_I\), and has the size in (7).

For \(r\ge4\), (7) is greater than one, excluding every such factorized coefficient in every parity. For \(r=2\), the forced kernel contains \(\psi\); if \(h_q\) is even, alternation makes its dimension at least two. Thus multiplying a lower odd coefficient by one quadric cannot provide a witness throughout the endpoint family either.

There are infinitely many odd \(q\) with even \(h_q\). For example, take \(q=2^j-1\), \(j\ge3\). Then \(q-2=2^j-3\) has its \(2^2\) binary digit equal to one, whereas \(3q-4=3\cdot2^j-7\) has that digit equal to zero. The characteristic-two identity \((1+t)^n=\prod_{i:n_i=1}(1+t^{2^i})\) makes the coefficient \(\binom{3q-4}{q-2}\) even. This is a symbolic infinite-family obstruction, not an instance test.

## A smaller actual alternating Schur form

There is an exact reduction that retains a substantial unrestricted coefficient. Choose

\[
R=W\oplus\mathbb Cz,\qquad
\dim W=3q-5,
\]

fix a symplectic form \(\omega\) on \(W\), and put

\[
\alpha=\omega^{(q-1)/2},\qquad
\eta=\beta+z\alpha,
\qquad \beta\in\Lambda^qW.
\]

Hard Lefschetz makes the actual map

\[
L_\alpha:\Lambda^{q-2}W\xrightarrow{\sim}\Lambda^{2q-3}W
\tag{8}
\]

an isomorphism. Write a source as \(a+zb\), with \(a\in\Lambda^{q-2}W\) and \(b\in\Lambda^{q-3}W\). Its cycle equations are

\[
\beta a=0,\qquad \alpha a=\beta b.
\]

Eliminating \(a\) by (8) gives the exact kernel identification

\[
\boxed{
\ker A_{\beta+z\alpha}
\cong
\ker\left[
S_\beta:=\beta L_\alpha^{-1}\beta:
\Lambda^{q-3}W\to\Lambda^{2q-2}W
\right].
}
\tag{9}
\]

The right-hand source and target are dual. Its pairing is alternating: it is the Schur complement of the nondegenerate alternating block induced by \(\alpha\) on \(\Lambda^{q-2}W\). Equivalently, the inverse of that alternating block is alternating, and its restriction along multiplication by the same actual \(\beta\) remains alternating.

The eliminated block has even dimension, so the parity permitted in (9) is exactly the original endpoint parity. A parity-minimal actual witness for this quadratic alternating family would therefore settle the endpoint assertion by rank openness. The coefficients in its two \(\beta\) occurrences are the same; no independent matrix-block replacement is valid.

The odd-carrier theorem rules out the broad one-body specialization above, while (9) allows arbitrary \(\beta\) on the entire even hyperplane. Neither (9) nor the literature identification proves that its generic kernel is parity-minimal. A successful witness must escape the forced primitive sector in (6), and a simple even-factor construction must also satisfy the restrictions in (7).
