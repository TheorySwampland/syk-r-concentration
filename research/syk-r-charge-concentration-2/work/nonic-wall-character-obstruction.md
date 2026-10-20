# Nonic wall character obstruction

Status: proved by explicit local monomial support and an alternating-form argument. Including all cyclic zero, long, and doubled-short local factors, every nine-form invariant under the rank-nine torus in [nonic-coupled-filtration.md](nonic-coupled-filtration.md) satisfies
\[
\dim H^{11}(\Lambda V,C\wedge-)\ge29{,}208.
\]
The obstruction persists after removing the spectator torus, and after also removing one full local rank-two torus. For the resulting rank-nine, rank-eight, and rank-six families, the respective universal raw wall-kernel bounds are \(29{,}673\), \(12{,}345\), and \(1{,}221\). Each exceeds the parity-effective target \(919\).

These statements apply to the full invariant nine-form spaces, and hence to the coupled families \(C=\sum_i a_ib_i\) with arbitrary invariant physical six-forms \(b_i\). The argument does not assume any restriction to the seven quotient actor lifts, and does not revisit the second ideal layer.

The [complete character census](nonic-wall-character-census.md) gives the eight \(T^9\) patterns, and the [product-torus reduction](nonic-wall-reduction.md) proves the broader extension using zero-character factors. The original long/doubled-short argument below proves the weaker cohomology bounds \(19440,9072,648\) and remains useful as an explicit subset proof.

## Local support

Use four blocks \(W_i\), each with coordinates \(z,x_1,y_1,x_2,y_2,x_3,y_3\), and one spectator block with coordinates \(x,y,z_0\). The local weights are
\[
\operatorname{wt}(z)=0,\qquad
\operatorname{wt}(x_i)=w_i,\qquad
\operatorname{wt}(y_i)=-w_i,\qquad
w_1+w_2+w_3=0.
\]
The spectator coordinates \(x,y\) have opposite nonzero weights, and \(z_0\) has weight zero.

Only long and doubled-short local weights are needed.

* For the doubled-short weight \(2w_1\), the entire local weight space has basis
    \[
    \xi=x_1y_2y_3,\qquad z\xi.
    \]
    It is a degree-three shift of \(\Lambda(z)\). Every positive-degree zero-weight monomial other than \(z\) acts as zero on this module.
* For the long weight \(w_1-w_2\), the entire local weight space has basis
    \[
    \eta=x_1y_2,\qquad z\eta,\qquad \eta p,\qquad z\eta p,
    \qquad p=x_3y_3.
    \]
    It is a degree-two shift of
    \[
    \Lambda(z)\otimes\mathbb C[p]/(p^2),\qquad |p|=2.
    \]
    On this module, the local cubic
    \[
    \phi=z(x_1y_1+x_2y_2+x_3y_3)+x_1x_2x_3+y_1y_2y_3
    \]
    acts by \(zp\). On the doubled-short module it acts by zero.

Permuting the three coordinate pairs and exchanging all \(x_i,y_i\) gives the same description for each of the six long weights and each of the six doubled-short weights. These lists can also be read directly from the local character
\[
E_{\mathrm{long}}(t)=t^2+t^3+t^4+t^5,\qquad
E_{\mathrm{double}}(t)=t^3+t^4.
\]

The spectator weight-zero space is
\[
\Lambda(z_0)\otimes\mathbb C[p_0]/(p_0^2),
\qquad p_0=xy,\quad |p_0|=2.
\]
Each of the two nonzero spectator weight spaces is a degree-one shift of \(\Lambda(z_0)\), generated respectively by \(x\) or \(y\).

These statements concern the full physical exterior algebra. In particular, the action of any invariant physical multiplier on these spaces reduces to the displayed \(z\) and \(p\) actions.

## Effective algebra

Fix a weight with \(l\) long blocks and \(4-l\) doubled-short blocks. Let \(e=0\) for spectator weight zero and \(e=1\) for either nonzero spectator weight. The corresponding full weight space is a degree-\(m\) shift of the graded algebra
\[
R_{l,e}
=\Lambda(z_1,z_2,z_3,z_4,z_0)
\otimes
\bigotimes_{j=1}^{\,l+1-e}\mathbb C[p_j]/(p_j^2),
\qquad
m=12-l+e.
\]
Every \(z_j\) has degree one and every \(p_j\) degree two.

More explicitly, multiply the primitive monomials \(\xi\) or \(\eta\) from the four blocks, together with the spectator primitive when \(e=1\). Multiplication of this fixed monomial by the standard basis of \(R_{l,e}\) gives the complete physical weight basis without repetition. Because the torus factors are independent, a torus-invariant physical exterior monomial has weight zero in every block; its action on this basis is multiplication by its image in \(R_{l,e}\), or zero.

The top degree of \(R_{l,e}\) is
\[
N=5+2(l+1-e)=2l+7-2e.
\]
It has a perfect product pairing between complementary degrees: each square-free monomial in the \(z_j,p_j\) has a unique complementary monomial, up to a nonzero sign.

For any torus-invariant nine-form \(C\), its restriction to this weight space is multiplication by some \(c\in R_{l,e}^9\), up to one overall sign from moving \(C\) past the primitive monomial. Consequently the wall map is
\[
c:R_{l,e}^{\,r}\longrightarrow R_{l,e}^{\,r+9},
\qquad r=11-m=l-1-e.
\]
The two degrees sum to \(N\). After identifying the target with the dual of \(R_{l,e}^r\), its matrix represents the bilinear form
\[
B_c(u,v)=\operatorname{top}(cuv).
\]
Supercommutativity gives
\[
B_c(v,u)=(-1)^rB_c(u,v).
\]
Whenever \(r\) is odd and \(\dim R_{l,e}^r\) is odd, the wall matrix is alternating of odd size and has a nonzero kernel for every \(c\).

## Forced kernel

Exactly three nonempty cases in this long/doubled-short family have the required odd degree and odd source dimension:

| Long block count \(l\) | Spectator type \(e\) | Minimum physical degree \(m\) | Effective source degree \(r\) | Source dimension |
| ---: | ---: | ---: | ---: | ---: |
| \(2\) | \(0\) | \(10\) | \(1\) | \(5\) |
| \(3\) | \(1\) | \(10\) | \(1\) | \(5\) |
| \(4\) | \(0\) | \(8\) | \(3\) | \(\binom53+5\cdot5=35\) |

In the first two rows, the wall map can be written particularly simply as
\[
\Lambda^1\mathbb C^5\longrightarrow\Lambda^4\mathbb C^5,\qquad
u\longmapsto\tau\wedge u,
\]
times the product of the three even generators \(p_j\), for some \(\tau\in\Lambda^3\mathbb C^5\). Thus the obstruction is the familiar odd-size alternating \(5\times5\) matrix.

The distinct torus weights and their forced kernel contributions are:

| Pattern | Number of weights | Forced kernel |
| --- | ---: | ---: |
| Two doubled-short, two long, spectator zero | \(\binom42 6^4=7{,}776\) | \(\ge7{,}776\) |
| One doubled-short, three long, spectator nonzero | \(4\cdot6^4\cdot2=10{,}368\) | \(\ge10{,}368\) |
| Four long, spectator zero | \(6^4=1{,}296\) | \(\ge1{,}296\) |
| Total | \(19{,}440\) | \(\ge19{,}440\) |

All three families have minimum exterior degree at least eight. None of their weights occurs in \(E^2\), so no vector in these kernel spaces can be an incoming boundary \(C\wedge E^2\). Therefore
\[
\boxed{\dim H^{11}(E,C\wedge-)\ge19{,}440.}
\]
More precisely, for every invariant \(C\),
\[
\dim\ker(C:E^{11}\to E^{20})
\ge19{,}440+\operatorname{rank}(C:E^2\to E^{11}).
\]
At a generic point of the coupled family where the established incoming injection has rank \(465\), this gives raw kernel at least \(19{,}905\). The final section below explains why the same raw bound holds at every coefficient, including nongeneric coefficients.

## Spectator symmetry removal

Let \(T^8\) be the product of the four local rank-two tori, with no torus acting on the spectator block. Fix \(l\) long weights and \(4-l\) doubled-short weights in the four charged blocks. The entire spectator exterior algebra is now available, so the fixed-weight module is a degree-\((12-l)\) shift of
\[
R_l^{(8)}
=\Lambda(A_7)\otimes
\bigotimes_{j=1}^{l}\mathbb C[p_j]/(p_j^2),
\]
where \(A_7\) consists of the four local \(z_i\) and the three spectator variables. Its top degree is \(7+2l\), and the wall map is
\[
c:(R_l^{(8)})^{l-1}\longrightarrow(R_l^{(8)})^{l+8}.
\]
The same perfect product pairing makes this map alternating when \(l\) is even.

| Long block count | Source degree | Source dimension | Number of weights |
| ---: | ---: | ---: | ---: |
| \(2\) | \(1\) | \(7\) | \(\binom42 6^4=7{,}776\) |
| \(4\) | \(3\) | \(\binom73+4\cdot7=63\) | \(6^4=1{,}296\) |

Both source dimensions are odd, and the minimum physical degrees are respectively ten and eight. Again none of these weights occurs in \(E^2\). Thus every \(T^8\)-invariant nine-form satisfies
\[
\dim H^{11}(E,C\wedge-)\ge9{,}072.
\]
Allowing arbitrary dependence on all three spectator variables therefore does not remove the obstruction.

## One local symmetry removal

Let \(T^6\) be the product of the local rank-two tori on three of the four seven-dimensional blocks. The fourth block and the spectator block have no imposed torus symmetry.

Fix \(l\) long weights and \(3-l\) doubled-short weights in the three charged blocks. The weight space is a degree-\((9-l)\) shift of
\[
R_l^{(6)}
=\Lambda(A_{13})\otimes
\bigotimes_{j=1}^{l}\mathbb C[p_j]/(p_j^2).
\]
Here \(A_{13}\) consists of the three charged-block \(z_i\), all seven variables of the unrestricted local block, and all three spectator variables. Its top degree is \(13+2l\). The wall map becomes
\[
c:(R_l^{(6)})^{l+2}\longrightarrow(R_l^{(6)})^{l+11}.
\]

Take \(l=1\): one long weight and two doubled-short weights. The source degree is three and its dimension is
\[
\dim(R_1^{(6)})^3=\binom{13}{3}+13=299.
\]
The wall matrix is therefore alternating of odd size \(299\), and has corank at least one. There are
\[
\binom31 6^3=648
\]
distinct such weights. Their minimum physical degree is eight, so none appears in \(E^2\). Every \(T^6\)-invariant nine-form consequently satisfies
\[
\dim H^{11}(E,C\wedge-)\ge648.
\]
This proof allows every invariant physical nine-form, including terms with arbitrary exterior dependence on the completely unrestricted local and spectator blocks.

## Uniform raw-kernel bound

The [established coupled certificate](nonic-coupled-filtration.md) supplies a \(T^9\)-invariant coupled coefficient at which
\[
\operatorname{rank}(C:E^2\to E^{11})=465.
\]
That coefficient belongs to each of the \(T^9\), \(T^8\), and \(T^6\) invariant spaces, both for unrestricted invariant nine-forms and for the respective invariant coupled families. In each parameter space, incoming rank \(465\) therefore holds on a nonempty Zariski-open subset.

The forced weight spaces above are disjoint from every incoming boundary weight. On that open subset, their kernel contributions add to all \(465\) incoming dimensions:

| Retained torus | Forced degree-eleven cohomology | Incoming rank on a nonempty open | Raw kernel lower bound |
| --- | ---: | ---: | ---: |
| Four local tori and spectator torus, \(T^9\) | \(19{,}440\) | \(465\) | \(19{,}905\) |
| Four local tori, \(T^8\) | \(9{,}072\) | \(465\) | \(9{,}537\) |
| Three local tori, \(T^6\) | \(648\) | \(465\) | \(1{,}113\) |

Each raw-kernel lower bound holds throughout its entire parameter space. Indeed, a fixed lower bound on kernel dimension is a closed determinantal condition. Since it holds on a nonempty open subset of an irreducible linear parameter space, it holds everywhere. This also applies to the linear space of physical multiplier tuples \((b_i)\) for the coupled family.

The rank-six bound \(1{,}113>920\) shows that removing the spectator symmetry and one full local torus is still insufficient. This is a statement about the specified product of three retained local tori; it does not classify all other rank-six subtori.

## Scope

The proof applies to every invariant physical nine-form for each specified retained torus, a larger space than the coupled family under consideration. Restricting to \(C=\sum_i a_ib_i\) can only reduce the possible effective multipliers \(c\); it cannot remove the alternating-form obstruction.

The second-layer injection in the existing filtration certificate remains valid. The forced cycles identified here occur in other parts of the wall source. A full-wall rank computation within any of these three symmetry families cannot produce the desired bound. A successful witness must break the symmetry further or use a different construction.
