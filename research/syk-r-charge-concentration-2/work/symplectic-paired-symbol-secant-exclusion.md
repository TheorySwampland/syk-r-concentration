# Paired-symbol secant exclusion

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform exclusion of the symplectic orbit of the complete paired-symbol algebra, and of exponentially many of its secant summands, from the generic full Schur radical. This supplies a global structured-family filter for the remaining commutator-plane incidence. It does not classify the complete low-rank commutator locus.

The unit entry was reread in full. No exterior instance, enumeration, numerical rank calculation, or repeated review is used.

## Actual symbol family

Put

\[
p=2m+1,\qquad \dim H=6m+4=2h,\qquad h=3m+2,
\]

\[
Y=\Lambda^{2m}H,\qquad a_0=\omega^m,
\qquad V=Y/\mathbb C a_0.
\]

For the actual coefficient \(\beta\in\Lambda^pH\), let \(S_\beta\) be the full Schur form. The line \(\mathbb C a_0\) is always in its radical. Choose a Darboux decomposition

\[
H=\bigoplus_{i=1}^{h}\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\qquad \omega=\sum_i z_i.
\]

The complete degree-\(2m\) paired-symbol space is

\[
D_m=\operatorname{span}\{z_{i_1}\cdots z_{i_m}:i_1<\cdots<i_m\},
\qquad \dim D_m=d_m=\binom hm.
\]

It contains \(a_0\). Let \(\mathcal Z_m\subset\mathbb P(V)\) be the closure of the union of all \(\operatorname{Sp}(H)\)-translates of \(\mathbb P(D_m/\mathbb C a_0)\). This definition includes every symplectic choice of paired planes, and retains every coefficient of the paired algebra.

The diagonal torus of dimension \(h\) fixes \(D_m\) pointwise. Consequently

\[
\dim\mathcal Z_m
\le (\dim\operatorname{Sp}(H)-h)+(d_m-2)
=2h^2+d_m-2.
\]

Set

\[
M_m=2h^2+d_m-1.
\tag{1}
\]

The projective secant variety \(\sigma_k(\mathcal Z_m)\), with its usual closure convention, has

\[
\boxed{\dim\sigma_k(\mathcal Z_m)\le kM_m-1.}
\tag{2}
\]

Thus this family includes limits of sums of \(k\) paired symbols whose Darboux decompositions may differ. It is not restricted to one common commuting algebra.

## Uniform coefficient incidence

For \(1\le s<m\), retain the actual higher-test constants

\[
Y_s=\omega^{m-s}\Lambda^{2s}H,
\qquad T_s=\binom{6m+4}{2s}-1,
\]

\[
R_s=\binom{2(m-s)}{m-s+1}
\left[\binom{2m+4}{m-s}-\binom{2m+4}{m-s-2}\right].
\]

The [higher-test theorem](symplectic-higher-test-commutator-height.md) gives the following two conclusions whenever \(R_s\ge T_s\) and \(\dim Y>4\dim Y_s\):

* for generic actual \(\beta\), \(\ker S_\beta\cap Y_s=\mathbb C a_0\);
* for every fixed \(a\notin Y_s\), the coefficient condition \(a\in\ker S_\beta\) has codimension at least \(T_s\).

Both assertions use the complete actual scalar equations. In the second assertion, the selected higher-test quadrics form a regular sequence; no independent coefficient copy is introduced.

It follows that, for any fixed projective symbol variety \(\mathcal Z\subset\mathbb P(V)\) of dimension less than \(T_s\),

\[
\mathbb P(\ker S_\beta/\mathbb C a_0)\cap\mathcal Z=\varnothing
\tag{3}
\]

for generic \(\beta\). Indeed, the part of \(\mathcal Z\) inside \(\mathbb P(Y_s/\mathbb C a_0)\) is already excluded by the first assertion. Over the remaining part, the scalar incidence has dimension at most \(\dim X+\dim\mathcal Z-T_s<\dim X\), where \(X=\Lambda^pH\). Its projection is therefore not dense.

Combining (2) and (3) proves the exact conditional threshold

\[
\boxed{
kM_m\le T_s
\quad\Longrightarrow\quad
\mathbb P(\ker S_\beta/\mathbb C a_0)
\cap\sigma_k(\mathcal Z_m)=\varnothing
}
\tag{4}
\]

on a nonempty coefficient open, under the two higher-test hypotheses above. The closed secant includes all limits, so (4) is a border-complexity exclusion.

## Exponentially growing secant order

Take \(s=\lfloor m/3\rfloor\). Stirling's formula, uniformly under the bounded changes caused by the floor and the constant degree shifts, gives

\[
\lim_{m\to\infty}\frac1m\log R_s=\log 9,
\]

\[
\lim_{m\to\infty}\frac1m\log T_s
=6H(1/9)
=\log\frac{3^{12}}{2^{16}},
\tag{5}
\]

where \(H(x)=-x\log x-(1-x)\log(1-x)\). The primitive subtraction in \(R_s\) changes its binomial coefficient by a factor bounded away from zero and therefore does not change its exponential rate.

Since \(9>3^{12}/2^{16}\), the inequality \(R_s\ge T_s\) holds for all sufficiently large \(m\). Also

\[
\lim_{m\to\infty}\frac1m\log\dim Y
=6H(1/3)=\log\frac{3^6}{2^4},
\]

which is strictly greater than the rate in (5). Hence \(\dim Y>4\dim Y_s\) eventually as well.

Finally,

\[
\lim_{m\to\infty}\frac1m\log M_m
=3H(1/3)=\log\frac{27}{4}.
\]

Thus

\[
\boxed{
\lim_{m\to\infty}\frac1m\log\frac{T_{\lfloor m/3\rfloor}}{M_m}
=\log\frac{3^9}{2^{14}}.
}
\tag{6}
\]

For every fixed

\[
1<\lambda<\frac{3^9}{2^{14}},
\]

equation (4) therefore applies to \(k=\lfloor\lambda^m\rfloor\) for all sufficiently large \(m\). In particular, one may take \(\lambda=6/5\), since

\[
5\cdot3^9=98415>98304=6\cdot2^{14}.
\]

Consequently, for all sufficiently large odd \(p=2m+1\), a generic actual full Schur radical contains no nonforced symbol whose quotient class is a limit of sums of at most \(\lfloor(6/5)^m\rfloor\) symplectically paired symbols.

## Consequence for the plane stratum

Every generic radical plane must avoid \(\sigma_k(\mathcal Z_m)\) at the thresholds above. Thus a commutator-plane stratum whose planes all contain one such quotient symbol can be removed before applying the [coupled incidence criterion](symplectic-coupled-commutator-incidence.md).

This supplies an explicit global family exclusion, including secants with unrelated paired decompositions. It does not prove that every low-commutator-rank plane meets this family. The missing step is still a structural or dimension bound on the remaining high-complexity commutator strata; no bound on the total generic radical dimension follows from (4) alone.
