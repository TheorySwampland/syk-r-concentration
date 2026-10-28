# Projection loss controlled by the vector annihilator

Date: 2026-10-28. Status: the whole-source projection-loss bound and its maximal-annihilator consequence are proved. A rank gap for every nondecomposable source remains unproved.

The remaining two-carrier source lies in $E_{p-1}$, with $p=2s$. Its loss of rank under division by $D=L^s$ is constrained by its actual vector annihilator. This excludes the entire maximal-annihilator nondecomposable family for $s\ge3$, in every relative position with respect to $D$. It does not assume that all low-rank forms belong to this family.

## Whole-source loss bound

Let $\dim W=N=3p+2$, $p=2s\ge4$, and let $D=L^s$ be a symplectic power. For $0\ne z\in E_{p-1}$ put

$$
A_z=\{v\in W:vz=0\},\qquad a=\dim A_z,
$$

$$
r_{\rm raw}(z)=\dim(zE_{p+1}),\qquad
r_D(z)=\dim\bigl((zE_{p+1}+(D)_{2p})/(D)_{2p}\bigr).
$$

The central Lefschetz map

$$
D:E_{p+1}\xrightarrow{\sim}E_{2p+1}
\tag{1}
$$

is an isomorphism, while multiplication by $D$ on $E_p$ is injective.

**Theorem.** For every nonzero $z$, without a genericity assumption,

$$
\boxed{
\dim(zE_{p+1}\cap DE_p)\le\binom{N-a}{p-a},
\qquad
r_D(z)\ge r_{\rm raw}(z)-\binom{N-a}{p-a}.}
\tag{2}
$$

If $z\gamma=Dh$, then for every $v\in A_z$,

$$
D(vh)=vDh=vz\gamma=0.
$$

Equation (1) gives $vh=0$. Choose a basis $v_1,\ldots,v_a$ of $A_z$. A form annihilated by wedging with each basis vector is divisible by their product, so

$$
h\in v_1\cdots v_a E_{p-a}.
$$

This space has dimension $\binom{N-a}{p-a}$. Injectivity of $D:E_p\to E_{2p}$ proves (2).

The bound concerns the actual Lefschetz quotient. Replacing its intersection by zero would not be justified, and the term in (2) can be large when $a$ is small.

## The maximal-annihilator nondecomposable family

Every $z$ factors as

$$
z=\eta\wedge\omega,
\qquad \eta=v_1\cdots v_a,
\qquad \omega\in\Lambda^{p-1-a}(W/A_z),
$$

with no vector annihilator left in $\omega$. Thus a nondecomposable $z$ has $a\le p-3$: a residual one-form would supply another annihilating vector. If $a=p-3$, the residual is a two-form of rank at least four.

Put $H_p=\binom{2p+2}{p}$. For this entire family,

$$
\boxed{
r_D(z)\ge
\left(3+\frac2{p+1}\right)H_p-\binom{2p+5}{3}.}
\tag{3}
$$

Indeed $W/A_z$ has dimension $M=2p+5$. A two-form of rank at least four degenerates to one of rank four, so the ordinary exterior multiplication rank is bounded below by that rank-four value. On its four-dimensional symplectic support, wedge multiplication by the two-form has ranks $1,4,1$ in input degrees $0,1,2$. Tensoring with the remaining exterior algebra gives

$$
\begin{aligned}
r_{\rm raw}(z)
&\ge\binom{2p+1}{p+1}
+4\binom{2p+1}{p}
+\binom{2p+1}{p-1}\\
&=\left(3+\frac2{p+1}\right)H_p.
\end{aligned}
$$

Here the degeneration is used only for the raw wedge rank, which is invariant under all changes of basis on the quotient. The actual relative position of $D$ is then retained through the universal bound (2). Substituting $a=p-3$ into that bound proves (3).

## Exclusion from the actual remaining profile

For every even $p\ge6$,

$$
\boxed{\binom{2p+5}{3}<\frac9{25}H_p.}
\tag{4}
$$

Since $p\ge6$, $H_p\ge\binom{2p+2}{5}$. Moreover

$$
\frac{\binom{2p+2}{5}}{\binom{2p+5}{3}}
=\frac{(2p-1)(2p-2)}{20}
\frac{2p+2}{2p+5}\frac{2p+1}{2p+4}\frac{2p}{2p+3}
\ge\frac{1001}{340}>\frac{25}{9}.
$$

Every displayed factor increases with $p$, and the last strict inequality is $9009>8500$. This proves the uniform scalar inequality (4).

Combining (3)--(4),

$$
\boxed{r_D(z)>\frac{66}{25}H_p\qquad(p\ge6,\ a=p-3).}
\tag{5}
$$

The surviving actual two-carrier profile in [low-overlap-carrier.md](low-overlap-carrier.md) requires $r_D(z)<66H_p/25$. Therefore, for $s\ge3$, every remaining nondecomposable first source must satisfy

$$
\boxed{\dim\operatorname{Ann}_1(z)\le p-4.}
\tag{6}
$$

The decomposable family was already excluded uniformly in that note. Equation (6) removes the closest nondecomposable family with a maximal common exterior factor, in all symplectic relative positions.

## Remaining gap

The bound (3) alone does not decide the endpoint $p=4$. It also does not establish a rank gap for forms with smaller vector annihilator. For those forms, the possible intersection term in (2) is larger, and an ordinary exterior rank lower bound cannot simply be transferred through $D$.

In particular, no assertion is made that a source of rank below $66H_p/25$ must have a large common factor or a bounded secant representation. Such a theorem would be the missing whole-source classification, not a consequence of the one-channel reduction. A normal-cone argument would also need to retain the full Grassmannian tangent directions and the actual quotient correction; nonisotropic decomposable forms already share the minimum rank, so the closed isotropic orbit alone does not describe the minimum locus.

The contribution here is the general inequality (2) and its actual, all-relative-position consequence (5). No finite exterior instance, numerical rank certificate, or unrelated operator-family cutoff is used.

## Subsequent result

The full projected gap left open here, in the research range $p=2s\ge4$, $N=3p+2$, and $D=\omega^s$, is subsequently established in [grassmannian-normal-gap.md](grassmannian-normal-gap.md). Together with the actual carrier incidence, that theorem injects the full source after each fixed two-carrier quotient. A common base open for finitely many carrier tests then gives vanishing of the coefficient-linear universal response. [principal-order-descent.md](principal-order-descent.md) gives an alternative proof of the universal-response conclusion without using the new rank-gap theorem. Both new derivations await separate independent review. The argument above is unchanged; general pencil/global-section descent and universal RC remain open.
