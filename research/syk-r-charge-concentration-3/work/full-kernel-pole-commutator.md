# The actual Gaudin commutator and the simple-pole row

Date: 2026-10-28. Status: the exact full commutator, its polynomial pair reduction, and the regular-source pole obstruction below are proved; independent review is pending. No meromorphic preimage of every requested row under the actual multiplier is constructed.

The unit [entry](../ENTRY.md) was reread in full. The existing [Vandermonde-gauge calculation](gaudin-vandermonde-gauge.md) and [fixed-weight Gaudin closure calculation](gaudin-normal-closure.md) are treated as setup. The antisymmetric projected coefficient is the inherited identity in [gaudin-dunkl-closure.md](gaudin-dunkl-closure.md#antisymmetric-pair-projection). This note concerns the literal fixed-weight commutator and does not assume a flat transport of its image. No finite instance, numerical rank, proof audit, result-record edit, or commit is used.

## Operator and projection convention

Let $p\ge2$, $N=3p-1$, and

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i f_i,
\qquad W=(T_N)_{p-1},\qquad V=P_p=\ker(f|(T_N)_p).
\tag{1}
$$

The Boolean coefficient pairing makes the monomials orthonormal. The map $\star z_I=z_{I^c}$ is complementation, and $\pi_p$ is the coefficient-orthogonal projection onto $P_p$. At distinct weights $a_i$, set

$$
W_a=\sum_i a_i z_i,\qquad
h(a)=\pi_pW_a^p,\qquad
A_a(\beta)=\pi_p\star(h(a)\beta).
\tag{2}
$$

For a site $j$, use the fixed-weight permutation-normalized Gaudin operator

$$
G_j=\sum_{i\ne j}\frac{\sigma_{ij}}{a_j-a_i},
\qquad
c_j=\sum_{i\ne j}\frac1{a_j-a_i}.
\tag{3}
$$

Here $\sigma_{ij}$ exchanges Boolean sites. Superscripts $V,W$ will indicate its degree restriction. The source of $A_a$ is the whole $W$, not just $P_{p-1}$. There is no parameter derivative in (3).

It is useful to retain both projections explicitly. Define the fixed inverse

$$
C_p=(fL|_W)^{-1}.
\tag{4}
$$

It exists because $L$ is injective below the Boolean middle and $f=L^*$. Then

$$
\pi_p=I-LC_pf,\qquad
b(a)=C_pfW_a^p,\qquad
h=W_a^p-Lb.
\tag{5}
$$

Thus the literal multiplier has all four terms

$$
\boxed{
\begin{aligned}
A_a\beta
={}&\star(W_a^p\beta)
-\star(Lb\,\beta)\\
&-LC_pf\star(W_a^p\beta)
+LC_pf\star(Lb\,\beta).
\end{aligned}}
\tag{6}
$$

The second term is the inner coefficient correction; the last two are the output projection and its interaction with that inner correction.

Every permutation commutes with $L,f,\star$, and the primitive projector. Hence the same is true of $G_j$ and $C_p$ in the relevant degrees. There is no separate commutator $[G_j,\pi_p]$. This fact permits retaining the projections in a compact formula; it does not permit replacing either projection by the identity.

## The simple-pole row is a local-raising commutator

Define projected local raising

$$
U_j=\pi_p z_j:W\longrightarrow V.
\tag{7}
$$

Its full correction on an arbitrary source is

$$
\boxed{
U_j\beta
=z_j\beta-LC_p\bigl((1-2N_j)\beta+z_jf\beta\bigr),
\qquad N_j=z_jf_j.
}
\tag{8}
$$

This uses $[f,z_j]=1-2N_j$. In particular $U_jN_j=0$.

The transposition identity
$\sigma_{ij}z_j=z_i\sigma_{ij}$ gives

$$
G_j^VU_j-U_jG_j^W
=\pi_p\sum_{i\ne j}
\frac{(z_i-z_j)\sigma_{ij}}{a_j-a_i}.
\tag{9}
$$

For a $(p-1)$-subset $J$ containing $j$, the terms with $i\in J$ vanish. For $i\notin J$,
$(z_i-z_j)\sigma_{ij}z_J=-z_{J\cup\{i\}}$. Consequently the requested row is exactly

$$
\boxed{
v_{J,j}
:=\pi_p\sum_{i\notin J}\frac{z_{J\cup\{i\}}}{a_i-a_j}
=(G_j^VU_j-U_jG_j^W)z_J
=-U_jG_j^Wz_J.
}
\tag{10}
$$

On the entire source $W$, the precise occupied-source operator is

$$
\boxed{
\pi_p\left(\sum_{i\ne j}\frac{z_i}{a_i-a_j}\right)N_j
=(G_j^VU_j-U_jG_j^W)N_j
=-U_jG_j^WN_j.
}
\tag{11}
$$

The factor $N_j$ is essential. Formula (10) is a commutator of projected local raising, not yet a commutator involving $A_a$. The separate [pole-source note](full-kernel-pole-source.md) gives its exact two-step primitive-raising factorization and its transpose.

## Polynomial pair reduction of the actual multiplier commutator

For $i\ne j$, remove those two Boolean sites and define the actual smaller projected coefficient

$$
h'_{ij}
=\pi_{p-1}^{(ij)}
\left(\sum_{\ell\ne i,j}a_\ell z_\ell\right)^{p-1}
\quad\text{on }N-2=3p-3\text{ sites}.
\tag{12}
$$

Its projector is at that smaller dimension. It is not replaced by an independently chosen coefficient or an unprojected power. The inherited antisymmetric identity is

$$
(1-\sigma_{ij})h
=p(a_i-a_j)(z_i-z_j)h'_{ij}.
\tag{13}
$$

Because $\star$ and $\pi_p$ commute with $\sigma_{ij}$,

$$
\begin{aligned}
(\sigma_{ij}^VA_a-A_a\sigma_{ij}^W)\beta
&=\pi_p\star\bigl((\sigma_{ij}h-h)\sigma_{ij}\beta\bigr).
\end{aligned}
\tag{14}
$$

Divide (14) by $a_j-a_i$ and use (13). This proves the exact actual commutator

$$
\boxed{
\mathcal C_j\beta
:=(G_j^VA_a-A_aG_j^W)\beta
=p\,\pi_p\star
\sum_{i\ne j}(z_i-z_j)h'_{ij}\sigma_{ij}\beta.
}
\tag{15}
$$

Each collision denominator has canceled separately. In particular $\mathcal C_j$ is a polynomial matrix in the weights, homogeneous of degree $p-1$.

For the occupied source $z_J$ from (10), the same elementary calculation gives the especially direct comparison

$$
\boxed{
\mathcal C_jz_J
=-p\,\pi_p\star
\sum_{i\notin J}h'_{ij}z_{J\cup\{i\}}.
}
\tag{16}
$$

Thus the actual $A_a$ commutator has correlated smaller projected multipliers and complementation where the desired row (10) has simple rational weights. Formula (16) does not identify these two vectors.

There is also a useful derivative-plus-product form. Define the pair deletion

$$
D_{ij}
=f_i-f_j+(z_i-z_j)f_if_j.
\tag{17}
$$

If
$\beta=\beta_{00}+z_i\beta_{10}+z_j\beta_{01}+z_iz_j\beta_{11}$,
then $D_{ij}\beta=\beta_{10}-\beta_{01}$, independent of both pair variables. Hence

$$
\sigma_{ij}\beta-\beta=-(z_i-z_j)D_{ij}\beta.
\tag{18}
$$

The accepted coefficient connection gives
$G_jh=c_jh-2p\,\partial_{a_j}h$.
Combining it with (13) yields
$\sum_{i\ne j}(z_i-z_j)h'_{ij}=-2\partial_{a_j}h$.
Substitution into (15) gives

$$
\boxed{
\mathcal C_j\beta
=-2p\,A_{\partial_{a_j}h}\beta
+2p\,\pi_p\star
\sum_{i\ne j}z_iz_jh'_{ij}D_{ij}\beta.
}
\tag{19}
$$

This is the full Boolean product correction. The deletion maps are not treated as derivations.

Both projections remain in (19). More explicitly,

$$
\partial_{a_j}h
=p\left(z_jW_a^{p-1}
-LC_pf(z_jW_a^{p-1})\right),
\tag{20}
$$

and if $\mathcal R_j(\beta)$ denotes the degree-$(2p-1)$ expression inside the final $\pi_p\star$ in (19), then

$$
\mathcal C_j\beta
=\star\mathcal R_j(\beta)
-LC_pf\star\mathcal R_j(\beta).
\tag{21}
$$

The inner correction in (20), the smaller projector in (12), and the output correction in (21) are all part of the identity.

If $\beta$ is a parameter-dependent source section, the derivative notation in (19) means only differentiation of $h$. Replacing
$A_{\partial_jh}\beta$ by $\partial_j(A_a\beta)$ introduces the additional term $A_a\partial_j\beta$. No fixed-fiber image statement follows from parameter differentiation.

## A genuine pole excludes a regular commutator preimage

Fix $i\notin J$ and $j\in J$, and approach a generic point of the divisor

$$
\delta=a_i-a_j=0,
$$

with all other collisions absent. The row in (10) has residue

$$
\boxed{\operatorname{Res}_{\delta=0}v_{J,j}
=\pi_pz_{J\cup\{i\}}\ne0.}
\tag{22}
$$

For the nonvanishing, pair the $p$ sites of $J\cup\{i\}$ with $p$ distinct sites outside that set; there are $N-p=2p-1\ge p$ available. The product of the $p$ resulting differences is primitive and has coefficient one on $z_{J\cup\{i\}}$. Its pairing with the projected monomial is therefore one.

In contrast, (15) is regular at the same divisor. Therefore:

**Regular-source obstruction.** The requested row $v_{J,j}$ cannot equal $\mathcal C_j\beta(a)$ for a source $\beta(a)$ regular at this collision. More generally it cannot be a combination of the polynomial commutators $\mathcal C_\ell$ with sources regular there.

The same basic pole requirement applies to an equation $A_a\beta=v_{J,j}$, because $A_a$ itself is polynomial. Any such preimage must be meromorphic at this divisor. This does not exclude meromorphic preimages; it identifies an unavoidable part of a proposed source construction.

The regularity of (15) also follows directly from equivariance. At the collision the coefficient $h$ is pair-symmetric, and
$\sigma_{ij}^VA_0=A_0\sigma_{ij}^W$.
Thus the potential residue of the actual Gaudin commutator is zero. The residue of the local-raising commutator in (10) is nonzero. These are genuinely different operator behaviors.

## Exact residue condition for a meromorphic preimage

Let

$$
A_a=\sum_{r\ge0}A_r\delta^r,\qquad
v_{J,j}=\delta^{-1}v_{-1}+\sum_{r\ge0}v_r\delta^r.
$$

If a candidate preimage has at most a simple pole,

$$
\beta=\delta^{-1}\beta_{-1}+\sum_{r\ge0}\beta_r\delta^r,
$$

then the first two necessary equations are

$$
\boxed{
A_0\beta_{-1}=\pi_pz_{J\cup\{i\}},
\qquad
A_0\beta_0+A_1\beta_{-1}=v_0.
}
\tag{23}
$$

Every later coefficient must satisfy the full convolution

$$
\sum_{r=0}^{m+1}A_r\beta_{m-r}=v_m
\qquad(m\ge0).
\tag{24}
$$

For a source pole of order $s>1$, the same convolution begins at degree $-s$, with zero right side below degree $-1$. In particular its leading coefficients must lie in the corresponding collision kernel until the target residue is reached. These source corrections cannot be replaced by freely chosen residues.

Equations (23)--(24) are additional obligations, not consequences of (10) or (15). The companion pole-source note records the resulting rational source-preimage problem without asserting a solution.

## Remaining image question

The simple-pole rows are actual Boolean/Gaudin commutator images through $U_j$, with the occupation factor fixed by (11). The exact commutator of $A_a$ is instead the polynomial operator (15), or equivalently (19), with all projection corrections retained.

To turn (10) into an $A_a$-image statement, one still needs explicit meromorphic sources satisfying (23)--(24), or another actual image identity that accounts for the local raising and smaller projected multipliers. Fixed-weight Gaudin invariance, parameter transport, and the already excluded naive Dunkl/KZ identifications are not substituted for that missing step. No universal preimage or full-rank theorem is claimed.
