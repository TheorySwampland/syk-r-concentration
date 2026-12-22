# A finite graph for the full primitive next kernel

Date: 2026-11-01. Status: the exact finite graph, its matched character, and the complete primitive-channel bound below have full derivations; independent review is pending. They do not determine the second-compound antisymmetry intersection or the required global raw-kernel bound.

The [entry](../ENTRY.md) was read in full. The actual [ordinary-compound resolution](../../syk-r-charge-concentration-3/work/spin-compound-cokernel.md), [torsion and saturation sequence](../../syk-r-charge-concentration-3/work/spin-compound-relative-module.md), and [first-factor injection](../../syk-r-charge-concentration-3/work/spin-compound-product-kernel.md) are accepted inputs. Re-deriving the polynomial resolution or the scalar null-conic jet theorem would duplicate existing results; the new calculation is the full next kernel in one actual body channel. No physical parameter enumeration or numerical rank certificate is used.

## The actual channel and its two first-order maps

Put $q=2h+1$, $h\ge2$, $r=h+1$, and let $S=\operatorname{Sym}(\operatorname{Sym}^2H)$, with $\dim H=2$. Standard $S$ degree one has physical degree two. Retain the body channel with symplectic multiplicity

$$
W_{11}=V_{\operatorname{Sp}_{2h+2}}(1,1),
\qquad \dim W_{11}=h(2h+3).
$$

Its relative multiplicity module is the complete $M=M_{h-1,2}$. Write $V_j=\operatorname{Sym}^jH$ in highest-weight notation. Its first relation is the Cartan map

$$
\nabla:V_{2h+2}\longrightarrow S_h\otimes V_2.
$$

Thus

$$
M_{h-1}=S_{h-1}\otimes V_2,
\qquad
M_h=(S_h\otimes V_2)/\nabla V_{2h+2},
\tag{1}
$$

while $M_{h+1}$ retains all the linear multiples of that relation. The total relative top degree of $M$ is $2h$.

Let $\Omega$ be one actual ternary alternating matrix on a $q$-dimensional $U$, with height-three Pfaffian ideal and signed Pfaffian vector $P\in S_h\otimes U$. Use the two literal body maps

$$
\Omega_-:U\otimes M_{h-1}\longrightarrow U^*\otimes M_h,
\qquad
\Omega_+:U\otimes M_h\longrightarrow U^*\otimes M_{h+1}.
\tag{2}
$$

A fixed volume or invariant identification of the auxiliary copies does not affect the assertions. Work on the nonempty actual-net open where $\Omega_-$ is injective in this channel. This open contains the matched spin net: the accepted critical first-factor theorem has only its canonical Pfaffian kernel in the full body, which has trivial symplectic type and therefore has zero intersection with $W_{11}$.

The body Frobenius pairing identifies $M_{h+1}$ with $M_{h-1}^*$ and $M_h$ with its dual. Skew-symmetry of the actual auxiliary matrix gives $\Omega_+=-\Omega_-^{\mathsf T}$, with the appropriate fixed dual identifications. Hence $\Omega_+$ is onto on this same open. Define its complete kernel

$$
K_+(\Omega)=\ker\Omega_+.
$$

Using (1),

$$
\dim M_h-\dim M_{h-1}
=3\binom{h+2}{2}-(2h+3)-3\binom{h+1}{2}=h.
$$

Consequently

$$
\boxed{\dim K_+(\Omega)=hq=\binom q2.}
\tag{3}
$$

This is the whole next first-factor kernel in this multiplicity channel, not only the canonical vectors $P\otimes V_2$.

## The complete matched representation

Now specialize to the matched irreducible spin net, with $U=V_{2h}$ and the fixed diagonal $\operatorname{SL}_2$ action. The kernel sequence from (2) is equivariant, so its character is

$$
\operatorname{ch}K_+
=\chi_{2h}\left[(\operatorname{ch}S_h-\operatorname{ch}S_{h-1})\chi_2-\chi_{2h+2}\right].
\tag{4}
$$

Here $\chi_j$ denotes the character of $V_j$. The polynomial character identity

$$
\operatorname{ch}S_h-\operatorname{ch}S_{h-1}
=\sum_{i=0}^{h}z^{2h-4i}=\chi_h(z^2)
$$

follows by taking the coefficient of $t^h$ in

$$
\frac{1-t}{(1-tz^2)(1-t)(1-tz^{-2})}.
$$

Multiplication by $z^2+1+z^{-2}$ and cancellation of $\chi_{2h+2}$ gives

$$
(\operatorname{ch}S_h-\operatorname{ch}S_{h-1})\chi_2-\chi_{2h+2}
=\chi_{h-1}(z^2).
$$

The resulting elementary finite-character identity is

$$
\chi_{2h}(z)\chi_{h-1}(z^2)
=\sum_{j=0}^{h-1}\chi_{4h-2-4j}(z)
=\operatorname{ch}(\Lambda^2V_{2h}).
$$

Semisimplicity in characteristic zero therefore gives

$$
\boxed{
K_+\cong\Lambda^2U
=V_2\oplus V_6\oplus\cdots\oplus V_{4h-2}
\quad\text{as matched }\operatorname{SL}_2\text{ representations}.}
\tag{5}
$$

The actual Pfaffian multiplication $P\otimes V_2\to K_+$ is injective by the accepted first-factor theorem. Equivariance identifies it with the unique $V_2$ in (5). The exact scalar-resolution quotient thus gives

$$
\boxed{
\operatorname{Tor}_2^S(A_h,M)_{\text{critical}}
\cong V_6\oplus V_{10}\oplus\cdots\oplus V_{4h-2}.}
\tag{6}
$$

The critical physical degree in the full-body scalar resolution is $4r=4h+4$. Formula (6) is a statement about this one multiplicity channel; tensor its entire symplectic factor $W_{11}$ back in for the exterior body. No independent substitution for the actual kernel embedding is made by (5).

## Harmonic projection is injective on the next kernel

Let $Q$ be the nondegenerate invariant body quadratic, and let $\mathcal H_j$ be the body harmonic space in degree $j$. Fischer decomposition and the harmonicity of the Cartan relation give the actual vector-space splitting

$$
M_h=I_B\oplus Q(S_{h-2}\otimes V_2),
\qquad
I_B=(\mathcal H_h\otimes V_2)/\nabla\mathcal H_{h+1}.
\tag{7}
$$

The first summand can be realized by the canonical Clebsch–Gordan isotypic complement of the Cartan summand; thus $I_B\cong V_{2h}\oplus V_{2h-2}$ and $\dim I_B=4h$. This uses the body action only, and remains a fixed splitting when the auxiliary net varies.

The accepted [critical invariant-quadratic theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/higher-label-shadow.md) gives the full isomorphism

$$
Q:M_{h-1}=S_{h-1}\otimes V_2\xrightarrow{\sim}M_{h+1}.
\tag{8}
$$

**Projection theorem.** Projection along the second summand in (7) is injective on $K_+(\Omega)$.

Indeed, suppose $Y=QZ\in K_+$ with $Z\in U\otimes S_{h-2}\otimes V_2$. Then $Q\Omega Z=0$ in $U^*\otimes M_{h+1}$. Equation (8) makes $\Omega Z=0$ in the free polynomial module $U^*\otimes S_{h-1}\otimes V_2$. The polynomial kernel of $\Omega$ is generated by $P$ in degree $h$, whereas $Z$ has degree $h-2$. Thus $Z=0$.

This proves injectivity of the harmonic projection. It does not prove that the lower harmonic component of every kernel vector vanishes. The next section retains that component as a unique actual repair.

## A surjective finite rectangular map and unique repair

For $Y_0\in U\otimes I_B$, define

$$
\mathcal R_\Omega(Y_0)
=(1\otimes Q^{-1})[\Omega Y_0]
\in U^*\otimes S_{h-1}\otimes V_2,
\tag{9}
$$

where the inverse is the inverse of the specific isomorphism (8). This is not localization of the body ring. A representative of $I_B$ differing by a Cartan relation gives the same class and hence the same (9).

Define the actual finite map

$$
\boxed{
\mathcal A_\Omega:
U\otimes I_B\longrightarrow S_{2h-1}\otimes V_2,
\qquad
\mathcal A_\Omega(Y_0)=P^{\mathsf T}\mathcal R_\Omega(Y_0).}
\tag{10}
$$

Its source and target dimensions are respectively $4hq$ and $3hq$. All its entries are constructed from the same $\Omega$, its own $P$, and the fixed actual body quotient.

The polynomial Buchsbaum–Eisenbud resolution gives exactness

$$
U\otimes S_{h-2}\xrightarrow{\Omega}
U^*\otimes S_{h-1}\xrightarrow{P^{\mathsf T}}
S_{2h-1}\longrightarrow0.
\tag{11}
$$

The first map is injective because its source degree is below $h$. The last is onto because the scalar Artinian quotient has socle degree $2h-2$. Tensoring (11) with the full $V_2$ is legitimate.

It follows that $\mathcal A_\Omega(Y_0)=0$ if and only if there is a unique polynomial

$$
Z\in U\otimes S_{h-2}\otimes V_2,
\qquad
\Omega Z=-\mathcal R_\Omega(Y_0).
\tag{12}
$$

In that event $Y=Y_0+QZ$ is exactly a member of $K_+(\Omega)$, by (8)–(9). Conversely, every member of $K_+$ has this form by (7) and the projection theorem. Thus there is an exact graph identification

$$
\boxed{
K_+(\Omega)\xrightarrow{\sim}\ker\mathcal A_\Omega,
\qquad Y_0+QZ\longmapsto Y_0,}
\tag{13}
$$

with inverse given by the unique repair (12).

Equation (3) and the two dimensions in (10) now prove surjectivity of $\mathcal A_\Omega$. Therefore the complete finite sequence is

$$
\boxed{
0\longrightarrow K_+(\Omega)
\longrightarrow U\otimes I_B
\xrightarrow{\mathcal A_\Omega}
S_{2h-1}\otimes V_2
\longrightarrow0.}
\tag{14}
$$

This sequence holds on the full actual-net open specified after (2), not only in the relative spin family. At the matched point its kernel character is (5). Equation (14) is not obtained by declaring the rectangular map generic: its surjectivity follows from the actual first-factor injection and Frobenius transpose.

## The retained second-compound condition

The accepted first-factor map sends a raw second-compound source injectively into $U\otimes K_+$. Combining it with (13) puts the entire raw kernel in this body channel into the concrete finite space

$$
U\otimes\ker\mathcal A_\Omega,
\qquad \dim=hq^2.
\tag{15}
$$

The full symplectic multiplicity gives the valid coarse bound

$$
\dim X_{\Omega,(1,1)}
\le h^2q^2(2h+3).
\tag{16}
$$

Its order is too large to prove the desired quartic full-kernel bound, even before the other body channels are included. The useful gain is that the entire primitive next kernel, including its previously unevaluated scalar second-Tor quotient, is now a finite actual graph with a unique lift.

Membership in $U\otimes K_+$ is not enough for a second-compound source. The first-factor image condition and the original antisymmetry obstruction from [the product-kernel theorem](../../syk-r-charge-concentration-3/work/spin-compound-product-kernel.md) still have to be imposed, using the repaired vectors (12), not an arbitrary copy of $\Lambda^2U$.

Likewise, a normal class $[\Omega\chi]$ is not proved nonzero in the compound cokernel by nonvanishing of $\chi$. The exact higher-factor connecting image remains part of that test. The graph (14) gives a smaller, fully specified space in which to compute the relevant next-kernel embedding and trace, but it does not compute their ranks or remove the connecting quotient. No generic RC conclusion follows from this note.
