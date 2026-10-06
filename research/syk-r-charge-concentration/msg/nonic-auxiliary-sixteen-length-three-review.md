# Nonic auxiliary sixteen length-three review

Date: 2026-10-06. Contributor: Lacia. This independent review validates the length-three condition proposed by the parent investigator. It is analytic and uses no numerical rank search.

## Statement

Let $\dim X=16$, and take actual exterior forms $\rho\in\Lambda^5X$, $\sigma\in\Lambda^7X$, and $\tau\in\Lambda^9X$. The required map at relative degree five is

$$
\begin{aligned}
J_3:\Lambda^5X\oplus\Lambda^3X\oplus X&\longrightarrow\Lambda^{14}X\oplus\Lambda^{12}X\oplus\Lambda^{10}X,\\
(\alpha,\beta,\gamma)&\longmapsto
(\tau\wedge\alpha,\ \sigma\wedge\alpha+\tau\wedge\beta,\ \rho\wedge\alpha+\sigma\wedge\beta+\tau\wedge\gamma).
\end{aligned}
$$

Its injectivity locus is a nonempty Zariski open in the full coefficient space. The argument below uses accepted quintic GCW at $N=16$ and nonic GCW at $N=16$, both within the accepted ranges recorded in the [input guide](../input/README.md).

## Product condition

Quintic GCW supplies a form $\rho$ for which

$$
L_\rho:\Lambda^2X\longrightarrow\Lambda^7X
$$

is injective: degree two is strictly below $(16-5)/2=11/2$, and there is no incoming differential. Top-wedge duality identifies the transpose of this map with

$$
L_\rho:\Lambda^9X\longrightarrow\Lambda^{14}X.
$$

Indeed, for $a\in\Lambda^2X$ and $b\in\Lambda^9X$, $(\rho\wedge a)\wedge b=a\wedge(\rho\wedge b)$ because $a$ has even degree. Thus the latter map is surjective. The dimensions are $120\to11440$ for the injection and $11440\to120$ for its transpose.

Fix a nondegenerate symplectic bivector $\omega\in\Lambda^2X$. Surjectivity gives an actual nine-form $\tau$ such that

$$
\rho\wedge\tau=\omega^7.
$$

Symplectic Lefschetz gives the isomorphism $L_\omega^7:X\to\Lambda^{15}X$. Consequently the condition

$$
L_{\rho\wedge\tau}:X\xrightarrow{\sim}\Lambda^{15}X
$$

holds on a nonempty Zariski open of $\Lambda^5X\times\Lambda^9X$: the defining determinant is a polynomial in the actual coefficients of both forms, and the preceding construction supplies a point where it is nonzero.

## Simultaneous condition

Two further conditions define nonempty Zariski opens in the same irreducible pair space:

* Quintic GCW at $N=16$ gives $\ker(L_\rho:\Lambda^5X\to\Lambda^{10}X)=\mathbb C\rho$. Here degree five is below $11/2$, and the incoming image is exactly $L_\rho(\Lambda^0X)=\mathbb C\rho$.
* Nonic GCW at $N=16$ gives injectivity of $L_\tau:\Lambda^3X\to\Lambda^{12}X$. Here degree three is below $(16-9)/2=7/2$, and there is no incoming differential.

For the first statement one may explicitly require $\rho\ne0$ and rank $\binom{16}{5}-1$; the universal identity $\rho^2=0$ bounds the rank above by this value. Thus the condition is genuinely open. Each single-factor open pulls back to a nonempty open in the pair space. Irreducibility ensures that these two opens and the product open have nonempty intersection. There is no need to establish nonic injectivity inside the specific affine fiber $\{\tau:\rho\tau=\omega^7\}$ used to witness the product open.

## Kernel elimination

Choose $(\rho,\tau)$ in that intersection and set $\sigma=0$. If $J_3(\alpha,\beta,\gamma)=0$, its second row and nonic injectivity give $\beta=0$. Wedge the last row on the left with $\rho$:

$$
0=\rho\wedge(\rho\wedge\alpha+\tau\wedge\gamma)
=(\rho\wedge\tau)\wedge\gamma.
$$

The product isomorphism forces $\gamma=0$. The last row now says $\rho\wedge\alpha=0$, so $\alpha=c\rho$. The first row says $c\tau\wedge\rho=-c\rho\wedge\tau=0$. The product form is nonzero, hence $c=0$. This proves injectivity.

The specialization $\sigma=0$ proves nonemptiness of the full rank open without restricting the eventual common tuple. The cubic coefficient $\Psi$ is absent from a length-three string and may be arbitrary. This review establishes only the length-three condition; the length-four condition and the complete dimension-41 assembly require separate arguments.
