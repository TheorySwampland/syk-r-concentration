# Pfaffian compound action

Date: 2026-10-28. Status: the actual odd-star kernel criterion and factorable-matrix obstruction below are proved. Generic injectivity for independent two-form entries, simultaneously in all compound degrees, remains unresolved.

The unit [entry](../ENTRY.md) was reread during this continuation. The accepted [Gaussian normal form](pfaffian-third-residual.md) identifies the remaining antidiagonal kernel with
$\operatorname{Tor}_1^R(Q_k,H_\eta)_{q+1+k}$.
This note works with the actual $\eta$ module and actual even multipliers. No finite parameter rank calculation, independent audit, RESULT edit, or commit is used.

## Target and safe input

Let $q=2h+1\ge5$, $\dim W=2q+3$, and let $\eta\in\Lambda^qW$ be full generic. Put

$$
M=H_\eta(W),\qquad
R=\mathbb C[b_{ij}],
\qquad
b_{ij}\text{ acts on }M\text{ by }\beta_{ij}\wedge-.
$$

For $1\le k\le h$, the target is

$$
\operatorname{Tor}_1^R(Q_k,M)_{q+1+k}=0,
\qquad
Q_k=\operatorname{coker}(\Lambda^k b),
\tag{1}
$$

with the shift convention in the Gaussian note. The natural scalar compound-kernel image is already zero in this degree; (1) is entirely the new kernel caused by the exterior action.

The [central even theorem](central-even-injection.md) supplies, for any fixed maximal-rank two-form $\beta$, injection
$\beta:M^b\to M^{b+2}$ for all $b\le q$ on one generic open set of $\eta$. The [square theorem](central-even-square.md) additionally supplies
$\beta^2:M^{q-1}\to M^{q+3}$ for odd $q\ge7$.

The actual generic annihilator identity $E_W^{\ge q}M=0$, scoped in [the generator note](generic-generator-gap.md), also implies the finite Loewy bound

$$
(b_{ij})^{h+1}M=0.
\tag{2}
$$

This is an assertion about the actual $R$-action, not flatness. It does not bound the higher repair operations obtained by transferring the $\eta$ differential, because those operations contain intervening homotopies.

## Exact odd-star criterion

Fix $\beta$ for which

$$
f=\beta\wedge-:A:=M^q\longrightarrow B:=M^{q+2}
$$

is injective. Choose $2h$ further actual two-forms $a_i,b_i$ and consider the odd alternating matrix on variables $(x_1,y_1,\ldots,x_h,y_h,z)$ with equations

$$
\begin{aligned}
\beta y_i+a_i z&=0,\\
-\beta x_i+b_i z&=0,\\
-\sum_i a_i x_i-\sum_i b_i y_i&=0.
\end{aligned}
\tag{3}
$$

All source variables belong to $A$, and every equation belongs to $B$. This is a specialization of the actual $q\times q$ two-form matrix.

Let $\rho:B\to B/f(A)$ be the quotient and define

$$
D=\bigcap_{i=1}^h
\ker(\rho a_i:A\to B/f(A))
\cap
\ker(\rho b_i:A\to B/f(A)).
\tag{4}
$$

For $z\in D$, the expressions $f^{-1}(a_i z)$ and $f^{-1}(b_i z)$ are uniquely defined. Define the actual curvature map

$$
\kappa:D\longrightarrow B,
\qquad
\kappa(z)=
\sum_{i=1}^h
\left[a_i f^{-1}(b_i z)-b_i f^{-1}(a_i z)\right].
\tag{5}
$$

Then

$$
\boxed{\ker\Omega_{\mathrm{star}}\cong\ker\kappa\subseteq D.}
\tag{6}
$$

Indeed, the first two equations of (3) uniquely force
$x_i=f^{-1}(b_i z)$ and $y_i=-f^{-1}(a_i z)$, and the last equation is exactly $\kappa(z)=0$.

The value of $\kappa$ lies in a specified actual kernel:

$$
\boxed{
\beta\kappa(z)=0
\quad\text{in }M^{q+4}.}
\tag{7}
$$

This follows because the even multipliers commute:
$\beta a_i f^{-1}(b_i z)=a_i b_i z$ and
$\beta b_i f^{-1}(a_i z)=b_i a_i z$.

Thus the odd amplification requires both simultaneous projected divisibility (4) and the curvature test (5). Injection of the one multiplier $f$ does not imply either condition has trivial kernel. If choices of the actual forms made $\ker\kappa=0$ uniformly in $q$, this would supply an actual witness for generic matrix injectivity at $k=1$. Such choices have not been constructed here.

## A uniform nonflat obstruction to factorable matrices

Take any scalar alternating matrix $A_0$ of size $q$ and rank $q-1$, with null vector $u_0$, and specialize

$$
\Omega=A_0\,\beta.
\tag{8}
$$

Then

$$
\Lambda^k\Omega=(\Lambda^kA_0)\,\beta^k,
$$

so the actual compound kernel always contains

$$
\boxed{
u_0\wedge\Lambda^{k-1}(U/\mathbb Cu_0)
\otimes M^{q+1-k}.}
\tag{9}
$$

This is an actual cohomological kernel for full generic $\eta$, not just an ambient exterior kernel. When $\beta^k$ is injective in that degree, (9) is the whole kernel, and its dimension is

$$
\binom{q-1}{k-1}\dim M^{q+1-k}.
\tag{10}
$$

In particular, the one-form theorem gives (10) for $k=1$ and every odd $q\ge5$. The square theorem gives it for $k=2$ and every odd $q\ge7$.

For every $1\le k<h$, the source in (9) is nonzero. Its degree $b=q+1-k$ lies strictly above the lower endpoint $(q+3)/2$ and is at most $q$. If $b<q$, there is no incoming boundary and

$$
\dim M^b\ge
\binom{2q+3}{b}-\binom{2q+3}{b+q}>0.
$$

For $b=q$, subtracting the one-dimensional incoming image still leaves the positive bound
$\binom{2q+3}{q}-\binom{2q+3}{3}-1$.
No assertion about the tied endpoint $k=h$ is needed.

Because the scalar compound-kernel image vanishes at this first-wall degree, (9) consists entirely of new classes in the Tor term (1). Thus even a two-form satisfying the established central injection and square injection can produce nonzero compound Tor after the factorable odd-matrix specialization.

This does not show nonvanishing for independent generic two-form entries, and it does not show survival in the full Pfaffian complex after its other maps and repairs. It rules out proving (1) from the one-multiplier Lefschetz properties alone.

## Remaining actual obligation

For independent two-form entries, the star criterion reduces $k=1$ to a concrete problem about the module quotient $M^{q+2}/\beta M^q$ and its shared repair map. The scalar matrix identity, scalar Pfaffian adjugate, and finite Loewy bound do not evaluate that map.

A potentially useful stronger input would be an exact low-degree description of the ambient compound kernel after substituting generic actual two-forms. It would isolate the remaining $\eta$-boundary preimages in small exterior degrees. No such ambient exactness theorem has been proved here, and it cannot be replaced by the scalar compound resolution.

For $k\ge2$, the target remains the actual Tor vanishing in (1), with all $k$ retained. Neither a proof of simultaneous generic vanishing nor a uniform generic nonzero class is obtained in this checkpoint.
