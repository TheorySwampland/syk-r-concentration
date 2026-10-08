# Nonic concentration in dimensions 30 and 31

Date: 2026-10-06. This complete candidate assembly combines a frozen symmetric determinant certificate with the independently reviewed second-boundary criterion. The new certificate is undergoing exhaustive independent replay; a separate assembly review is required before acceptance.

## Statement

For a generic nine-form $B\in\Lambda^9\mathbb C^{29}$,

$$
\dim H_B^{10}\le1.
\tag{1}
$$

Together with the accepted preceding GCW statements and rank-nine coefficient theorem, this proves generic GCW, hence the exact fixed `conj:RC`, at $(N,q)=(30,9)$ and $(31,9)$. Combining the preceding accepted range gives every $9\le N\le31$ for $q=9$.

The certificate does not decide whether generic $h^{10}(29,9)$ is zero or one. It does not give a strong witness at dimension 29, and it does not prove GCW at dimension 32 or the full universal conjecture.

## Frozen evidence

All digests are SHA-256.

| Artifact | Digest | Role |
| --- | --- | --- |
| [Nonic symmetric certificate](nonic-symmetric-q9-certificate.json) | `603374399317b304b17d09c4f13a9dc30fa42031e3889295207465a8d4e6656a` | Exhaustive color prefix and explicit doubled-edge/odd-cycle tail |
| [Generator](nonic-symmetric.cpp) | `44843e4c3a3395686b82c7ccde0930fa4cedf18235900d31664b4bcdf3d6a546` | Reproducible finite search, not its own verifier |
| [Symmetric determinant proof](symmetric-critical-proof.md) | `e77d025b6027c7ce3a5ba6322de1314112dd286f2827d3c9c20628eb033b96f8` | Shared-coefficient noncancellation theorem |
| [Second-boundary criterion](septic-second-boundary-criterion.md) | `9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b` | Specialized nonic rank-nine cone implication |
| [Criterion review](septic-second-boundary-criterion-review.md) | `8434cff32d4bf8fd610349c03b65af3840618e25b52925e095dca3b339d85f07` | Complete fresh review, including the nonic row |
| [Preceding nonic concentration review](q9-first-boundary-review.md) | `d877c2ea815adf128a5901a4e943448dac128af2bd91f7bf9b68138797358cd4` | Accepted GCW at dimensions 28 and 29 |
| [Accepted higher-boundary rank-$q$ theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md) | `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5` | Actual coefficient rank with incoming boundaries |
| [Source-bound rank-$q$ review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md) | `a0b7cf2edcd315d43c6cb99b60080f4ac66529af5e14316e5d4d04162de7656e` | Accepted proof audit of that theorem |

The rank-$q$ theorem is accepted in upstream item 71. Its complete source, the specialized criterion, the criterion's complete fresh review, and the preceding nonic review were read for this assembly. The old accepted certificates were not replayed again. The [bounded search record](nonic-symmetric.md) reports the new single trial and its resource use.

## Actual minor

Let $V=\mathbb C^{29}$ and $W=\Lambda^{10}V$, with

$$
M=\dim W=\binom{29}{10}=20030010.
$$

For $B=\sum_{|S|=9}c_Se_S$, use the symmetric matrix

$$
A_B(x,y)=[B\wedge x\wedge y]_{\mathrm{top}}.
$$

It has the same rank as $B:\Lambda^{10}V\to\Lambda^{19}V$. In the support basis its entry for disjoint ten-sets $a,b$ is $\sigma_{ab}c_S$, where $S=[29]\setminus(a\cup b)$ and $\sigma_{ab}=\sigma_{ba}=\pm1$; all other entries are zero. Repeated occurrences of a color use the original shared coefficient $c_S$.

The certificate has 31238 positive exhaustion stages, deleting 10011977 edges. It then uses a distinct-color residual graph on 6056 vertices. Its tail has 2940 doubled edges and two simple odd cycles of lengths 135 and 11, covering

$$
2\cdot2940+135+11=6026
$$

vertices. Therefore its principal support has size

$$
2\cdot10011977+6026=20029980=M-30.
$$

For a prefix color with $m_i$ edges, use monomial exponent $2m_i$. Exhaustion forces the corresponding transpositions in every determinant term with those prefix exponents. In the residual determinant, doubled edges use exponent two and odd-cycle edges use exponent one. Color uniqueness forces their undirected support; each odd cycle has two equally signed orientations. The complete monomial coefficient is thus $\pm2^2=\pm4$, with its exact sign determined by the independent replay.

Once the exhaustive counts and sign conditions pass replay, this proves a nonzero integer minor polynomial, hence a nonempty full coefficient open with

$$
r_{10}(B)\ge20029980.
\tag{2}
$$

## Incoming rank and endpoint

Generic incoming multiplication $B:\Lambda^1V\to\Lambda^{10}V$ has rank 29. This can be witnessed directly by $B=e_A+e_D$ for two disjoint nine-sets $A,D$. For each coordinate $v\notin A$, the coefficient of support $A\cup\{v\}$ in $B\wedge x$ detects its coefficient $x_v$, with no contribution from $e_D$ because a disjoint nine-set cannot fit in $A\cup\{v\}$. The remaining coordinates in $A$ are detected by the supports $D\cup\{v\}$. Thus the map is injective at this witness and on a nonempty coefficient open.

Intersect that incoming-rank open with the minor open from (2). The full affine coefficient space is irreducible, so the intersection is nonempty. On it,

$$
h_B^{10}=M-r_1(B)-r_{10}(B)
\le20030010-29-20029980=1.
$$

This is the generic upper bound (1). The image of the incoming map lies in the middle kernel because $B\wedge B=0$. No equality $h_B^{10}=1$ is inferred, since the symmetric matrix could have generic rank one larger than the certified minor.

## Coefficient theorem hypothesis

The accepted preceding theorem gives generic GCW at dimensions 28 and 29, with supports $[10,18]$ and $[10,19]$ respectively. In particular, a generic $B$ on 29 variables has $H_B^j=0$ for $j<10$.

Apply the accepted higher-boundary rank theorem with

$$
q=9,\quad p=10,\quad r=p-1=9,\quad t=q-1=8,\quad m=\lfloor r/q\rfloor=1.
$$

Its dimension and numerical requirements are $29\ge10+9+1$ and $9\ge m+3=4$. The global condition $H_B^9=0$ follows from GCW29. The condition $H_{B\bmod v}^9=0$ on a nonempty open of lines follows from GCW28: fix one line, pull back its nonempty quotient-coefficient open through the surjective restriction map, and observe that good quotient lines form an open containing that fixed line.

The only preceding boundary-resolution degree is $r-q=0$. A generic $B$ has no linear factor, so every line quotient is nonzero and hence has $H^0=0$. Explicitly, for a fixed line $v$, the linear space of forms divisible by $v$ has codimension $\binom{28}{9}=6906900$. Allowing the 28-dimensional projective line parameter leaves codimension at least $6906872>0$. The line incidence projects to a closed subset because projective space is proper. Its complement is therefore a nonempty full coefficient open on which all line quotients are nonzero. Taking the entire line space supplies the required codimension-four condition.

All these opens intersect the incoming and minor opens in the same irreducible parameter space. Hence one fixed admissible $B$ satisfies every condition and $h=\dim H_B^{10}\le1$. The accepted theorem gives, for every nonzero $[\alpha]\in H_B^{10}$,

$$
\operatorname{rank}\bigl(\Lambda^8V\longrightarrow H_B^{18},\quad\eta\longmapsto[\eta\alpha]\bigr)\ge9.
\tag{3}
$$

The target is actual cohomology: the boundary quotient is by $B\Lambda^9V$, and coefficient products of a $B$-cycle are again cycles. No independent replacement for that incoming boundary space is used.

## Cone in dimension 30

If $h=0$, any coefficient action is injective on $H_B^{10}$. If $h=1$, (3) says that the coefficients annihilating its unique projective class form a proper linear subspace of $\Lambda^8V$, of codimension at least nine. Thus there exists one $\eta$ acting injectively on all of $H_B^{10}$.

Put $F=B+z\wedge\eta$ on $V\oplus\mathbb Cz$. Its literal differential is

$$
F\wedge(x+z\wedge y)=B\wedge x+z\wedge(\eta\wedge x-B\wedge y).
$$

The resulting exact sequence contains

$$
H_B^{j-9}\xrightarrow{\eta}H_B^{j-1}\longrightarrow H_F^j
\longrightarrow H_B^j\xrightarrow{\eta}H_B^{j+8}.
$$

For $j<10$, both adjacent old groups vanish, so $H_F^j=0$. At $j=10$, the preceding group $H_B^9$ vanishes and the right-hand action is injective, giving $H_F^{10}=0$. Duality in dimension 30 removes all degrees $j\ge20$. Hence this actual form has support in $[11,19]$, the exact integer points of the closed GCW window $[10.5,19.5]$.

For each forbidden degree, cohomology vanishing is a Zariski-open condition in the full thirty-dimensional form coefficient space. The constructed form lies in all finitely many such opens, so their intersection is nonempty and dense. Therefore GCW30 holds generically, rather than only on the structured cone family.

## Spectator and RC

Add one unused coordinate $w$. The exact decomposition

$$
H_{F,31}^j\simeq H_{F,30}^j\oplus w\wedge H_{F,30}^{j-1}
$$

puts its support in $[11,20]$, precisely the closed window for $(N,q)=(31,9)$. The same full-space openness argument gives generic GCW31.

In every nonzero-index residue, the closed window contains the unique degree nearest $N/2$. Euler–Poincaré gives dimension equal to the absolute Euler index in that degree and zero in every other degree of the residue. Thus these GCW statements give exactly the fixed baseline `conj:RC`, including its full coefficient-space generic quantifier. At odd dimension 31, the zero-index residue carries no extra RC endpoint requirement. No further dimension is included in the claim.
