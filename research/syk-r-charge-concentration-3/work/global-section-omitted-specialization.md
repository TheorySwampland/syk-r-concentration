# A uniform bad-pair obstruction for one symplectic omitted slot

Date: 2026-10-28. Status: the actual rank and bad-pair obstruction below are proved for the stated all-parameter range. They rule out a coefficient-plane descent strategy for the displayed omitted tuple. They do not disprove injectivity of its full leading-symbol system, and no omitted tuple with injective leading symbol is constructed here.

The unit [entry](../ENTRY.md) was reread in full. This is a new exploration note; the preceding global-section notes were not modified. The calculation concerns symbolic exterior dimensions for the full parameter range, without finite $(q,N)$ enumeration or a numerical rank certificate.

## Actual specialization

Put $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, $\omega=L_W$, and $D=\omega^s$. Retain the actual source and base quotient

$$
P=(E_p/\mathbb C D)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
\qquad
T=(E/(D))_{2p},
\qquad
\overline T=T/CZ,
$$

where

$$
Z=E_{p-1}\oplus E_{p-2}^{\oplus2}\oplus E_{p-3}
$$

and the actual base map $C:Z\to T$ is injective. No generic-subspace replacement for $CZ$ is used.

Fix $0\ne t\in W$ and take the actual omitted tuple

$$
\tau_a=\omega^{s-1}t,
\qquad \tau_b=\tau_c=\tau_d=0.
\tag{1}
$$

The coefficient direction supplied by $v\in W$ has only its critical slot nonzero:

$$
c_v=v\tau=(\omega^{s-1}vt,0,0,0).
\tag{2}
$$

This specialization retains the full actual source in every map. In particular, its corrected source lift is still permitted to have all four source components.

## Exact raw coefficient rank

**Proposition.** If $v,t$ are independent, the raw map $F_{c_v}:P\to T$ has rank

$$
\boxed{
R_p=\binom{N-2}{p}-\binom{N-2}{p-2}
=\frac{p+2}{3p+2}\binom{3p+2}{p}.
}
\tag{3}
$$

Consequently its rank after the same actual base quotient is at most $R_p$.

**Proof.** Lefschetz decomposition identifies

$$
T=\omega^{s-1}P^{p+2}_{\omega}W.
$$

The map $\omega^{s-1}:E_{p+2}\to T$ has kernel $\omega E_p$: the primitive component of degree $p+2$ reaches its top nonzero string position, and every component already divisible by $\omega$ becomes divisible by $D$. Thus (3) is the rank of multiplication by $vt$ from degree $p$ to degree $p+2$ in $E/(\omega)$.

The required intersection is exact:

$$
vtE_p\cap\omega E_p=\omega(vtE_{p-2}).
\tag{4}
$$

Indeed, if $vt a=\omega b$ with $b\in E_p$, wedging first with $v$ and then with $t$ gives $\omega(vb)=\omega(tb)=0$. The Lefschetz map $\omega:E_{p+1}\to E_{p+3}$ is injective, because $p+1\le N/2-1$ for $p\ge4$. Therefore $vb=tb=0$, so $b=vt h$ for some $h\in E_{p-2}$. This proves (4); its reverse containment is immediate.

The raw space $vtE_p$ has dimension $\binom{N-2}{p}$. Multiplication by $\omega$ is injective on degree $p$, so the right side of (4) has dimension $\binom{N-2}{p-2}$. This gives the first equality of (3). The second follows by taking the ratios to $d=\binom{3p+2}{p}$:

$$
\frac{R_p}{d}
=\frac{(2p+2)(2p+1)-p(p-1)}{(3p+2)(3p+1)}
=\frac{p+2}{3p+2}.
$$

The proof did not assume that the two-vector plane was symplectic or isotropic. $\square$

## Every other layer has a common kernel

Write

$$
d=\binom{3p+2}{p},\quad
u=\binom{3p+2}{p-1},\quad
v_0=\binom{3p+2}{p-2},\quad
w=\binom{3p+2}{p-3}.
$$

The actual dimensions are

$$
\dim P=d-1+2u+v_0,
\qquad \dim Z=u+2v_0+w,
\qquad \dim T=\frac{3p}{p+2}d.
\tag{5}
$$

Because the base is injective, $\dim\overline T=\dim T-\dim Z$. Direct simplification of (3)--(5) gives the exact identity

$$
\boxed{
\dim P-\dim\overline T-R_p
=d\,
\frac{p(p-1)(p^2-21p-34)}
{2(p+2)(2p+3)(2p+5)(3p+2)}-1.
}
\tag{6}
$$

The right side is positive for every even $p\ge24$. A uniform estimate suffices: for $p\ge24$ one has $p^2-21p-34\ge p$, $p-1\ge p/2$, and the denominator of the displayed fraction is at most $144p^4$. The fraction is therefore at least $1/(288p)$. Also

$$
d\ge\binom{3p+2}{3}>\frac92p^3,
$$

so the product of $d$ and the fraction is greater than $p^2/64\ge9$. Thus (6) is strictly positive throughout the claimed range.

**Theorem.** For every $s\ge12$, every injective actual base $C$, every nonzero direction $c_v$ in (2), and every actual coefficient layer $a\in\mathcal A$,

$$
\boxed{
\ker\left[P\longrightarrow\overline T^2,
\quad u\longmapsto(\overline F_a u,\overline F_{c_v}u)\right]\ne0.
}
\tag{7}
$$

More precisely, its kernel dimension is at least the positive integer in (6).

**Proof.** The rank of the paired map is at most $\dim\overline T+\operatorname{rank}\overline F_{c_v}\le\dim\overline T+R_p$. Apply rank-nullity and (6). $\square$

This is independent of the choice of the other layer. In particular, choosing $a$ generically cannot remove this common kernel. Quotienting by the actual base can only decrease the rank of $F_{c_v}$, and the dimension of the quotient in (5) uses exactly the injectivity hypothesis already imposed on that base.

## Consequence for the partial coefficient space

For the omitted tuple (1), the partial universal-syzygy space from [global-section-second-obstruction.md](global-section-second-obstruction.md) is

$$
\mathcal H_\tau=\operatorname{span}\{a,b\}
+\{c_v:v\in W\}.
$$

If $a,b$ are the fixed generic layers and $c_v\ne0$, the coefficient plane $\mathbb P\operatorname{span}(a,b,c_v)$ contains a bad common-column pencil through $c_v$ and every other point. Hence no such plane has the every-line common-column property used in [global-section-pencil-bundle.md](global-section-pencil-bundle.md). The failure is forced for all $s\ge12$, not an exceptional choice of generic line data.

The [highest-primitive source injection](global-section-top-primitive.md) remains valid and useful: the new common kernels in (7) need not lie in the lower primitive source it excludes. Thus there is no contradiction between the two results.

The full leading-symbol equations also retain their mixed transfer equations and the actual Cartan boundary. Statement (7) does not produce a solution of those equations. It rules out importing the earlier good-plane argument into this particular structured omitted family. A further attempt should activate additional omitted slots or use a different critical omitted form, and must check the corrected paired lift rather than only a nonzero raw coefficient response.
