# Central even square

Date: 2026-10-28. Status: the uniform square-injection theorem for odd $q\ge7$ below has a complete algebraic proof; independent review remains pending. The case $q=5$ is not claimed. No full RC conclusion is drawn.

The unit [entry](../ENTRY.md) was reread during this continuation. This note retains the actual quadratic multiplier $\beta^2$ required by the odd-dimensional residual. It uses no finite $(q,N)$ rank computation. The preceding [two-form injection](central-even-injection.md) is unchanged.

## Theorem

Let $q\ge7$ be odd, $\dim W=2q+3$, and fix any maximal-rank $\beta\in\Lambda^2W$. For generic full coefficients $\eta\in\Lambda^qW$,

$$
\boxed{\beta^2\wedge-:
H_\eta^{q-1}(W)\longrightarrow H_\eta^{q+3}(W)
\text{ is injective}.}
\tag{1}
$$

The stronger property proved is

$$
\boxed{
\{b\in\Lambda^3W:\eta b\in\beta^2\Lambda^{q-1}W\}=0.}
\tag{2}
$$

Unlike the previous two-form preimage theorem, there is no scalar source relation: $\beta^2$ has degree four, while $b$ has degree three.

## Actual quotient

Put $n=q+1\ge8$, write $W=\mathbb Cz\oplus Z$ with $\dim Z=2n$, and take $\beta=\omega$ symplectic on $Z$. Let $L=\omega\wedge-$, let $\Lambda$ be symplectic contraction, and let $P^jZ=\ker\Lambda$ in degree $j\le n$. Symplectic Lefschetz decomposition gives

$$
\Lambda^{q+3}W/(\omega^2\Lambda^{q-1}W)
\cong z\wedge L P^{n-1}Z.
\tag{3}
$$

Indeed, $L^2:\Lambda^{n-2}Z\to\Lambda^{n+2}Z$ is an isomorphism, while the quotient of $\Lambda^{n+1}Z$ by $L^2\Lambda^{n-3}Z$ is $LP^{n-1}Z$.

The quotient, after removing $zL$, is represented by

$$
Q=\pi_{n-1}\Lambda:\Lambda^{n+1}Z\longrightarrow P^{n-1}Z,
\tag{4}
$$

where $\pi_{n-1}$ is primitive projection. Since $\Lambda Lu=u$ for $u\in P^{n-1}Z$, this is the specified quotient map.

Write $\eta=\eta_0+z\eta_1$, with $\eta_0\in\Lambda^{n-1}Z$ and $\eta_1\in\Lambda^{n-2}Z$. Then the map in (2), on $b=a_3+za_2$, is exactly

$$
F_\eta:\Lambda^3Z\oplus\Lambda^2Z\longrightarrow P^{n-1}Z,
\qquad
F_\eta(a_3,a_2)=Q(\eta_1a_3-\eta_0a_2).
\tag{5}
$$

The sign uses the odd exterior degree of $\eta_0$. No independent replacement of its coefficient tensors is made.

## Extraction lemma

Fix an isotropic $r$-plane $E=\langle e_1,\ldots,e_r\rangle$, with dual isotropic plane $F=\langle f_1,\ldots,f_r\rangle$, and write

$$
Z=(E\oplus F)\oplus X,\qquad
\dim X=2m,\qquad m=n-r.
$$

For $r=2,3$, extraction of the $e_1\cdots e_r$ coefficient gives

$$
\boxed{
\iota_{e_r^*}\cdots\iota_{e_1^*}
\bigl(LP^{n-1}Z\bigr)
=
\ker\bigl(\Lambda_X^2:
\Lambda^{m+1}(F\oplus X)\to
\Lambda^{m-3}(F\oplus X)\bigr).}
\tag{6}
$$

The inclusion from left to right follows from $\Lambda^2(LP^{n-1}Z)=0$: the coefficient of $e_1\cdots e_r$ in that equation is $\Lambda_X^2$ applied to the extracted coefficient.

For the converse, decompose a vector on the right into terms

$$
f_I L_X^j\gamma,\qquad
h=|I|,\qquad j=0\text{ or }1,\qquad
\gamma\in P^{m+1-h-2j}X.
\tag{7}
$$

Terms with impossible degrees are omitted. For $j=0$, necessarily $h\ge1$. Put
$v=e_{I^c}$ in the symplectic space $E\oplus F$. Its Lefschetz string has length $h$, while the string of $\gamma$ has length $h+2j-1$. Set $t=h+j-1$. There is a primitive vector of total degree $n-1$ of the form

$$
u=\sum_{a=0}^t c_a L_{E\oplus F}^a v\,L_X^{t-a}\gamma.
\tag{8}
$$

For completeness, set $c_0=1$ and determine successive coefficients from

$$
c_{a+1}(a+1)(h-a)
+c_a(t-a)(h+2j-1-(t-a)+1)=0.
\tag{9}
$$

All relevant coefficients are nonzero, and (9) is precisely $\Lambda u=0$.

Extraction from $Lu$ can be nonzero only at the power $L_{E\oplus F}^h v$: fewer powers omit an $e_i$, and higher powers vanish. Moreover,
$L_{E\oplus F}^h v$ is a nonzero scalar times $e_1\cdots e_r f_I$.
If $j=0$, the relevant coefficient is $c_{h-1}\ne0$. If $j=1$ and $h>0$, it is
$c_{h-1}+c_h=-c_{h-1}/h\ne0$, by (9). For $j=1,h=0$, it is $c_0=1$. Thus extraction of $Lu$ is a nonzero scalar multiple of the prescribed term (7). This proves (6).

Contraction $\Lambda_X^2$ in (6) is surjective. On the component with $h$ factors from $F$, this is the Lefschetz surjection from exterior degree $m+1-h$ to $m-3-h$ on $X$. Consequently the rank in (6) is

$$
\boxed{
R_r(n)=\binom{2n-r}{n+1-r}
-\binom{2n-r}{n-3-r}.}
\tag{10}
$$

## Every highest source component

For a fixed nonzero $b=(a_3,a_2)$, evaluation of (5) is a linear map from
$\Lambda^{n-1}Z\oplus\Lambda^{n-2}Z$ to $P^{n-1}Z$.

Under the symplectic group and the torus scaling $z$, its source parameter space is the multiplicity-free sum

$$
\Lambda^3W
=
P^3Z\oplus LZ\oplus zP^2Z\oplus z\mathbb C\omega.
\tag{11}
$$

Every nonempty closed rank-drop locus in its projectivization contains a Borel-fixed line. The four summands in (11) have distinct highest weights, including their $z$ weights, so these fixed lines are exactly their four highest lines. Thus it suffices to find the evaluation rank at each.

* At $a_3=e_1e_2e_3$, the adjoint is extraction of three $e$ indices from $LP^{n-1}Z$. By (10), its rank is
  \[
  R_3(n)=\binom{2n-3}{n-2}-\binom{2n-3}{n-6}.
  \]

* At $a_3=Le_1$, the identity $Q(Lx)=\pi_{n-1}x$ reduces the map to primitive multiplication by a vector. Its rank is
  \[
  V_n=\binom{2n-1}{n-2}-\binom{2n-1}{n-4}.
  \]
  To see this directly, split $Z=\langle e_1,f_1\rangle\oplus X$ and write an extracted vector as $y=y_0+f_1y_1\in\ker\Lambda_X$ in degree $n-2$. The vector $e_1y-\tfrac12L_Xy_1$ is primitive of degree $n-1$ and extracts to $y$, because $X$ has symplectic rank $n-1$ and $y_1$ has degree $n-3$. Surjectivity of $\Lambda_X$ on the extracted space gives the displayed dimension.

* At $a_2=e_1e_2$, the adjoint extracts two $e$ indices from $LP^{n-1}Z$. Its rank is
  \[
  R_2(n)=\binom{2n-2}{n-1}-\binom{2n-2}{n-5}.
  \]

* At $a_2=\omega$, the map is primitive projection from $\Lambda^{n-1}Z$, with rank $\dim P^{n-1}Z$.

The first rank is the minimum. Pascal's identity gives

$$
R_2(n)-R_3(n)
=\binom{2n-3}{n-1}-\binom{2n-3}{n-5}>0,
$$

and

$$
V_n-R_3(n)
=2\left[\binom{2n-3}{n-3}-\binom{2n-3}{n-5}\right]>0.
$$

The full target dimension is at least $V_n$. Therefore every nonzero source vector in (5) has coefficient-evaluation rank at least $R_3(n)$, including arbitrary mixtures of the four summands.

## Uniform incidence inequality

For every $n\ge8$,

$$
\boxed{R_3(n)>\binom{2n+1}{3}-1.}
\tag{12}
$$

One direct proof starts with the symbolic arithmetic
$R_3(8)=1638>679=\binom{17}{3}-1$.
The closed formula in (10) gives

$$
\frac{R_3(n+1)}{R_3(n)}
=
\frac{2n(2n-1)(n^2+5)}
{(n-1)(n+4)(n^2-2n+6)}>3
\qquad(n\ge5).
$$

After clearing the denominator, the difference from three is

$$
n^4-5n^3+32n^2-88n+72
=n^3(n-5)+8(4n^2-11n+9)>0.
$$

On the other hand,
$\binom{2n+3}{3}-1<3[\binom{2n+1}{3}-1]$ for $n\ge3$.
Induction proves (12). These calculations establish a uniform dimension inequality, not a physical rank instance.

Let $E_\eta=\Lambda^{n-1}Z\oplus\Lambda^{n-2}Z$ and consider

$$
\mathcal I=
\{(\eta,[b])\in E_\eta\times\mathbb P(\Lambda^3W):
F_\eta(b)=0\}.
$$

Every fiber over $[b]$ has codimension at least $R_3(n)$ in $E_\eta$. By (12),

$$
\dim\mathcal I\le
\dim E_\eta-R_3(n)+\binom{2n+1}{3}-1
<\dim E_\eta.
$$

Projection to $E_\eta$ is closed because the second factor is projective. Its complement is therefore a nonempty Zariski-open subset where $F_\eta$ is injective. This proves (2) for every odd $q\ge7$.

## Actual cohomology and universal promotion

Ambient multiplication by $\omega^2$ is injective on $\Lambda^{q-1}W$: on $\Lambda^{n-2}Z$ it is the middle Lefschetz isomorphism, and on $z\Lambda^{n-3}Z$ it is in the injective Lefschetz range.

If an actual degree-$(q-1)$ cycle $\alpha$ has zero image under the cohomological square map, then $\omega^2\alpha=\eta b$ for some $b\in\Lambda^3W$. Property (2) forces $b=0$, and ambient injection forces $\alpha=0$. This proves (1). The colon property is sufficient; no converse from cohomological injection alone is assumed.

There is also an all-coefficient-degree consequence. With
$S_\eta=\operatorname{Sym}((\Lambda^qW)^*)$ and
$P_\beta=\operatorname{Sym}((\Lambda^2W)^*)$,
the actual universal map satisfies

$$
\boxed{
\mathcal B^2:
P_\beta\otimes\mathcal H_\eta^{q-1}
\longrightarrow
P_\beta\otimes\mathcal H_\eta^{q+3}
\text{ is injective for odd }q\ge7.}
\tag{13}
$$

The source $\mathcal H_\eta^{q-1}$ is torsion-free over $S_\eta$, since there is no incoming differential and it embeds in a free module. After localizing to $\operatorname{Frac}S_\eta$, the one fixed multiplier from (1) witnesses full column rank of the universal square map. Its polynomial kernel over $P_\beta$ is therefore zero there, and source torsionfreeness removes any kernel before localization. This retains arbitrary polynomial dependence on both coefficient families.

## Remaining range

For $q=5$, so $n=6$, the exact minimum evaluation rank is $R_3(6)=125$, while $\dim\mathbb P(\Lambda^3W)=285$. Thus the uniform minimum-rank incidence estimate does not decide that case. It does not imply failure of the square map. A proof at $q=5$ would need a sharper dimension bound for the actual low-rank strata of (5), or a different uniform mechanism; no finite rank certificate is supplied here.

The theorem establishes the genuine quadratic return on $H_\eta^{q-1}$ for every odd $q\ge7$. It does not remove the entire odd-dimensional matrix residual or prove first-wall RC.
