# Conditional square concentration of the imaginary current

Status: the squared imaginary current concentrates uniformly on any exponentially large family of vectors chosen independently of its incident quartic coefficients. Its conditional mean is exactly scalar, and its squared norm on every such vector is $1+O(N^{-1/2})$ with exponentially small failure. The statement does not extend to vectors selected after those coefficients are revealed. This supplies the square estimate used in a bounded polynomial dressing calculation; it does not prove exact-state ETH. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The inputs are the retained [cubic norm bound](cubic-coupling.md), the [sharp cubic coefficient inequality](cubic-coefficient-norm.md), and the exact Wick calculation in [fixed-probe-current-noise.md](fixed-probe-current-noise.md). No computation or prior diagnostic was rerun.

## Statement

Let $G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I$, $M=\binom N4$, and fix two distinct Majorana labels $a,b$. Put

$$
X_a=\frac{i\sqrt N}{2}\,\frac{[\gamma_a,G]}2,
\qquad
X_b=\frac{i\sqrt N}{2}\,\frac{[\gamma_b,G]}2,
\qquad
Y=\frac{[X_a,X_b]}{2i}.
$$

All three operators are Hermitian. Let $g_{\rm inc}$ contain the Gaussian coefficients of quartets meeting $\{a,b\}$, and let $\mathcal U_N$ be any family of unit vectors independent of $g_{\rm inc}$, possibly selected using the cavity coefficients and additional independent randomness. Assume $|\mathcal U_N|\le e^{\kappa N}$ for a fixed $\kappa$.

Write $t_N=\mathbb E\tau(Y^2)$. The exact finite-size formula in the cited current-noise note gives

$$
t_N=1-\frac9N+O(N^{-2}).
$$

For every fixed $b>0$, there is $C_{\kappa,b}$ such that, conditionally on the family,

$$
\boxed{\quad
\Pr\left[
\max_{\phi\in\mathcal U_N}
\left|\|Y\phi\|^2-t_N\right|
>\frac{C_{\kappa,b}}{\sqrt N}
\,\middle|\,\mathcal U_N\right]
\le C e^{-bN}.
\quad}
\tag{1}
$$

The constants do not depend on the cavity realization or the chosen vectors. The same event may be intersected with the existing complex Gram event, which gives $\max_{\phi\in\mathcal U_N}|\langle Y\rangle_\phi|=O(N^{-1})$ at the same probability scale.

## The operator mean is scalar

The trace formula has the stronger operator form

$$
\boxed{\mathbb E_{\rm inc}Y^2=t_NI.}
\tag{2}
$$

Expand $Y^2$ into words of four Gaussian-linear currents. Each word contains two occurrences of root $a$ and two of root $b$. In a Gaussian Wick pairing, each quartet support occurs evenly. The Clifford support of the resulting word is the symmetric difference of these four quartet supports together with the two copies of each root. It is therefore empty. Every paired word is a scalar multiple of the identity, including coincident quartets. Its scalar coefficient is determined by normalized trace, proving (2). This argument does not assume independence of $X_a$ and $X_b$; their shared quartet coefficients are retained.

Since $Y$ depends only on $g_{\rm inc}$, (2) holds conditionally on the independent cavity. In particular $\mathbb E_{\rm inc}\|Y\phi\|^2=t_N$ for every fixed conditional vector $\phi$.

## A norm event with a stronger Gaussian tail

The coefficient of every cubic monomial in $X_a$ has magnitude normalization

$$
\frac{\sqrt N}{2\sqrt M}
=\binom{N-1}{3}^{-1/2}.
$$

Thus its marginal law is a normalized Gaussian cubic on the $N-1$ labels other than $a$. The mean norm is uniformly bounded. For a direct reduction to the retained even-label cubic theorem, let $Q$ be a normalized cubic on all $N$ labels. The contractive projection

$$
\frac{Q-\gamma_aQ\gamma_a}{2}
$$

retains exactly its cubic terms omitting $a$. Multiplying it by $\sqrt{N/(N-3)}$ gives the law of $X_a$, up to harmless coefficient signs. Hence the retained bound for $\mathbb E\|Q\|^2$ gives $\mathbb E\|X_a\|\le C_0$ uniformly in $N$. The same holds for $b$.

The sharp deterministic cubic inequality gives, for two coefficient vectors $g,h$,

$$
\|X_a(g)-X_a(h)\|+
\|X_b(g)-X_b(h)\|
\le\frac{C}{N}\|g-h\|_2.
\tag{3}
$$

Here the coefficient vector is the shared incident vector; no independent-copy replacement is made. In particular each operator norm is $C/N$-Lipschitz. Gaussian concentration around its bounded mean implies that a fixed sufficiently large $B$ gives the common event

$$
\mathcal D_B=\{\|X_a\|\le B,\ \|X_b\|\le B\},
\qquad
\Pr(\mathcal D_B^c)\le C e^{-cN^2}.
\tag{4}
$$

This is a property of the incident coefficients alone. Integrating the same tail shows that $X_a,X_b$, and consequently $Y$, have bounded operator moments of every fixed order.

## Lipschitz extension and the family union

For a fixed unit vector $\phi$, put $f_\phi(g)=\|Y(g)\phi\|^2$. On $\mathcal D_B$, $\|Y\|\le B^2$. For $g,h\in\mathcal D_B$, expand the difference of the two commutators and use (3):

$$
\|Y(g)-Y(h)\|
\le B\bigl(\|X_a(g)-X_a(h)\|+
\|X_b(g)-X_b(h)\|\bigr)
\le\frac{C_B}{N}\|g-h\|_2.
$$

It follows that

$$
|f_\phi(g)-f_\phi(h)|
\le\frac{L_B}{N}\|g-h\|_2
\qquad(g,h\in\mathcal D_B),
\tag{5}
$$

with a constant independent of $\phi$. Extend $f_\phi$ from this set by the nonnegative McShane extension

$$
F_\phi(g)=\inf_{h\in\mathcal D_B}
\left(f_\phi(h)+\frac{L_B}{N}\|g-h\|_2\right).
$$

This agrees with $f_\phi$ on $\mathcal D_B$ and is globally $L_B/N$-Lipschitz. Since $0\in\mathcal D_B$ and $f_\phi(0)=0$,

$$
0\le F_\phi(g)\le\frac{L_B}{N}\|g\|_2.
$$

The incident coefficient dimension is $O(N^3)$, so $\mathbb EF_\phi^2=O(N)$. The preceding fixed-moment bound gives $\mathbb Ef_\phi^2=O(1)$. Cauchy–Schwarz on the exceptional set in (4), together with (2), therefore yields the uniform mean comparison

$$
|\mathbb EF_\phi-t_N|
\le C\sqrt N\,e^{-c'N^2}.
\tag{6}
$$

Gaussian concentration now gives

$$
\Pr\left[|F_\phi-\mathbb EF_\phi|>u\right]
\le2\exp\left(-\frac{N^2u^2}{2L_B^2}\right).
\tag{7}
$$

Condition on $\mathcal U_N$, choose $u=C_{\kappa,b}/\sqrt N$, and take the union of (7) over at most $e^{\kappa N}$ vectors. The one common exceptional event (4) is added once, not separately for each vector. Its probability and the bias (6) are negligible at this scale. This proves (1).

The proof uses a single incident Gaussian draw throughout. The vectors must be fixed under that conditioning; an incident-dependent dressing changes that hypothesis even if its polynomial degree and operator norm remain bounded.
