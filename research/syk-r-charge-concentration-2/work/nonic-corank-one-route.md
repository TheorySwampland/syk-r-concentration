# Nonic corank-one symmetry obstruction

Status: complete deduction from the local weight support, the previously proved alternating obstruction, and an exact finite weight census. No new wall rank computation is used. The conclusion concerns the coupled family with fixed cubic factors. It does not claim the same bound for every nine-form invariant under an arbitrary corank-one subtorus.

## Result

Use the rank-nine torus $T$ and four invariant cubics $a_i$ from the [physical coupled certificate](nonic-torus-certificate.md). For every connected corank-one subtorus $S\subset T$, consider the linear coefficient family

$$
B^S=\bigl((\Lambda^6V)^S\bigr)^4,\qquad
C=\sum_{i=1}^4 a_i b_i,\qquad \dim V=31.
$$

Every coefficient in this family satisfies

$$
\boxed{\dim H^{11}(\Lambda V,C\wedge-)\ge648,\qquad
\dim\ker(C:\Lambda^{11}V\to\Lambda^{20}V)\ge1113.}
$$

The raw-kernel target is $920$. Consequently, removing any one independent torus constraint from this rank-nine family is insufficient to produce the required nonic witness.

For directions involving at least two local blocks and introducing a new six-form weight, the stronger bounds are $2808$ for cohomology and $3273$ for the raw kernel. Directions introducing no new six-form weight retain the original rank-nine obstruction.

## Weight support

Write $V=W_1\oplus\cdots\oplus W_4\oplus Z$, where each $W_i$ has dimension seven and $Z$ has dimension three. In each local block use

$$
w_1=(1,0),\qquad w_2=(0,1),\qquad w_3=(-1,-1)
$$

as the weights of $x_1,x_2,x_3$, use their negatives for $y_1,y_2,y_3$, and give $z$ weight zero. In the spectator block the weights are $1,-1,0$. The character lattice is therefore $\mathbb Z^9$.

The complete local exterior support has nineteen weights:

| Type | Weight set | Number | Minimum exterior degree |
| --- | --- | ---: | ---: |
| Zero | $0$ | 1 | 0 |
| Short | $\{\pm w_i\}$ | 6 | 1 |
| Long | $\{w_i-w_j:i\ne j\}$ | 6 | 2 |
| Double short | $\{\pm2w_i\}$ | 6 | 3 |

For each local weight of minimum degree $m$, every degree from $m$ through $7-m$ occurs. The spectator weight $s\in\{-1,0,1\}$ occurs in every degree from $|s|$ through $3-|s|$. Thus, for a global weight $\lambda=(\lambda_1,\ldots,\lambda_4,s)$, define

$$
m(\lambda)=\sum_{i=1}^4m(\lambda_i)+|s|.
$$

If a local component is outside the table or $|s|>1$, the weight is unsupported. Otherwise the exact support criterion is

$$
(\Lambda^dV)_\lambda\ne0
\quad\Longleftrightarrow\quad
m(\lambda)\le d\le31-m(\lambda).
\tag{1}
$$

In particular, six-form support is equivalent to $m(\lambda)\le6$, and degree-eleven or degree-twenty support is equivalent to $m(\lambda)\le11$. The [census executable](nonic-corank-one-census.py) derives the nineteen local weights and their full degree intervals by enumerating the $128$ actual local exterior monomials; the global criterion then follows by tensor product.

## Exhaustive direction reduction

Every connected corank-one subtorus is $S=\ker\delta$ for a primitive nonzero character $\delta\in\mathbb Z^9$, unique up to sign. The $T$-weights allowed in an $S$-invariant six-form are exactly

$$
K(\delta)=\{k\delta:k\in\mathbb Z,\ (\Lambda^6V)_{k\delta}\ne0\}.
\tag{2}
$$

If no nonzero multiple occurs, $B^S=B^T$, so the [original rank-nine obstruction](nonic-wall-character-obstruction.md) applies unchanged. It remains to classify directions for which a nonzero multiple occurs.

Let $\eta=k\delta\ne0$ be a six-form weight. The coordinate gcd of $\eta$ is either one or two. Indeed, every nonzero short or long local weight has coordinate gcd one; a nonzero spectator weight is $\pm1$; and a double-short local weight has gcd two. Gcd two is possible only when the spectator component is zero and all nonzero local components are double short. Hence $|k|\in\{1,2\}$.

Moreover, the primitive direction $\delta$ itself occurs in degree six. This is immediate when $|k|=1$. When $|k|=2$, division by two changes every double-short local component to short and decreases its minimum exterior degree from three to one. Thus $m(\delta)\le m(\eta)\le6$. This proves both that primitive occurring directions suffice and that the only possible nonzero coefficient steps are $k=\pm1,\pm2$.

The signed local coordinate permutations in the [local module construction](nonic-torus-homology-module.md) fix the cubics and act transitively on each of the three nonzero local weight types. Together with permutation of the four identical local blocks and exchange of the spectator pair, they reduce a direction to:

* A sorted multiset of four local types.
* A spectator component $0$ or $1$.
* Total minimum degree at most six.
* Coordinate gcd one.

Exactly $32$ such types remain. Six have at most one nonzero local component; the other $26$ have at least two. As an additional exhaustiveness check, the executable enumerates every nonzero six-form weight: there are $69986$, of which $69746$ have coordinate gcd one and $240$ have gcd two. Their primitive reductions give precisely the same $32$ canonical types.

## Isolated obstruction weight

Use the $7776$ old torus weights having exactly two long local components, two double-short local components, and spectator weight zero:

$$
\mathcal W=\{\lambda:\text{two long, two double short, spectator zero}\},
\qquad |\mathcal W|=\binom42 6^4=7776.
$$

Every such weight has minimum physical degree ten. Its full degree-eleven weight space has dimension five. The [local alternating-form derivation](nonic-wall-character-obstruction.md) identifies its effective module with a degree-ten shift of

$$
R=\Lambda(z_1,z_2,z_3,z_4,z_0)
\otimes\mathbb C[p_1,p_2,p_3]/(p_1^2,p_2^2,p_3^2),
$$

where the $z_i$ have degree one and the $p_i$ degree two. The weight-zero nine-form part of $C$ acts by an alternating map from $R^1$ to $R^{10}$. This map has odd size five and therefore has a nonzero kernel.

For a primitive occurring direction $\delta$, call $w\in\mathcal W$ isolated when

$$
(\Lambda^{11}V)_{w+k\delta}=0
\quad\text{for every nonzero }k\text{ with }k\delta\in K(\delta).
\tag{3}
$$

By (1), the same shifted weights are absent in degree twenty. Therefore every nonzero-weight component of $C$ acts as zero on $(\Lambda^{11}V)_w$. Its remaining action is precisely the odd alternating map above, and contributes a nonzero kernel vector.

No boundary has a component at $w$. A possible incoming component would have to originate in degree two at $w-k\delta$. For $k=0$, this is impossible because $m(w)=10$. For every allowed nonzero $k$, the set of allowed steps is symmetric under sign, so (3) says that this source weight is absent even in degree eleven. Criterion (1) then excludes it in degree two as well. Thus each isolated old weight gives an independent genuine degree-eleven cohomology class. This argument remains valid if different old weights restrict to the same $S$-character: their original $T$-weight subspaces are distinct, each has zero boundary projection, and each supplies an actual kernel vector.

## Finite census

For each of the $26$ directions with at least two nonzero local components, the executable tests every $w\in\mathcal W$ and every allowed step $k\in\{-2,-1,1,2\}$ using the exact support criterion (1). The [complete JSON record](nonic-corank-one-census.json) retains the canonical direction, its allowed steps, and the isolated count.

In the table, $0,S,L,D$ mean zero, short, long, and double short. A dash means that the direction exceeds the six-form degree bound.

| Local type multiset | Isolated count, spectator 0 | Isolated count, spectator 1 |
| --- | ---: | ---: |
| $00SS$ | 2808 | 2808 |
| $00SL$ | 4032 | 4320 |
| $00SD$ | 3960 | 4536 |
| $00LL$ | 5112 | 5112 |
| $00LD$ | 5040 | 5040 |
| $0SSS$ | 4752 | 5040 |
| $0SSL$ | 5628 | 5628 |
| $0SSD$ | 5640 | 5640 |
| $0SLL$ | 6252 | 6252 |
| $0SLD$ | 6180 | — |
| $0LLL$ | 6696 | — |
| $SSSS$ | 6048 | 6048 |
| $SSSL$ | 6552 | 6552 |
| $SSSD$ | 6480 | — |
| $SSLL$ | 6910 | — |

The minimum is $2808$. The $00SS$ direction with spectator zero permits both $\pm\delta$ and $\pm2\delta$; these additional steps are included in its count. All other rows in this table permit only $\pm\delta$. Therefore

$$
\dim H^{11}(\Lambda V,C\wedge-)\ge2808
\tag{4}
$$

for every coupled coefficient in every family represented by these $26$ types.

## Direction with at most one local component

The remaining six canonical directions are a pure spectator direction; a single short or long local component with spectator component zero or one; and a single double-short component with spectator component one. Each leaves the full rank-two torus on at least three local blocks intact. Its coefficient family is therefore contained in the larger family invariant under those three local tori, with the remaining local block and all spectator variables unrestricted.

The [three-local-torus argument](nonic-wall-character-obstruction.md) gives a uniform bound of $648$ genuine classes in this larger family. Explicitly, choose two double-short weights and one long weight on the three retained blocks. The minimum physical degree is eight, and the complete residual module is

$$
\Lambda(A_{13})\otimes\mathbb C[p]/(p^2),\qquad |p|=2.
$$

The degree-eleven source corresponds to residual degree three, of dimension

$$
\binom{13}{3}+13=299.
$$

Its multiplication pairing with a nine-form is alternating of odd size. There are $3\cdot6^3=648$ distinct retained weights. Their minimum degree eight excludes incoming degree-two vectors. This proves the required bound for the six remaining direction types. A direction introducing no new six-form weight already has the stronger original rank-nine bound of $19440$ genuine classes.

## Uniform raw-kernel bound

The [established filtration certificate](nonic-coupled-filtration.md) supplies a $T$-invariant coupled coefficient with incoming injection

$$
C:\Lambda^2V\longrightarrow\Lambda^{11}V,
\qquad \operatorname{rank}C=\binom{31}{2}=465.
$$

That coefficient belongs to every $B^S$, so incoming rank $465$ holds on a nonempty open subset of each irreducible linear parameter space $B^S$. On this open subset,

$$
\dim\ker(C:\Lambda^{11}V\to\Lambda^{20}V)
=\dim H^{11}+465\ge648+465=1113.
$$

The condition that this kernel have dimension at least $1113$ is determinantal and closed. Since it contains a nonempty open subset of the irreducible space $B^S$, it holds on all of $B^S$. Applying the same argument to (4) gives the stronger uniform raw bound $3273$ for the $26$ multi-local direction types.

This excludes every connected corank-one subtorus of the specified rank-nine torus within the coupled six-form construction. It leaves symmetry breaking by at least two independent directions, other coefficient constructions, and the unrestricted nonic concentration problem unresolved.

## Reproduction

From the repository root:

```sh
uv run --no-project python research/syk-r-charge-concentration-2/work/nonic-corank-one-census.py
```

An optional `--output <path>` writes the record elsewhere. The executable uses only the Python standard library. It performs local monomial enumeration and finite integer weight arithmetic; it does not construct or rank any wall matrix.
