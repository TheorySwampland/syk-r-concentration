# Exact zero divisors for decomposable Lefschetz multiples

Date: 2026-10-28. Status: the colon identity is proved uniformly, together with exclusion of this whole source family from the remaining rank band. It does not establish a rank gap for arbitrary nondecomposable sources.

Large loss under division by $D$ can occur in the actual problem. The general annihilator loss bound is attained by every decomposable Lefschetz multiple, including families with an exponentially large loss. Their raw multiplication rank grows enough to keep their projected rank outside the remaining two-carrier band. A full gap theorem therefore needs coupled control of raw rank and the actual $D$ colon, rather than a blanket small-loss assertion.

## Exact colon

Put $p=2s\ge4$, $N=3p+2$, and $D=L^s$ on the symplectic space $W$. Fix

$$
0\le j\le s-1,\qquad
a=p-1-2j,\qquad
0\ne\eta\in\Lambda^aW\text{ decomposable},
\qquad z=L^j\eta.
$$

Let $A\subset W$ be the supporting $a$-plane of $\eta$. No isotropy assumption is imposed on $A$.

**Theorem.** The vector annihilator of $z$ is exactly $A$, and

$$
\boxed{
\{h\in E_p:Dh\in zE_{p+1}\}
=\eta E_{2j+1}.}
\tag{1}
$$

Consequently

$$
\boxed{
\dim(zE_{p+1}\cap DE_p)=\binom{N-a}{2j+1}.}
\tag{2}
$$

For the vector annihilator, multiplication by $L^j$ is injective on $E_{a+1}$ because $a+1+j=p-j\le N/2$. Hence $vz=0$ if and only if $v\eta=0$, namely $v\in A$.

If $Dh=z\gamma$, wedging by any $v\in A$ and using the central isomorphism $D:E_{p+1}\to E_{2p+1}$ gives $vh=0$. Thus $h$ is divisible by $\eta$, proving one inclusion in (1). Conversely, for every $\beta\in E_{2j+1}$,

$$
D(\eta\beta)=z\,(L^{s-j}\beta),
$$

and the coefficient on the right has degree $2(s-j)+2j+1=p+1$. This proves the other inclusion. Since $D:E_p\to E_{2p}$ is injective, (2) follows.

Thus the projection-loss upper bound from [first-source-rank-gap.md](first-source-rank-gap.md) is sharp on every one of these families, not only on decomposable $z$.

## Exponential loss with a large surviving rank

At $j=s-1$, one has $z=vL^{s-1}$ and $a=1$. Formula (2) gives the exact loss

$$
\dim(zE_{p+1}\cap DE_p)=\binom{N-1}{p-1}.
\tag{3}
$$

Nevertheless its projected rank is

$$
\boxed{r_D(vL^{s-1})=\binom Np.}
\tag{4}
$$

To prove this, choose $W=\langle v,w\rangle\oplus V$ symplectically. Modulo $v$, the form $L$ becomes the nondegenerate $L_V$ on $V$, with the extra radical variable $w$. Multiplication by $L_V^{s-1}$ is injective on

$$
E_{p+1}(V\oplus\mathbb Cw)
=E_{p+1}V\oplus wE_pV:
$$

the first block is a central Lefschetz isomorphism and the second lies in the injective range. Therefore $r_{\rm raw}(z)=\binom{N-1}{p+1}$. Subtracting (3) gives

$$
\binom{3p+1}{p+1}-\binom{3p+1}{p-1}
=\binom{3p+2}{p},
$$

which proves (4).

This example rules out an argument claiming that all nondecomposable sources lose only the forced subspace $zW$, or only polynomially many dimensions, under division by $D$. The relevant colon in (1) can be exponentially larger.

## The whole family lies outside the remaining band

For fixed $j$, consider the family $L^j\eta$ over the full Grassmannian of decomposable $a$-forms. The rank-drop locus of its actual multiplication into $T=(E/(D))_{2p}$ is closed and symplectic-invariant. Multiplication by $L^j$ is injective in degree $a$, so this is a well-defined projective family. A nonempty rank-drop locus contains a Borel-fixed plane; since $a<N/2$, that plane is the isotropic highest plane.

The exact all-level theorem in [base-extraction-rank.md](base-extraction-rank.md) therefore gives

$$
\boxed{r_D(L^j\eta)\ge R_j,}
\tag{5}
$$

where $R_j$ is the first-slot highest-source rank and $R_{j+1}>R_j$.

For $p\ge6$, the $j=1$ form has vector annihilator dimension $p-3$, so the all-relative-position theorem in [first-source-rank-gap.md](first-source-rank-gap.md) gives

$$
R_1>\frac{66}{25}\binom{2p+2}{p}.
$$

Equations (5) and strict monotonicity imply the same inequality for every $j\ge1$ and every decomposable $\eta$ in the family.

At $p=4$, the only positive level is the terminal level $j=s-1$. Formula (4), together with the accepted uniform binomial inequality $\binom Np>4\binom{2p+2}{p}$, supplies the same strict bound. No finite exterior matrix is involved.

**Corollary.** Every nondecomposable source of the form $L^j\eta$, with $j\ge1$ and $\eta$ decomposable, is excluded from the remaining actual two-carrier rank band for every $s\ge2$.

This does not exclude arbitrary sums of different Lefschetz components. Such a sum is not required to retain the rank of any one of its components, and its colon need not have the form (1).

## Remaining coupled problem

For a general first source $z$, the exact projection loss is the dimension of

$$
\mathcal N_z={h\in E_p:Dh\in zE_{p+1}\},
$$

because $D:E_p\to E_{2p}$ is injective. The forced subspace $zW$ lies inside $\mathcal N_z$, but (1)--(3) show that it need not exhaust it.

The universal next-rank gap would require a bound on

$$
r_{\rm raw}(z)-\dim\mathcal N_z
$$

for every remaining nondecomposable $z$. The present argument identifies and excludes one entire family that saturates the maximal annihilator-based loss estimate. It does not prove that every large-loss form belongs to that family, nor that small projected rank forces a large vector annihilator. Those are the unproved structural steps needed to finish the whole-source two-carrier problem.

## Subsequent result

The full projected gap left open here, in the research range $p=2s\ge4$, $N=3p+2$, and $D=\omega^s$, is subsequently established in [grassmannian-normal-gap.md](grassmannian-normal-gap.md). Together with the actual carrier incidence, that theorem injects the full source after each fixed two-carrier quotient. A common base open for finitely many carrier tests then gives vanishing of the coefficient-linear universal response. [principal-order-descent.md](principal-order-descent.md) gives an alternative proof of the universal-response conclusion without using the new rank-gap theorem. Both new derivations await separate independent review. The argument above is unchanged; general pencil/global-section descent and universal RC remain open.
