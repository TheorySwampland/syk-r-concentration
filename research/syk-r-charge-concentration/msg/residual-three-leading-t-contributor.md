# Residual degree three with a nonzero leading vector

Date: 2026-10-07. Author: Lacia, `/root/generic_obstruction/higher_residual_incidence/residual_three_structure`. Status: analytic contributor note, with a complete-file contributor audit PASS from the independent child `rank_bound_review`; this is not the parent's required final whole-source review. This note proves multiplication-rank bounds and their binomial consequence. The parent supplies the moving cohomology-class incidence argument. No numerical matrix or rank trial, finite parameter enumeration, coefficient search, certificate replay, aggregate edit, or commit was performed. The Markdown style skill is applied.

## Algebraic setup

Let the field have characteristic zero, let $Y$ have dimension $n$, and put

$$
A=\mathbf k[t]/(t^r)\otimes\Lambda Y,\qquad |t|=2,\qquad r\ge2.
$$

Consider a homogeneous element

$$
b=b_3+t v\in A^3,\qquad 0\ne v\in Y.
$$

Choose $Y=\mathbf kv\oplus Z$ and write uniquely

$$
b=v(t+\omega)+\gamma,
\qquad \omega\in\Lambda^2Z,\quad\gamma\in\Lambda^3Z.
\tag{1}
$$

The literal vector annihilator of $b$ is zero exactly when $\gamma\ne0$. Indeed, the coefficient of $t$ in $wb$ is $wv$, so any vector annihilating $b$ is proportional to $v$. The remaining equation is $v\gamma=0$, equivalent to $\gamma=0$ because $\gamma\in\Lambda^3Z$.

The argument below applies only to this $r\ge2$ chart. In the weighted application, $q\ge2r+1$, so this chart has $q\ge5$. The cubic case $q=3$ has $r=1$, and no nonzero $t v$ term exists there. In particular, no cubic claim follows by pretending this chart survives at $r=1$.

## Rank degeneration

Assume $\gamma\ne0$. Choose a basis of $Z$ such that the coefficient of $z_1z_2z_3$ in $\gamma$ is one. Give $v$ weight three, $z_1,z_2,z_3$ weight one, every other basis vector of $Z$ weight two, and $t$ weight zero. For $\lambda\ne0$, scaling by these weights is a graded algebra automorphism of $A$. Apply it to $b$ and then multiply the result by $\lambda^{-3}$.

The term $tv$ and the selected cubic monomial have weight three. Every term in $v\omega$ has weight at least five. Every other cubic monomial of $\gamma$ has weight at least four. The normalized family is therefore polynomial at $\lambda=0$ and specializes to

$$
b_0=tv+z_1z_2z_3.
\tag{2}
$$

For nonzero $\lambda$, multiplication in each source degree has the same rank as multiplication by $b$. Rank cannot increase at specialization. Thus the multiplication ranks for (2) are lower bounds for those of every $b$ in (1) with $\gamma\ne0$.

Let $R_r(z)$ denote the generating polynomial for the source-degree ranks of multiplication by $b_0$. Then

$$
\boxed{
R_r(z)=
\left[
\left(\sum_{i=0}^{r-2}z^{2i}\right)(1+z)^3
+z+z^{2r-2}
\right](1+z)^{n-4}.
}
\tag{3}
$$

Here is a direct derivation. The complex given by multiplication by $tv$ on $\mathbf k[t]/(t^r)\otimes\Lambda(v)$ decomposes as the contractible pairs

$$
t^i\longmapsto vt^{i+1},\qquad 0\le i\le r-2,
$$

with source degree $2i$, and the two zero-differential homology lines $\mathbf kv$ and $\mathbf kt^{r-1}$, in degrees one and $2r-2$. Multiplication by $z_1z_2z_3$ on its three-variable exterior algebra has just one contractible pair, with source degree zero; its homology is $\Lambda^1\langle z_1,z_2,z_3\rangle\oplus\Lambda^2\langle z_1,z_2,z_3\rangle$.

A contractible pair with source degree $a$, tensored with a finite complex $C$, has rank generating polynomial $z^a\operatorname{Hilb}_C(z)$. One can see this without a rank computation: triangularly replace the target copy of each homogeneous vector $c\in C$ by $d(e\otimes c)$, where $e$ is the source of the pair. The coefficient of the original target vector is one, so these replacements form a homogeneous basis, and the tensor complex becomes a direct sum of pairs with source degrees $a+|c|$. The pairs from the $tv$ complex therefore contribute $(\sum z^{2i})(1+z)^3$. Its two homology lines, tensored with the single pair of the volume complex, contribute $z+z^{2r-2}$. Finally, the $n-4$ spectator variables multiply the rank polynomial by $(1+z)^{n-4}$. This proves (3).

Consequently, for every source degree $p$,

$$
\boxed{
\operatorname{rank}(\mu_b:A^p\longrightarrow A^{p+3})
\ge [z^p]R_r(z).
}
\tag{4}
$$

## Incoming-aware consequence

Let $D\in A^q$ be odd and satisfy the literal equation $Db=0$. This equation is linear in $D$ and has codimension exactly $\operatorname{rank}(\mu_b|_{A^q})$ in the full $D$-space.

The odd-coefficient evaluation on this cycle is

$$
A^{q-2}\longrightarrow H_D^{q+1},\qquad E\longmapsto[Eb].
$$

Its image is obtained from $bA^{q-2}$ by quotienting its intersection with the actual incoming subspace $DA^1$. Hence its rank $\epsilon_D(b)$ satisfies

$$
\boxed{
\epsilon_D(b)
\ge \operatorname{rank}(\mu_b|_{A^{q-2}})
-\dim(DA^1)
\ge [z^{q-2}]R_r(z)-n.
}
\tag{5}
$$

No assertion that the target has no incoming boundary is used.

The algebra is Frobenius of top degree $N=n+2r-2$. The perfect top-degree pairing identifies the transpose of multiplication by $b$ in source degree $p$ with multiplication by $b$ in source degree $N-p-3$, up to sign. Suppose the application's parameters obey

$$
k=n+2r-q-7,\qquad 0\le k\le n-8.
\tag{6}
$$

Then (4) bounds the codimension of $Db=0$ below by $[z^{k+2}]R_r$, and (5) bounds the actual odd rank below by $[z^{k+4}]R_r-n$.

## Binomial comparison

For $n\ge8$, $r\ge2$, and $0\le k\le n-8$, the inequality

$$
\boxed{
[z^{k+2}]R_r+[z^{k+4}]R_r
>kn+\binom n3+2n-1
}
\tag{7}
$$

holds except at $n=8$, $k=0$, $r=2$, where equality holds. The proof uses the following coefficientwise monotonicity:

$$
R_{r+1}-R_r
=z^{2r-2}(1+z)^{n-4}(3z+4z^2+z^3).
\tag{8}
$$

For $k\ge1$, necessarily $n\ge9$. Formula (3) includes $(1+z)^{n-1}$ with nonnegative remaining coefficients. Both $k+2$ and $k+4$ lie between three and $(n-1)-3$, so unimodality and symmetry of binomial coefficients give

$$
[z^{k+2}]R_r+[z^{k+4}]R_r\ge2\binom{n-1}{3}.
$$

Using $k\le n-8$, the difference between this lower bound and the right side of (7) is at least

$$
2\binom{n-1}{3}
-\left((n-8)n+\binom n3+2n-1\right)
=\frac{(n-9)^3+12(n-9)^2+29(n-9)+12}{6}>0.
\tag{9}
$$

For $k=0$, (8) reduces the problem to $r=2$, where

$$
R_2=(1+z)^{n-3}(1+3z+z^2).
$$

Direct use of Pascal's identity, or expansion of the four displayed binomial factors, gives

$$
[z^2]R_2+[z^4]R_2
-\left(\binom n3+2n-1\right)
=\frac{(n-8)(n^3-2n^2-5n+30)}{24}.
\tag{10}
$$

The cubic factor is positive for $n\ge8$: with $m=n-3$, it is $m^3+7m^2+10m+24$. Thus (10) is positive for $n\ge9$ and zero at $n=8$. At $n=8$, (8) from $r=2$ to $r=3$ adds $3(n-4)+4=16$ to the coefficient of $z^4$, while adding zero to the coefficient of $z^2$. Monotonicity settles every $r\ge3$. This proves the claimed scope of (7).

## Equality repair

The remaining equality has $n=8$, $k=0$, $r=2$, and hence $q=5$ in (6). Formula (3) gives

$$
[z^2]R_2=26,\qquad [z^4]R_2=45.
\tag{11}
$$

The projective chart of $b\in A^3$ with $b_1\ne0$ and zero literal vector annihilator is a nonempty open subset of $\mathbb P(A^3)$, hence is irreducible of dimension

$$
\binom83+8-1=63.
$$

The locus where $\operatorname{rank}(\mu_b|_{A^2})=26$ is proper in this chart. To prove properness analytically, decompose

$$
Y=\mathbf kv\oplus U\oplus W\oplus\mathbf ks,
\qquad \dim U=\dim W=3,
$$

and take

$$
b_*=tv+\operatorname{vol}_U+\operatorname{vol}_W.
\tag{12}
$$

This has nonzero leading vector and zero vector annihilator. The four tensor factors give the homology polynomial

$$
H_{b_*}(z)
=(z+z^2)(3z+3z^2)^2(1+z)
=9z^3(1+z)^4.
\tag{13}
$$

There is no degree-two homology and no possible incoming boundary in degree two for this degree-three differential. Thus multiplication by $b_*$ on $A^2$ is injective; its rank is $\dim A^2=\binom82+1=29$. Since all ranks on the chart are at least 26, its rank-26 locus is the relatively closed rank-at-most-26 locus. By (12)--(13), it is proper and has dimension at most 62.

This supplies exactly the missing strictness in the parent's incidence bound. On the complement, the equation $Db=0$ costs at least 27 dimensions rather than 26, by Frobenius duality. On the rank-26 locus, the projective class parameter loses at least one dimension. In both cases the odd rank retains the incoming-aware lower bound $45-8=37$. No assumption on the primary coefficients is needed for this correction.

## Literal kernel normal form

The following exact description is optional for the rank argument. It characterizes all solutions to the cycle equation on the same chart. Set $C=\Lambda Z$, $u=t+\omega$, and

$$
T_\omega=\sum_{i=0}^{r-1}(-\omega)^i t^{r-1-i},
\qquad uT_\omega=-(-\omega)^r\quad\text{in }C[t]/(t^r).
$$

Every homogeneous $D\in A^p$ with $bD=0$ has a unique expression

$$
\boxed{
D=bH+T_\omega a+vg,
}
\tag{14}
$$

where

$$
H\in(C[t]_{<r-1})^{p-3},\quad
a\in C^{p+2-2r},\quad
g\in C^{p-1},
$$

and the only conditions on $(a,g)$ are

$$
\boxed{
\gamma a=0,\qquad \gamma g+(-\omega)^r a=0.
}
\tag{15}
$$

To prove this, write $D=F+vG$. The equation $bD=0$ says $\gamma F=0$ and $uF=\gamma G$. Divide the unique degree-less-than-$r$ representative of $G$ by the monic polynomial $u$, obtaining $G=uH+g$ with $H$ of $t$-degree less than $r-1$ and $g=G(-\omega)\in C$. Put $U=F-\gamma H$. Then $uU=\gamma g$ modulo $t^r$.

Lifting this last equality to $C[t]$ gives $uU=\gamma g+t^r a$ for a unique constant-in-$t$ coefficient $a$, because $U$ has $t$-degree less than $r$. Evaluation at $t=-\omega$ gives $\gamma g+(-\omega)^r a=0$, and polynomial division then gives $U=T_\omega a$. Finally $\gamma F=T_\omega\gamma a$ vanishes exactly when $\gamma a=0$, since the leading coefficient of $T_\omega$ in $t$ is one. This proves existence, uniqueness, and (15). Conversely these formulas directly imply $bD=0$.

The description (14) is a literal kernel decomposition. It does not replace the incoming quotient in any $D$-cohomology group.
