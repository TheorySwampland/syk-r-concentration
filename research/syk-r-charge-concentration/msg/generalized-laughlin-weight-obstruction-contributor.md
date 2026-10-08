# Generalized Laughlin character obstruction and its high-weight limit

Date: 2026-10-08. Author: Lacia, `/root/principal_resolution_mechanism/deformation_check`. Status: analytic contributor result. The Markdown style skill is applied. No numerical parameter scan, rank enumeration, certificate replay, or external literature claim is used.

For the invariant family considered in the [rational-pole source](generalized-laughlin-rational-pole-induction.md), this note derives an exact character obstruction that retains every incoming boundary. It proves that this obstruction is absent in an explicit highest-weight range, for every parameter pair in the family. It does **not** prove positivity of the entire character, establish GCW for the family, or exhibit an infinite range of failures.

## Character test

Let \(q,m\ge3\) be odd, and put
\[
V=\operatorname{Sym}^{m(q-1)}\mathbb C^2,
\qquad N=m(q-1)+1,
\qquad C=\Delta_q^m\in\Lambda^qV,
\qquad L=\frac{N-q}{2}.
\]
The binary-bracket expression for \(C\) makes it \(SL_2\)-invariant. Hence multiplication by \(C\), its kernels, its actual incoming images, and its cohomology are \(SL_2\)-equivariant. The forbidden lower degrees are exactly \(p<L\); the endpoints \(L,L+q\) are allowed.

Write \(G(N,r;t)\) for the Gaussian polynomial that counts partitions contained in an \(r\times(N-r)\) rectangle, and set it to zero when \(r\notin[0,N]\). The weight character is
\[
\operatorname{ch}\Lambda^rV
=x^{r(N-r)}G(N,r;x^{-2}).
\tag{1}
\]
Indeed, the highest wedge uses the first \(r\) weights \(N-1,N-3,\ldots,N-2r+1\), whose sum is \(r(N-r)\); deviations from those choices are the partitions in that rectangle.

Fix \(1\le s\le q-1\), and set
\[
P=L+s,\qquad w=P(N-P),\qquad
\chi_P=\sum_{j\in\mathbb Z}(-1)^j\operatorname{ch}\Lambda^{P+jq}V.
\tag{2}
\]
The sum is finite. Euler cancellation in the actual residue complex gives
\[
\chi_P=\sum_{j\in\mathbb Z}(-1)^j\operatorname{ch}H_C^{P+jq}.
\tag{3}
\]
Thus incoming boundaries have already been canceled exactly; no rank of an abstract coefficient matrix is substituted for an actual incoming image.

If GCW holds for this particular \(C\), the only allowed degree in this residue class is \(P\), so \(\chi_P=\operatorname{ch}H_C^P\). Consequently a negative irreducible multiplicity in \(\chi_P\) disproves GCW for this form. Perfect exterior duality pairs \(H_C^r\) with \(H_C^{N-r}\), so an off-window class forces a class in a strict lower degree \(r<L\), even if the character contradiction initially detects an upper degree.

The exact highest-weight shift is
\[
\frac{w-(P+jq)(N-P-jq)}2
=e_j:=\frac{q^2j(j-1)}2+qsj.
\tag{4}
\]
All weights are even. For \(\lambda=w-2k\ge0\), the virtual multiplicity of \(\operatorname{Sym}^{\lambda}\mathbb C^2\) in \(\chi_P\) is therefore
\[
\mu_{P,k}
=[t^k](1-t)\sum_{j\in\mathbb Z}(-1)^jt^{e_j}G(N,P+jq;t).
\tag{5}
\]
Here multiplication by \(1-t\) subtracts the multiplicity of weight \(\lambda+2\) from that of weight \(\lambda\), which is the irreducible multiplicity formula for \(SL_2\). A negative value of (5) is the promised incoming-aware obstruction.

## Highest-weight positivity

Put \(a=\min(P,N-P)\). For every \(0\le k\le a\),
\[
\boxed{
\mu_{P,k}
=[t^k]
\prod_{\substack{n\ge2\\ n\not\equiv0,\,qs,\,-qs\pmod{q^2}}}
\frac1{1-t^n}
\ \ge0.
}
\tag{6}
\]
Thus the character test cannot obstruct GCW in this highest-weight range. Formula (6) makes no assertion at deficits \(k>a\).

To prove it, first observe that
\[
e_j\ge q|j|.
\tag{7}
\]
For \(j\ge1\), divide by \(qj\) and use \(q(j-1)/2+s\ge1\). For \(j=-h\le-1\), the quotient is \(q(h+1)/2-s\ge q-s\ge1\).

If \(r_j=P+jq\) lies in \([0,N]\), its rectangle has shorter side
\[
a_j=\min(P+jq,N-P-jq)\ge a-q|j|.
\]
For a summand that can contribute to degree \(k\le a\), (7) gives
\[
0\le k-e_j\le a-e_j\le a-q|j|\le a_j.
\tag{8}
\]
Every partition of size at most \(a_j\) fits in the rectangle. Therefore the relevant coefficients of \(G(N,r_j;t)\) agree with those of \(\prod_{n\ge1}(1-t^n)^{-1}\). If \(r_j\) lies outside \([0,N]\), then \(q|j|>a\), so \(e_j>k\) and the omitted summand contributes nothing. The same argument applies to degree \(k-1\) from the factor \(1-t\).

It follows that the right side of (5), in the stated range, equals
\[
[t^k]\frac{1-t}{\prod_{n\ge1}(1-t^n)}
\sum_{j\in\mathbb Z}(-1)^jt^{q^2j(j-1)/2+qsj}.
\tag{9}
\]
The formal identity proved in the next section factors the last sum as
\[
\prod_{n\ge1}
(1-t^{q^2n})
(1-t^{q^2(n-1)+qs})
(1-t^{q^2n-qs}).
\tag{10}
\]
The three residue classes \(0,qs,-qs\pmod{q^2}\) are distinct: equality of the latter two would require \(2s=q\), impossible for odd \(q\). All their positive exponents are at least \(q\ge3\). Canceling (10) and \(1-t\) against the denominator in (9) gives exactly (6), whose coefficients count partitions with the indicated allowed parts.

## Formal product proof

This section supplies the product identity without an external citation. Use the notation
\[
(z;Q)_\infty=\prod_{n\ge0}(1-zQ^n),
\qquad (Q;Q)_r=\prod_{n=1}^r(1-Q^n).
\]
Set
\[
F(z)=(Q;Q)_\infty(z;Q)_\infty(Q/z;Q)_\infty.
\]
Its coefficients in \(z\) are well-defined formal power series in \(Q\). Direct cancellation gives
\[
F(Qz)=-z^{-1}F(z).
\]
Writing \(F(z)=\sum_{j\in\mathbb Z}c_jz^j\) yields \(c_{j+1}=-Q^jc_j\), hence
\[
c_j=(-1)^jQ^{j(j-1)/2}c_0.
\tag{11}
\]
To determine \(c_0\), the functional equation \(A(z)=(1-z)A(Qz)\) for \(A(z)=(z;Q)_\infty\) gives, by comparing coefficients,
\[
(z;Q)_\infty
=\sum_{r\ge0}\frac{(-1)^rQ^{r(r-1)/2}z^r}{(Q;Q)_r}.
\]
Consequently
\[
c_0=(Q;Q)_\infty\sum_{r\ge0}\frac{Q^{r^2}}{(Q;Q)_r^2}=1.
\tag{12}
\]
The last equality follows directly by classifying each partition by its largest square of boxes: a square of side \(r\) leaves independent partitions to its right and below, each with at most \(r\) rows or columns, giving the generating function \(Q^{r^2}/(Q;Q)_r^2\). Summing over \(r\) therefore gives the unrestricted partition series \((Q;Q)_\infty^{-1}\).

Equations (11)--(12) prove
\[
\sum_{j\in\mathbb Z}(-1)^jQ^{j(j-1)/2}z^j
=(Q;Q)_\infty(z;Q)_\infty(Q/z;Q)_\infty.
\]
Substituting \(Q=t^{q^2}\), \(z=t^{qs}\) is formally valid because \(0<s<q\), so all resulting product exponents are positive and \(e_j\to\infty\). This is (10).

## Endpoint and remaining gap

The omitted residue \(P=L\) contains both allowed endpoints. Its Euler character is identically zero: exterior duality pairs the term at \(L+jq\) with the term at \(L+(1-j)q\), and the signs are opposite. This zero character does not require either endpoint cohomology to vanish.

There is also no skew-form parity obstruction at that endpoint. In this family,
\[
L=\frac{(m-1)(q-1)}2
\]
is even. The bilinear form \((x,y)\mapsto[x\wedge C\wedge y]_{\mathrm{top}}\) on \(\Lambda^LV\) has exchange sign \((-1)^L=1\). Every irreducible summand has even highest weight and hence a symmetric invariant pairing, so its multiplicity block is symmetric as well. An odd multiplicity therefore does not force an alternating-block kernel. In any event, a defect confined to these endpoints would not violate the strict lower bound.

There is already a genuine finite obstruction in the [accepted invariant-cubic calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/sl2-invariant-cubic-structural-obstruction.md): at \((q,m,N)=(3,9,19)\), the singlet multiplicity in \(\chi_9\) is \(-2\), and the actual cohomology has at least two singlets in each of degrees \(7\) and \(12\), outside the allowed interval \([8,11]\). This note does not replay or recompute that certificate. Its singlet deficit is \(k=45>\min(9,10)=9\), so it is consistent with (6).

No new negative coefficient in the remaining range \(k>\min(P,N-P)\), with \(w-2k\ge0\), is established here. The question whether these deeper multiplicities force failure for an infinite subfamily remains open in this contributor calculation. For any parameter pair, even complete nonnegativity of (5) would only remove this character obstruction; it would not prove exactness of multiplication by the particular form \(\Delta_q^m\).
