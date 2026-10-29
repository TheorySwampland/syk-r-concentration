# An arithmetic nonvanishing theorem for the first boundary block

Date: 2026-10-28. Status: the congruence and integral invertibility below are proved; independent review pending. This resolves the first uncovered constant block for two infinite auxiliary-parameter families. It does not establish the full projected-power determinant.

## Exact scalar and integral lattice

Put \(n=p-1\), and work in the degree-\(p\) part of the integral symmetric-function ring \(\Lambda_{\mathbb Z}\). Write

\[
E_r=e_r[2X],\qquad q_r=h_r[2X],\qquad
d_r=h_r^\perp=[x^r](\,\cdot\,)[X+x],
\]

and retain the actual truncated operator

\[
T_{p-1}=\sum_{r=0}^{p-1}
\binom{2p-2}{r}^{-1}M_{E_r}d_r.
\tag{1}
\]

The input and output are exactly

\[
F_{p-1}=T_{p-1}^{-1}e_p,\qquad
\gamma_{p-1}=\operatorname{ev}_1(F_{p-1}).
\tag{2}
\]

Thus \(\operatorname{ev}_1\) is one-letter evaluation, not an adjustable functional. In the elementary basis it selects the coefficient of \(e_1^p\).

The reduction of the first uncovered constant block to \(\gamma_{p-1}\ne0\), including the source hyperplane and finite target quotient, is inherited from [gaudin-gamma-functional.md](gaudin-gamma-functional.md) and [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md). The arithmetic setup and the first observation of the unit-coefficient reduction are in [gaudin-gamma-arithmetic.md](gaudin-gamma-arithmetic.md). This note supplies the missing inverse and endpoint calculation.

## Statement

**Theorem.** Suppose that

\[
2p-1=\ell^a,\qquad \ell\text{ an odd prime},
\tag{3}
\]

and put

\[
J=\max\{j\ge0:j(j+1)\le p\}.
\]

Assume \(J+1<\ell\) and \(\ell\nmid p+1\). Then both \(T_{p-1}\) and its inverse preserve \(\Lambda_{\mathbb Z_{(\ell)},p}\), and

\[
\boxed{
\gamma_{p-1}\equiv
(-1)^{p+1}\frac{2}{p+1}\pmod\ell.
}
\tag{4}
\]

In particular, \(\gamma_{p-1}\ne0\) over \(\mathbb Q\), and the actual first uncovered constant block is invertible.

The hypotheses hold for each of the following infinite families:

* \(2p-1=\ell\), with \(\ell\ge5\) prime.
* \(2p-1=\ell^2\), with \(\ell\ge5\) prime.

In the second family \(p\equiv1\pmod4\), and (4) becomes \(\gamma_{p-1}\equiv4/3\pmod\ell\).

These are symbolic families. No finite-parameter matrices, examples, or rank enumeration enter the proof.

## The completed zero mode and the retained boundary

Define the integral operators on \(\Lambda_{\mathbb Z,p}\)

\[
D_0=\sum_{r=0}^{p}(-1)^rM_{E_r}d_r,
\qquad
V_0=\sum_{r=0}^{p}(-1)^rM_{q_r}e_r^\perp.
\tag{5}
\]

Both are integral in a Schur, elementary, or monomial basis.

If (3) holds, then over \(\mathbb F_\ell\),

\[
(1+x)^{\ell^a-1}
=\frac{1+x^{\ell^a}}{1+x}
=\sum_{r=0}^{\ell^a-1}(-x)^r.
\]

Therefore every binomial denominator in (1) is an \(\ell\)-adic unit and

\[
\binom{2p-2}{r}^{-1}\equiv(-1)^r\pmod\ell.
\]

Since \(d_pF=F[1]\) on degree \(p\), the exact reduction is

\[
\boxed{
\overline T_{p-1}=D_0-u\,v,\qquad
u=(-1)^pE_p,\qquad v=\operatorname{ev}_1.
}
\tag{6}
\]

All operators on the right of (6) are subsequently reduced modulo \(\ell\). The rank-one term is the omitted \(r=p\) channel. It is indispensable.

## Integral invertibility of the zero mode

We give the normalization and the finite-dimensional argument explicitly.

Let

\[
\mathcal F=\bigoplus_{k\in2\mathbb Z+1}\Lambda_{\mathbb Q}\,|k\rangle,
\]

with charge operator \(H|k\rangle=k|k\rangle\), and define

\[
\begin{aligned}
D(z)
&=\exp\!\left(-2\sum_{m\ge1}\frac{p_mz^m}{m}\right)
  \exp\!\left(\sum_{m\ge1}z^{-m}\partial_{p_m}\right),\\
V(z)
&=\exp\!\left(2\sum_{m\ge1}\frac{p_mz^m}{m}\right)
  \exp\!\left(-\sum_{m\ge1}z^{-m}\partial_{p_m}\right).
\end{aligned}
\tag{7}
\]

The charge-changing zero modes are

\[
\begin{aligned}
F(G|k\rangle)&=[z^{k-1}]D(z)G\,|k-2\rangle,\\
E(G|k\rangle)&=[z^{-k-1}]V(z)G\,|k+2\rangle.
\end{aligned}
\tag{8}
\]

In particular, \(F\) from charge \(1\) to charge \(-1\) is exactly \(D_0\), and \(E\) back from charge \(-1\) to charge \(1\) is exactly \(V_0\).

These are the rank-one lattice zero modes in the Frenkel–Kac construction. For the primary construction and its commutator formula, see I. B. Frenkel, [Representations of Kac-Moody Algebras and Dual Resonance Models](https://cpb-us-w2.wpmucdn.com/campuspress.yale.edu/dist/2/3739/files/2021/06/frenkel_representations_kac_moody.pdf), §2.1, equations (2.2)–(2.5) and Theorem 2.2. The following direct calculation fixes the precise sign and grading used here.

Let \(S_\pm|k\rangle=|k\pm2\rangle\), and form the fields

\[
X_+(z)=S_+z^HV(z),\qquad
X_-(w)=S_-w^{-H}D(w).
\]

On charge \(k\), the two ordered products are the two Laurent expansions of

\[
\frac{z^kw^{-k}}{(z-w)^2}
\exp\!\left(2\sum_{m\ge1}\frac{p_m(z^m-w^m)}m\right)
\exp\!\left(\sum_{m\ge1}(w^{-m}-z^{-m})\partial_{p_m}\right).
\tag{9}
\]

The difference of expansions has double residue equal to the residue in \(w\) of the \(z\)-derivative of its regular numerator at \(z=w\). That derivative is

\[
\frac{k}{w}
+2\sum_{m\ge1}p_mw^{m-1}
+\sum_{m\ge1}m\,w^{-m-1}\partial_{p_m}.
\]

Its residue is \(k\). Consequently

\[
[E,F]=H,\qquad [H,E]=2E,\qquad [H,F]=-2F.
\tag{10}
\]

Assign \(G|k\rangle\), for homogeneous \(G\), the energy

\[
\mathcal E(G|k\rangle)=\deg G+\frac{k^2}{4}.
\tag{11}
\]

Equations (7)–(8) show directly that \(E\) and \(F\) preserve energy. The energy-\(p+1/4\) space is finite dimensional: the possible odd charges satisfy \(k^2\le4p+1\), and each charge has a finite homogeneous symmetric-function component.

By finite-dimensional \(\mathfrak{sl}_2\) theory, this energy space is a direct sum of irreducible modules. Every summand that contributes to charge \(1\) has odd highest weight \(2j+1\). Nonnegative oscillator degree at that highest charge gives

\[
j(j+1)\le p.
\]

On its weight-\(1\) line, \(EF\) acts by \((j+1)^2\). Since the charge-\(1\) component is \(\Lambda_{\mathbb Q,p}\), it follows that

\[
\boxed{
\prod_{j=0}^{J}
\left(V_0D_0-(j+1)^2I\right)=0.
}
\tag{12}
\]

This is an integral matrix identity: \(V_0D_0\) is integral, the displayed polynomial is monic integral, and the identity has been proved over \(\mathbb Q\).

Under \(J+1<\ell\), the constant term of the polynomial in (12) is an \(\ell\)-adic unit. Writing that polynomial as \(b_0+t\,b_1(t)\) gives the explicit local inverse

\[
(V_0D_0)^{-1}=-b_0^{-1}b_1(V_0D_0).
\]

Thus \(V_0D_0\), and hence the square matrix \(D_0\), is invertible over \(\mathbb Z_{(\ell)}\). This argument proves the needed integral statement; characteristic-zero invertibility alone would not suffice.

## Three exact vectors determine the endpoint

The following identities hold over \(\mathbb Z\) for every \(p>0\):

\[
\boxed{
D_0h_p=(-1)^pe_p,\qquad
D_0q_p=-2p_p,\qquad
D_0p_p=p_p+(-1)^pE_p.
}
\tag{13}
\]

For the first identity, \(d_rh_p=h_{p-r}\), and the generating function is \(E(-t)^2H(t)=E(-t)\), where \(E(t)=\sum e_rt^r\) and \(H(t)=\sum h_rt^r\).

For the second, \(d_rq_p=(r+1)q_{p-r}\). Thus the relevant generating function is

\[
\left(t\frac d{dt}+1\right)E(-t)^2\,H(t)^2
=1-2t\frac{H'(t)}{H(t)}
=1-2\sum_{m\ge1}p_mt^m.
\]

The third identity follows because \(d_rp_p=0\) unless \(r=0,p\).

Using the integral inverse just proved, (13) gives

\[
D_0^{-1}e_p=(-1)^ph_p,\qquad
D_0^{-1}p_p=-\frac12q_p,\qquad
D_0^{-1}u=p_p+\frac12q_p.
\tag{14}
\]

The actual evaluation vector satisfies

\[
h_p[1]=1,\qquad p_p[1]=1,\qquad q_p[1]=p+1.
\]

Therefore

\[
vD_0^{-1}e_p=(-1)^p,\qquad
1-vD_0^{-1}u=-\frac{p+1}{2}.
\tag{15}
\]

The second quantity is an \(\ell\)-adic unit under the theorem's hypothesis.

## The cofactor congruence

The determinant lemma applied to (6) and (15) proves that \(\overline T_{p-1}\) is invertible. Since \(T_{p-1}\) is integral over \(\mathbb Z_{(\ell)}\), its determinant is an \(\ell\)-adic unit, so its inverse is integral there as well.

Sherman–Morrison with the exact retained boundary gives

\[
v(D_0-uv)^{-1}e_p
=\frac{vD_0^{-1}e_p}{1-vD_0^{-1}u}
=(-1)^{p+1}\frac2{p+1}.
\tag{16}
\]

Reducing (2) proves (4). Equivalently, in any integral basis, both the actual determinant and its endpoint cofactor are \(\ell\)-adic units; (16) is their nonzero quotient. This is an integer-prime valuation statement, unrelated to collision-divisor valuations in parameter space.

For \(a=1\), \(J+1<\ell\) and \(\ell\nmid p+1\) hold when \(\ell\ge5\). For \(a=2\),

\[
p=\frac{\ell^2+1}{2}<\ell(\ell-1)
\]

for every \(\ell\ge3\). Hence \(J\le\ell-2\). Also \(p+1\equiv3/2\pmod\ell\), which is nonzero for \(\ell\ge5\). This proves both families in the statement.

## Scope and remaining question

The result decides the exact first missing boundary scalar on the two stated families. It uses the full actual reciprocal-binomial operator and its actual one-letter evaluation. The full determinant still requires every constant block to be nondegenerate, and no claim about those other blocks follows.

For a general \(p\), the binomial reduction need not be a single completed zero mode minus one endpoint. Even for \(2p-1=\ell^a\) with \(a\ge3\), the zero-mode inverse need not be integral at \(\ell\), because the allowed \(\mathfrak{sl}_2\) eigenvalues can contain \(\ell\). Those cases require further arithmetic information about the same cofactor.
