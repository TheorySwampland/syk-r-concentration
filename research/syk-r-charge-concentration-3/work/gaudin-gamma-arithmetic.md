# Exact two-adic reductions of the boundary cofactor

Date: 2026-10-28. Status: the integral cofactor formulation and the two infinite-family reductions below are proved; independent review pending. No nonzero cofactor or value of \(\gamma_{p-1}\) is established.

This is an arithmetic continuation of the actual boundary operator in [gaudin-gamma-pairing.md](gaudin-gamma-pairing.md). It retains the reciprocal-binomial coefficients and the one-letter evaluation functional. It does not use collision-divisor valuations.

## Integral lattice and the exact cofactor

Use the integral symmetric-function lattice \(\Lambda_{\mathbb Z}\), with either its monomial or elementary basis. Put \(n=p-1\) and

\[
T_n=\sum_{r=0}^{n}c_rM_{E_r}d_r,\qquad
c_r=\binom{2n}{r}^{-1},\qquad
E_r=e_r[2X],\qquad
d_rF=[x^r]F[X+x].
\]

Both \(M_{E_r}\) and \(d_r\) preserve the integral lattice in their applicable degrees. The input \(e_p\) and the functional \(\ell(F)=F[1]\) are integral. In the elementary basis, \(\ell\) selects the coefficient of \(e_1^p\).

If \(D\) clears the scalar denominators and \(A=DT_n|_{\Lambda_p}\), then exactly

\[
\boxed{
\gamma_n
=D\,\frac{\ell\,\operatorname{adj}(A)e_p}{\det A}.
}
\tag{1}
\]

The same formula is valid over the local ring \(\mathbb Z_{(2)}\) when \(D\) is only a two-adic clearing power. The inherited characteristic-zero invertibility of \(T_n\) makes the denominator nonzero, but does not determine the arithmetic numerator.

In particular, a nonzero residue of the operator itself is not yet a nonzero residue of the endpoint cofactor in (1).

## Content of the doubled elementary alphabet

Let \(e(t)=\sum_{j\ge0}e_jt^j\). Then

\[
\sum_{r\ge0}E_rt^r=e(t)^2.
\]

For odd \(r\),

\[
E_r=2\sum_{0\le a<r-a}e_ae_{r-a};
\]

its integral content is exactly \(2\), since the \(e_r\) term has coefficient \(2\). For even \(r\), its content is \(1\), because the coefficient of \(e_{r/2}^2\) is \(1\).

Over \(\mathbb F_2\),

\[
\boxed{
E_{2s}\equiv e_s^2,\qquad E_{2s+1}\equiv0.
}
\tag{2}
\]

The integral half-derivative polynomial

\[
h_r:=\frac r2 E_r
=\sum_{a+b=r}b\,e_ae_b
\tag{3}
\]

is defined for every \(r\), including odd \(r\). Its generating function is \(t e(t)e'(t)\). Newton's identity also gives

\[
h_r=\sum_{i=1}^{r}(-1)^{i-1}p_iE_{r-i},
\]

hence

\[
\boxed{
\overline h_r
=\sum_{\substack{i+2j=r\\i\ge1}}p_i e_j^2
\quad\text{in }\Lambda_{\mathbb F_2}.
}
\tag{4}
\]

## A unique deepest pole when \(p\) is a power of two

Let \(p=2^k\), \(k\ge3\), so \(2n=2^{k+1}-2\). For \(0\le r\le p-1\),

\[
\boxed{
v_2\binom{2p-2}{r}
=
\begin{cases}
0,&r\text{ even},\\
v_2(r+1),&r\text{ odd}.
\end{cases}
}
\tag{5}
\]

A direct proof uses

\[
\binom{2^{k+1}-2}{r}
=\frac{2^{k+1}-1-r}{2^{k+1}-1}
\binom{2^{k+1}-1}{r}.
\]

The last binomial is odd: modulo two,
\((1+x)^{2^{k+1}-1}=1+x+\cdots+x^{2^{k+1}-1}\).
Since \(0<r+1<2^{k+1}\), the numerator's valuation is \(v_2(r+1)\).

Combining (5) with the content calculation, the unique deepest operator pole is the term \(r=p-1\), of order \(k-1\). Every lower \(r\)-term has strictly smaller pole order. Thus

\[
A_k:=2^{k-1}T_{p-1}|_{\Lambda_p}
\]

is integral over \(\mathbb Z_{(2)}\), and its reduction has rank one.

More explicitly, for \(p>2\),

\[
d_{p-1}F=\zeta(F)p_1,\qquad
\zeta(F)=[m_{(p-1,1)}]F.
\]

Set

\[
u=\frac{E_{p-1}}2\,p_1.
\]

Then

\[
\boxed{\overline A_k=\overline u\otimes\overline\zeta.}
\tag{6}
\]

The scalar \(2^kc_{p-1}\) multiplying this outer product is an odd unit and therefore reduces to one. The vector \(\overline u\) is nonzero: its coefficient at the monomial type
\((3,2^{(p-4)/2},1)\)
is one. The functional \(\overline\zeta\) is nonzero by definition.

This proves the residue rank uniformly; it is not a finite-instance rank computation.

## The deepest pole is square-zero and misses both endpoints

The rank-one residue (6) has additional exact structure. The monomials of \(E_{p-1}\) have individual parts at most two, so those of \(u\) have parts at most three. Since \(p-1>3\),

\[
\zeta(u)=0.
\]

Also \(e_p=m_{(1^p)}\), so \(\zeta(e_p)=0\). Finally,

\[
\ell(u)
=\frac12e_{p-1}[2]\,p_1[1]
=\frac12\binom2{p-1}=0.
\]

Consequently,

\[
\boxed{
N:=u\otimes\zeta
\quad\text{satisfies}\quad
N^2=0,\qquad Ne_p=0,\qquad \ell N=0.
}
\tag{7}
\]

These equalities hold over characteristic zero as well as after reduction.

In particular, the unique deepest two-adic pole does not directly couple the actual input and output. Since \(\dim\Lambda_p>2\), the rank-one reduction (6) makes both \(\det A_k\) and every entry of \(\operatorname{adj}(A_k)\) vanish modulo two. Thus a first-residue argument does not decide the cofactor in (1).

For a precise statement of what remains, write

\[
T_{p-1}=R+\kappa\,u\zeta,\qquad
\kappa=2c_{p-1},
\]

where \(R\) retains every lower actual channel. The channel-deletion theorem in [gaudin-mixed-channel-elimination.md](gaudin-mixed-channel-elimination.md) proves \(R\) invertible over \(\mathbb Q\). Sherman–Morrison gives

\[
\boxed{
\gamma_{p-1}
=
\ell R^{-1}e_p
-
\frac{\kappa\,(\ell R^{-1}u)(\zeta R^{-1}e_p)}
{1+\kappa\,\zeta R^{-1}u}.
}
\tag{8}
\]

Equation (8) retains the lower-channel mixing invisible in (7). No valuation of its three inverse pairings is supplied by the rank-one residue alone.

## A different residue when \(n\) is a power of two

Now let \(n=2^k\), \(k\ge2\), and \(p=n+1\). The identity

\[
\binom{2^{k+1}}r
=\frac{2^{k+1}}r
\binom{2^{k+1}-1}{r-1}
\]

gives

\[
v_2\binom{2n}{r}=k+1-v_2(r)
\qquad(1\le r\le n).
\]

Since the last binomial is an odd unit,

\[
2^kc_rE_r
=\frac{h_r}{\binom{2^{k+1}-1}{r-1}}
\]

is integral over \(\mathbb Z_{(2)}\). The exact operator reduction is therefore

\[
\boxed{
\overline{2^kT_n}
=
\mathcal L_n
:=
\sum_{r=1}^{n}\overline h_r\,d_r
=
\sum_{\substack{i+2j\le n\\i\ge1}}
p_i e_j^2\,d_{i+2j}.
}
\tag{9}
\]

The identity term disappears modulo two. This is a multi-channel residue, not the single top pole of (6).

The residue is nonzero. Since \(p=2^k+1\), the Frobenius expansion of \((e_1+x)^p\) shows that the only nonzero \(d_r(e_1^p)\) with \(1\le r\le n\) occur at \(r=1,n\). The first contributes \(e_1^p\), while \(\overline h_n=0\) for \(k\ge2\). Thus

\[
\mathcal L_n(e_1^p)=e_1^p.
\]

On the other hand, \(\mathcal L_n(p_p)=0\), since \(d_rp_p=0\) for \(0<r<p\). The reduction is therefore singular. A description of its full kernel, its higher two-adic lifting, or its endpoint cofactor is still needed.

## A separate large-prime reduction

There is also an exact reduction that does not involve a pole. If \(\lambda=2p-1\) is prime, then

\[
\binom{2p-2}{r}
=\binom{\lambda-1}{r}
\equiv(-1)^r\pmod\lambda.
\]

All the actual coefficients are \(\lambda\)-adic units, and

\[
\boxed{
T_{p-1}\equiv
\sum_{r=0}^{p-1}(-1)^rE_rd_r
\pmod\lambda.
}
\tag{10}
\]

If \(V_0=\sum_{r=0}^{p}(-1)^rE_rd_r\) denotes the completed degree-\(p\) zero mode, the actual reduction is

\[
V_0-(-1)^pE_p\otimes\ell.
\]

The missing rank-one boundary term is essential. Equation (10) is only an exact reduction; no rank or cofactor property of this vertex operator is inferred here.

## Remaining arithmetic gap

The two-adic families retain the true integral lattice and endpoint functional. For \(p=2^k\), the unique deepest pole is explicitly rank one, square-zero, and invisible to both endpoints before lower-channel mixing. For \(p=2^k+1\), the first residue is the full Frobenius operator (9), with a known nonzero image and a known kernel vector.

Neither residue gives a nonzero endpoint cofactor. The required next result is a valuation or lifting theorem for the actual numerator in (1), equivalently control of the inverse pairings in (8) or the singular lifting of (9). The separate odd-prime \(p\) analysis belongs to the parent branch and is not duplicated here. No nonzero \(\gamma_{p-1}\), full determinant theorem, or RC conclusion is claimed. No finite-\(p\) enumeration, numerical rank, result-record edit, or repository commit is made.
