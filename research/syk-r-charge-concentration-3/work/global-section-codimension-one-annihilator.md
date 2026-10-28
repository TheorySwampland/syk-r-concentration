# Raw closure when a codimension-one annihilator has two response outputs

Date: 2026-10-28. Status: the exact commutator reduction below is proved. It makes a codimension-one common annihilator raw-closed if the complementary generator has at least two independent quadratic responses. The actual coefficient-plane theorem then excludes that case. A single response output remains a precisely stated exception.

The unit [entry](../ENTRY.md) was reread in full. The proof uses the saved [coefficient action](pencil-generator-constraint.md), [degree-three quotient](global-section-two-level-closure.md), and [coefficient-plane theorem](global-section-pencil-bundle.md), without re-review. No finite parameter instance or numerical rank calculation is used.

## The full actual pencil and its common annihilator

Fix the actual base and write

$$
\mathbb K=\mathbf k(a_i,b_i),\qquad S=\mathbb K[x,y],
\qquad N=xA+yB,
$$

$$
K_j=\ker(N:P\otimes S_j\to\bar T\otimes S_{j+1}),
\qquad Q_j=K_j/(xK_{j-1}+yK_{j-1}).
$$

The actual common-column open has $K_0=0$, hence $Q_1=K_1$. The commuting raw operators

$$
\mathscr D_i=y\partial_{a_i}-x\partial_{b_i}
$$

induce coefficient-field-linear maps $D_i:Q_j\to Q_{j+1}$. Define the intrinsic common annihilator

$$
Z=\bigcap_i\ker(D_i:K_1\to Q_2).
\tag{1}
$$

Assume $Z\ne0$ and $\dim(K_1/Z)=1$. Choose a rational complement $K_1=Z\oplus\mathbb K u$ and put

$$
q_i=D_i u\in Q_2.
\tag{2}
$$

The dimension of their span is independent of the chosen complement and its nonzero normalization.

## The exact commutator on the lower terms

Choose a rational basis $z_1,\ldots,z_d$ of $Z$. Since every $D_i$ kills $Z$, there are binary linear forms $a_{i,ba},\ell_{i,a}\in S_1$ with

$$
\mathscr D_i z_a
=\sum_b a_{i,ba}z_b+\ell_{i,a}u.
\tag{3}
$$

All coefficients may depend rationally on the actual first layers. The exact quotient from [global-section-two-level-closure.md](global-section-two-level-closure.md), equation (7), is

$$
S_1K_2/S_2K_1\simeq S_1\otimes_{\mathbb K}Q_2.
\tag{4}
$$

Apply $\mathscr D_i$ to (3) with index $j$. Derivatives of the scalar coefficients multiply elements of $K_1$ and lie in $S_2K_1$. Terms obtained by differentiating a $z_b$ also lie in $S_2K_1$, because $D_i z_b=0$. The only surviving term in (4) is $\ell_{j,a}q_i$. Raw commutativity therefore gives the exact identity

$$
\boxed{\ell_{j,a}q_i-\ell_{i,a}q_j=0
\quad\text{in }S_1\otimes Q_2.}
\tag{5}
$$

No derivative of a rational coefficient was omitted: those terms have been placed in the specified denominator $S_2K_1$.

If two $q_i,q_j$ are independent, (5) forces $\ell_{i,a}=\ell_{j,a}=0$. Pairing any further index with one nonzero $q_i$ then forces every $\ell_{k,a}=0$. Thus

$$
\boxed{\dim\operatorname{span}\{q_i\}\ge2
\quad\Longrightarrow\quad
\mathscr D_i Z\subseteq xZ+yZ\text{ for all }i.}
\tag{6}
$$

Leibniz extends the statement from the chosen basis to every rational section of $Z$.

## Actual coefficient-plane exclusion

The space $Z$ in (1) is invariant under a change of ordered basis of the same coefficient pencil. This can be read directly from the response description: a source lies in $Z$ exactly when its two endpoint coefficient evaluations lie in the actual joint-column image for every coefficient direction. Simultaneously changing the two endpoint bases and the two pencil maps preserves that condition.

Thus (6) supplies both hypotheses required for the proper-subspace version of the coefficient-plane theorem: raw closure and intrinsic pencil-basis covariance. That theorem constructs a nonzero full coefficient-linear universal syzygy from any nonzero such $Z$, using the actual bad-pair codimension greater than two. The completed universal-linear vanishing excludes it.

**Theorem.** On the common actual generic base open, a nonzero codimension-one common annihilator (1) necessarily has

$$
\boxed{\dim\operatorname{span}\{D_i u\}=1.}
\tag{7}
$$

The dimension cannot be zero, since then $Z=K_1$. Hence there are nonzero factors $\alpha\in K_1^*$, $\lambda\in\mathcal A^*$, and $q\in Q_2$ such that

$$
\boxed{D_\theta k=\alpha(k)\lambda(\theta)q
\quad(k\in K_1,\ \theta\in\mathcal A).}
\tag{8}
$$

Here $\ker\alpha=Z$, and $\lambda$ annihilates every ineffective actual coefficient direction and the two pencil directions $a,b$. The socle identification in [pencil-generator-constraint.md](pencil-generator-constraint.md), equations (5)--(8), translates (8) into the same three-factor statement for the actual corrected response $\Gamma_k$, up to its fixed harmless sign.

## The exact single-output exception

Normalize $u$ so that $\alpha(u)=1$ and write $q_i=\lambda_iq$. Equation (5) then gives one binary linear form $\ell_a\in S_1$ for each $z_a$ such that

$$
\mathscr D_i z_a
\equiv\lambda_i\ell_a u\pmod{S_1Z}.
\tag{9}
$$

This does not make $Z$ raw-closed unless all $\ell_a$ vanish. The same distinction is retained under rational changes of basis.

Commutativity on minimal generators also gives

$$
\lambda_jD_iq=\lambda_iD_jq.
$$

Choosing an index with $\lambda_j\ne0$ supplies a class $q'\in Q_3$ with

$$
\boxed{D_iq=\lambda_iq'.}
\tag{10}
$$

Further induced actions have the analogous one-direction cyclic form. This is a statement about the minimal-generator quotient. It does not remove the raw mixing in (9), identify a raw-flat representative, or produce a global source section.

## The first-rank-one branch at the remaining source size

Now let the full $K_1$ have dimension $p+3$ and let the complete first rank be $R=1$. Since $1<p$, the constant-first-kernel theorem makes the complete first kernel a fixed invisible space $Z_c$ of dimension $p+2$.

The common annihilator $Z$ contains $Z_c$. It cannot equal all of $K_1$, by the completed entire-zero-action exclusion. Hence $Z=Z_c$ has codimension one. The theorem therefore applies: any surviving first-rank-one branch must have the full three-factor response (8), with the same actual base and pencil directions retained.

This is a genuine additional restriction on that branch. It does not yet exclude a moving Cartan kernel on its fixed invisible $(p+2)$-space, or the one-output raw mixing in (9). The previously saved lower-rank ledger and the exact second obstruction must still be used for that remaining question.

No RESULT edit or commit was made.
