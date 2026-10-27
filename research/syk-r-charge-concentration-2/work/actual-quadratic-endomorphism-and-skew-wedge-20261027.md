# Quadratic endomorphism and the skew wedge

Date: 2026-10-27. Author: Lacia research team.

Status: a complete quadratic-endomorphism presentation for the actual full principal kernel, awaiting independent review. Constant quadratic rank-one operators generate every degree-two endomorphism. Their relation space is an explicit alternating image of $\Lambda^{q-2}R$, so quadratic wedges exhaust the skew part. Commutators of degree-one endomorphisms form a proper subspace. Actual skew operators of rank two always exist; a larger unconditional rank floor is therefore unavailable.

The [unit entry](../ENTRY.md) was reread in full. The Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank calculation, or independent recheck of an unchanged theorem is used.

## Actual source and operator

Let $q\ge5$ be odd, $\dim R=3q-2$, $E=\Lambda R$, $S=\operatorname{Sym}(R^*)$, $K=\operatorname{Frac}(S)$, and $x$ the universal vector. Fix a balanced coefficient $\gamma\in E_q$, and put

$$
\Gamma=\gamma\wedge:E_{q-1}\xrightarrow{\sim}E_{2q-1},
\qquad Q=E/(\gamma),\qquad e=2q-2.
$$

Retain the full principal kernel $\mathscr K$, with quadratic generator space

$$
W:=\mathscr K_2\cong Q^e,
\qquad \kappa_u=x\Gamma^{-1}(xu),
$$

and its canonical literal realization $\gamma a=xa=0$. The full $2$-linear resolution, including the scalar quadratic generator, has terms

$$
F_i=S(-i-2)\otimes Q^{e-i},\qquad0\le i\le e.
\tag{1}
$$

Let $B:\mathscr K\otimes\mathscr K\to S(-2)$ be the actual symmetric principal pairing. On a literal section $a$, it satisfies

$$
B(\kappa_v,a)=\operatorname{top}(va),\qquad v\in Q^e.
\tag{2}
$$

Thus each $u,v\in Q^e$ gives a degree-two rank-one operator

$$
R_{u,v}(a)=B(\kappa_v,a)\kappa_u
=\operatorname{top}(va)\kappa_u.
\tag{3}
$$

Its adjoint is $R_{v,u}$.

## The complete quadratic presentation

Top exterior pairing identifies $W$ with $(\operatorname{Ann}(\gamma)^q)^*$. Define

$$
\mu:E_{q-2}\longrightarrow W\otimes W
$$

by interpreting $\mu(c)$ as the map

$$
\boxed{
\operatorname{Ann}(\gamma)^q\longrightarrow Q^e,
\qquad a\longmapsto[ac].
}
\tag{4}
$$

Its associated bilinear form on two literal cycles is, up to the fixed ordering convention,

$$
(a,a')\longmapsto\operatorname{top}(a'ac).
$$

Since $a,a'$ have odd exterior degree $q$, this form is alternating. Hence

$$
\operatorname{im}\mu\subseteq\Lambda^2W.
\tag{5}
$$

**Theorem.** The actual operators (3) induce an exact presentation

$$
\boxed{
E_{q-2}\xrightarrow{\mu}W\otimes W
\xrightarrow{\ R\ }
\operatorname{Hom}^0_S(\mathscr K,\mathscr K(2))
\longrightarrow0.
}
\tag{6}
$$

Injectivity of $\mu$ is not asserted or needed.

Here is the full-resolution calculation. Let $d$ denote the polynomial Koszul differential, viewing tensors in $\Lambda^iR^*\otimes\mathscr K_j$ as maps $E_i\to\mathscr K_j$. A degree-two endomorphism is a tensor

$$
z\in\Lambda^eR^*\otimes\mathscr K_4,
\qquad dz=0,\qquad\gamma z=0.
$$

The $2$-linear resolution gives $z=dY$ for $Y\in\Lambda^{e+1}R^*\otimes\mathscr K_3$. The condition $\gamma z=0$ says $d(\gamma Y)=0$. The relevant off-strand Koszul homology also vanishes, so

$$
\gamma Y=dZ,
\qquad Z\in\Lambda^qR^*\otimes\mathscr K_2.
$$

Conversely, any such $Z$ determines $Y$ uniquely from $\gamma Y=dZ$, because contraction by $\gamma$ is an isomorphism from exterior index $2q-1$ to index $q-1$. Then $z=dY$ is a degree-two endomorphism tensor.

Changing $Y$ by a Koszul boundary $dU$, with $U\in\Lambda^{2q}R^*\otimes\mathscr K_2$, changes $Z$ by a member of $\gamma(\Lambda^{2q}R^*\otimes\mathscr K_2)$, up to the harmless common sign. The other ambiguity is the cycle space $Z_q(\mathscr K)_2$. The same vanishing statements prove that these are the entire kernel. Therefore the endomorphism space is

$$
\frac{\Lambda^qR^*\otimes\mathscr K_2}
{\gamma(\Lambda^{2q}R^*\otimes\mathscr K_2)+Z_q(\mathscr K)_2}.
\tag{7}
$$

The first quotient factor is

$$
\Lambda^qR^*/\gamma\Lambda^{2q}R^*
\cong(\operatorname{Ann}(\gamma)^q)^*
\cong Q^e=W.
$$

The remaining linear-strand cycle space is $Z_q(\mathscr K)_2\cong Q^{q-2}=E_{q-2}$. Its standard cycle sends $a\in E_q$ to $\kappa_{ac}$, and restriction to $\operatorname{Ann}(\gamma)^q$ is precisely (4). This gives the vector-space quotient in (6).

It also gives the stated natural operator, not merely an abstract isomorphism. For the tensor $Z(a)=\operatorname{top}(va)\kappa_u$, one has

$$
Y(w)=\operatorname{top}\bigl(vx\Gamma^{-1}(w)\bigr)\kappa_u,
$$

and hence

$$
(dY)(\theta)=\operatorname{top}(v\kappa_\theta)\kappa_u
=R_{u,v}(\kappa_\theta).
$$

Finally, the relation associated with $c$ acts on a literal section as

$$
a\longmapsto\kappa_{ac}
=x\Gamma^{-1}(xac)=0,
$$

since $xa=0$. This verifies the actual relation map in (6).

## Exhaustion of the skew part

The adjoint involution in (6) is the swap of the two $W$ factors, and (5) puts the full kernel in the alternating part. Consequently

$$
\boxed{
\operatorname{End}^2(\mathscr K)_{\mathrm{sym}}
\cong\operatorname{Sym}^2W,
\qquad
\operatorname{End}^2(\mathscr K)_{\mathrm{skew}}
\cong\Lambda^2W/\operatorname{im}\mu.
}
\tag{8}
$$

In particular, every degree-two skew endomorphism is a constant linear combination of the actual quadratic wedges

$$
\boxed{
a\longmapsto B(v,a)u-B(u,a)v,
\qquad u,v\in\mathscr K_2.
}
\tag{9}
$$

The generators $\mathscr K_2$ span $\mathscr K_K$, whose rank is at least two. Choose $u,v$ independent over $K$. The principal pairing is nondegenerate over $K$, so the two functionals $B(u,-),B(v,-)$ are independent. Operator (9) then has image $Ku+Kv$ and rank exactly two. Thus no assertion that every nonzero actual skew degree-two endomorphism has rank greater than two can hold.

This statement does not assert that an arbitrary operator (9) arises from a prescribed determinant wedge in an actual saturation. Mere factorization through a prescribed actual image also supplies rank-two examples, as shown below.

## Degree-one commutators are insufficient

The [linear-endomorphism theorem](actual-linear-endomorphism-and-rank-three-saturation-20261027.md#every-degree-one-endomorphism) identifies every degree-one endomorphism with $T_c(a)=x\Gamma^{-1}(ca)$ for $c\in E_{q-1}$. These operators are self-adjoint, so their commutators are skew degree-two endomorphisms. They do not span the whole space in (8).

Put

$$
w=\dim E_{q-1},\qquad m=\dim E_{q-2}.
$$

For $n=3q-2$, the consecutive-binomial identities give

$$
\dim W=\dim Q^e
=\binom nq-\binom n{q-2}
=w+m.
$$

Since $\dim\operatorname{im}\mu\le m$, equation (8) gives

$$
\dim\operatorname{End}^2(\mathscr K)_{\mathrm{skew}}
\ge\binom{w+m}{2}-m.
$$

The commutator map has source $\Lambda^2E_{q-1}$, of dimension $\binom w2$. The difference between these bounds is

$$
\boxed{
\binom{w+m}{2}-m-\binom w2
=mw+\binom m2-m>0
\qquad(q\ge5).
}
\tag{10}
$$

Thus commutators of linear endomorphisms form a proper subspace for every balanced coefficient in the stated range. The wedge presentation (8), rather than commutator generation, is the complete actual degree-two classification.

Moreover, since the individual wedges span (8), some individual nonzero wedge lies outside the commutator span. It has generic rank two. Thus even the rank-two skew operators cannot all be expressed as sums of degree-one commutators.

## Factorization through the same actual image

Fix an actual map $\beta:\mathscr K\to N$, where $N$ is the saturation of $b\mathscr K$ inside $S\otimes\widehat B$, and assume $h=\operatorname{rank}N\ge2$. Constant functionals from $\widehat B^*$ span $N_K^*$ over $K$. Choose two such functionals $F,G$ whose restrictions are independent, and put

$$
u=\alpha\beta^*F\in\mathscr K_2,
\qquad v=\alpha\beta^*G\in\mathscr K_2,
$$

where $\alpha:\mathscr K^*\cong\mathscr K(2)$ is principal self-duality. In multiplier notation these are the actual sections $u=\kappa_{bF}$ and $v=\kappa_{bG}$. They are independent over $K$.

The alternating map

$$
\chi_{F,G}:N\longrightarrow N^*,
\qquad n\longmapsto G(n)F-F(n)G
$$

produces

$$
\boxed{
\alpha\beta^*\chi_{F,G}\beta(a)
=G(\beta a)u-F(\beta a)v
=B(v,a)u-B(u,a)v.
}
\tag{11}
$$

This is a skew degree-two operator of generic rank two, factoring through the same actual $b$. Thus neither a rank floor nor the requirement of factorization through $\beta$ alone excludes it.

The determinant origin remains an additional condition. For example, when $h=4$ and $\det N=S(-3)$, the saturation construction would require an alternating map of the specific form

$$
\chi(n)(n')=\det(z,p,n,n'),
\qquad z\in N_1,\quad p\in P_2,
$$

with the actual linear section and actual quadratic image section retained. The existence of (11) does not supply this factorization or a linear lift $z$. More generally, a rank-two class in $\Lambda^2\mathscr K_2/\operatorname{im}\mu$ is not, merely from its generic rank, proved to have a constant decomposable representative in $\Lambda^2\mathscr K_2$.

## The minimal clearing lift is primitive

Retain $h=4$, $\det N=S(-3)$, and assume the actual Gram map is generically nondegenerate. Its determinant has degree two. The [projection and orthogonal divisor separation](actual-linear-saturation-and-gram-residue-20261027.md#separation-of-the-two-determinants) then gives $P^{**}=N$: the projection factor is constant, while the orthogonal factor still has positive even degree.

For a hypothetical $0\ne z=xc\in N_1$, let $d_z$ be its minimal Gram-residue denominator. The [actual residue lift](actual-linear-saturation-and-gram-residue-20261027.md#a-linear-vector-has-a-genuine-residue) gives

$$
d_z\mid\Delta_b,\qquad e_z:=\deg d_z\in\{1,2\},
\qquad k_z\in\mathscr K_{e_z+1},\qquad
\beta k_z=d_z z,
\qquad k_z\in\alpha\beta^*(N^*).
\tag{12}
$$

Here the last inclusion is understood with the principal shift by two. This actual polynomial vector $k_z$ is primitive: its components have no common nonconstant factor.

First, $z=xc$ is primitive. Its linear coefficient span is $Rc$, whose dimension is at least $n-2q=q-2>1$. A common nonconstant factor of a linear vector would make that coefficient span one-dimensional. Suppose now that an irreducible polynomial $f$ divides every component of $k_z$. Since $\beta$ is constant and $z$ is primitive, equation (12) forces $f\mid d_z$. Saturation of the principal kernel inside $S\otimes A$ gives $k_z/f\in\mathscr K$.

Under principal self-duality, $\alpha^{-1}(k_z/f)$ is a polynomial functional on $\mathscr K$ that vanishes on $\ker\beta$: its multiple by $f$ already does so. It therefore descends to a functional on $P$. Every such functional extends uniquely to $P^{**}=N$, or equivalently $\operatorname{Hom}_S(P,S)=\operatorname{Hom}_S(N,S)$. Thus $\alpha^{-1}(k_z/f)=\beta^*\nu$ for a polynomial $\nu\in N^*$. Applying the actual Gram map gives

$$
\Psi_b\nu=(d_z/f)z,
$$

with the same shifts as in (12). This contradicts minimality of $d_z$. Hence no such $f$ exists.

Consequently a surviving linear section requires a primitive actual quadratic or cubic principal vector whose projection by $b$ acquires the scalar factor $d_z$. Dividing that factor does not yield a polynomial principal lift of degree one. This is an additional constraint on the determinant-origin problem, not an exclusion of the required primitive lift.

The remaining saturation question must therefore retain this specific determinant origin in addition to the actual $\beta$. The classification and primitive-lift constraint supply no higher-rank saturation exclusion, projected $9\rho$ bound, or new RC range.
