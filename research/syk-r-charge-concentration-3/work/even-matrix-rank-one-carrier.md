# Vanishing of the actual even-matrix rank-one carrier

Date: 2026-10-28. Status: the odd-principal joint injection and the resulting vanishing of the bare carrier system below are proved for every odd $q\ge11$. The proof uses the accepted raw spin-kernel theorem, its exact grading, actual spectator extension, and rank openness. It does not assert polynomial Pfaffian generation, invert an exterior matrix, or settle the unrestricted universal-complex problem. The new argument has not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The full independent actual two-form entries and the same actual $\eta$ are retained. No finite $(q,N)$ enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## The carrier system

Put

$$
q=2h+1\ge11,\qquad
\dim W=2q+3=4h+5,\qquad
U=\mathbf k^{2h}.
$$

Let $\eta\in\Lambda^qW$ be full generic, and let $B$ be the full independent alternating $2h\times2h$ matrix of actual two-forms on $W$. Every entry is

$$
B_{ij}=\sum_\alpha B_{ij,\alpha}t_\alpha,
\qquad t_\alpha\in\Lambda^2W,
$$

with independent scalar coefficients for every $i<j$ and every label $\alpha$. Set $M=H_\eta(W)$ and let $P_B$ be the polynomial ring in these scalar coefficients over the generic $\eta$ coefficient field.

The given data are

$$
b\in U\otimes(P_B)_m\otimes M^{q-1},
\qquad
c(v)\in U\otimes(P_B)_{m-1}\otimes M^{q-3},
$$

where $v\in U^*$ is a scalar coordinate vector and $c(v)$ is homogeneous quadratic in those scalar coordinates. They satisfy

$$
\boxed{
Bc(v)=v(v^{\mathsf T}b),
\qquad v^{\mathsf T}c(v)=0
\quad\text{for every scalar }v.
}
\tag{1}
$$

The two source degrees and the first target degree in (1) are below $q$. Their representatives are therefore unique literal exterior forms. In particular the actual equations used here include

$$
\eta c(v)=0,
\qquad
Bc(v)=v(v^{\mathsf T}b)
\quad\text{as literal exterior identities}.
\tag{2}
$$

The coordinates of $v$ are auxiliary scalars. They are not exterior vectors in $W$.

## Exact odd-matrix degree from the saved spin theorem

Put

$$
n=q-2=2h-1.
$$

The accepted first assertion of [spin-compound-product-kernel.md, equation (1)](spin-compound-product-kernel.md) gives an actual odd $n\times n$ two-form matrix $\Omega_0$ on a space $W_0$ of dimension $2n+3$ such that

$$
\boxed{
\ker\bigl(\Omega_0:\mathbf k^n\otimes\Lambda^{n-1}W_0
\longrightarrow\mathbf k^n\otimes\Lambda^{n+1}W_0\bigr)
=\mathbf k P,
}
\tag{3}
$$

where $P\ne0$ is its actual maximal-Pfaffian vector, whose components have exterior degree $n-1$.

We also need the lower-degree statement for this same witness. Its precise shifts follow from the actual Pfaffian resolution: the matrix source term has physical generator shift $n+1$, and the preceding scalar term has shift $2n$. Thus a raw matrix kernel at exterior source degree $d$ has total resolution degree

$$
D=d+n+1,
$$

and its ambiguity beyond the Pfaffian image is the second Tor group. The [all-channel second-Tor gap](spin-body-tor.md), equation (22), is

$$
\operatorname{Tor}_2=0\quad(D<2n+2)
$$

in these renamed parameters. At $d=n-1$, one has $D=2n$, and the incoming scalar term has body degree zero, giving exactly (3). For $d<n-1$, that incoming body degree is negative and the same Tor gap gives

$$
\boxed{\ker\Omega_0|_{\Lambda^dW_0}=0\quad(d<n-1).}
\tag{4}
$$

This uses the accepted actual raw kernel and grading, not a scalar alternating matrix substituted for exterior multiplication.

## Four spectators preserve the one-dimensional kernel

Enlarge the body by four spectator directions:

$$
W=W_0\oplus S_4,
\qquad \dim S_4=4,
\qquad \dim W=2n+7=2q+3.
$$

Keep the entries of $\Omega_0$ in $\Lambda^2W_0$. The exterior decomposition

$$
\Lambda^{n-1}W
=\bigoplus_{j=0}^{4}
\Lambda^jS_4\otimes\Lambda^{n-1-j}W_0
$$

is preserved by its matrix action. The $j=0$ summand has kernel $\mathbf kP$ by (3); every other summand has zero kernel by (4). Therefore the same actual odd matrix on the enlarged body satisfies

$$
\boxed{\ker\Omega_0|_{\Lambda^{n-1}W}=\mathbf kP.}
\tag{5}
$$

No additional spectator component of that source degree is suppressed.

## The actual eta-cycle condition kills the Pfaffian direction

Choose a nonzero component $P_i\in\Lambda^{n-1}W$ of $P$. There is a form $\eta_0\in\Lambda^{n+2}W$ such that

$$
\eta_0P_i\ne0.
\tag{6}
$$

Indeed, choose a nonzero exterior monomial coefficient of $P_i$ and wedge with an $(n+2)$-monomial on complementary basis vectors. There are enough complementary vectors because $(n-1)+(n+2)=2n+1\le2n+7$. The coefficient of their union has exactly the chosen nonzero coefficient, so it cannot cancel.

Consequently the literal joint map

$$
\mathcal J_{\eta,\Omega}:\mathbf k^n\otimes\Lambda^{n-1}W
\longrightarrow
\bigl(\mathbf k^n\otimes\Lambda^{n+1}W\bigr)
\oplus
\bigl(\mathbf k^n\otimes\Lambda^{2n+1}W\bigr),
$$

$$
z\longmapsto(\Omega z,\eta z)
\tag{7}
$$

is injective at the actual witness $(\eta_0,\Omega_0)$. Its kernel is contained in the line (5), and (6) removes that line.

**Theorem.** On one nonempty open of the full independent actual $\eta$ and odd-matrix coefficients,

$$
\boxed{
\Omega z=0,\quad\eta z=0,\quad
z\in\mathbf k^n\otimes\Lambda^{n-1}W
\quad\Longrightarrow\quad z=0.
}
\tag{8}
$$

**Proof.** A full-column-rank minor of (7) is nonzero at the witness. It is therefore a nonzero polynomial on the full actual coefficient space, and its nonvanishing defines the required open. Expanding this minor in the matrix coefficients also gives a nonempty $\eta$ open on which it remains a nonzero matrix-coefficient polynomial. Thus (8) is valid after fixing generic $\eta$ and then taking the full independent odd-matrix coefficient field. $\square$

In the original degrees, (8) is joint injection for an odd matrix of size $q-2$ on literal $\eta$-cycles of degree $q-3$, with target degree $q-1$. Both degrees are below $q$, so no incoming $\eta$ boundary changes this interpretation.

## Every principal deletion of the full even matrix

For each auxiliary coordinate $i$, delete row and column $i$ from the full even matrix $B$, obtaining the odd matrix $B_{\widehat i}$ of size $n=2h-1$.

The projection from the full independent coefficient space $(\eta,B)$ to $(\eta,B_{\widehat i})$ is surjective. Pulling back the nonempty open in (8) therefore gives a nonempty open for that deletion. Their intersection over all $2h$ indices is nonempty, because the full coefficient parameter space is irreducible.

Thus on one actual open, with the same $\eta$ and the same full even matrix, all implications

$$
\boxed{
B_{\widehat i}z=0,\quad\eta z=0,
\quad\deg_Wz=q-3
\quad\Longrightarrow\quad z=0
}
\tag{9}
$$

hold simultaneously. Separate witness choices certify separate nonzero minors; the finite intersection does not require one specially constructed even matrix to realize all spin witnesses at once.

## Vanishing of the carrier

**Theorem.** On the common actual coefficient open just constructed, every carrier system (1)--(2) has

$$
\boxed{b=0.}
\tag{10}
$$

With the accepted even-matrix injection in degree $q-3$, or the stated uniqueness of the carrier, it also has $c(v)=0$ for every $v$.

**Proof.** Substitute the scalar basis vector $v=e_i$. The second equation of (1) gives $c_i(e_i)=0$. The rows other than $i$ in the first equation give

$$
B_{\widehat i}\,c_{\widehat i}(e_i)=0.
$$

All these entries are literal $\eta$-cycles by (2), so (9) forces $c_{\widehat i}(e_i)=0$. Hence $c(e_i)=0$. The remaining row of $Bc(e_i)=e_i b_i$ now gives $b_i=0$. This holds for every $i$, proving (10).

Afterwards $Bc(v)=0$ for every $v$. The previously established even-matrix lower-degree injection removes $c(v)$; equivalently zero is the unique carrier for the now-zero right side. $\square$

The proof of $b=0$ uses only the cycle condition on $c$. The cycle condition on $b$ is consistent with the interface but is not needed to kill its coordinates. No inverse of $B$, and no inverse of an exterior two-form, occurs.

## Coefficient field and polynomial scope

The open conditions above first prove the assertion over the scalar fraction field of the independent coefficients. Passing from a principal odd matrix to the full even coefficient field is a field extension by the remaining independent coefficients, so the joint injection is preserved.

For fixed generic $\eta$, the below-$q$ cycle spaces are finite-dimensional vector spaces over its coefficient field, and their polynomial extensions by $P_B$ are free. Localization in the scalar $B$ coefficients is therefore faithful. Vanishing of polynomial $b,c$ after localization implies their original polynomial vanishing.

The same conclusion holds with arbitrary polynomial dependence on the full $\eta$ coefficients: the literal below-$q$ cycle spaces are submodules of free exterior modules over the full coefficient domain, hence torsion-free. Localization in both scalar coefficient families again detects zero. The proof imposes no upper bound on coefficient degree and works simultaneously for every $m$.

This argument does not identify the unlocalized raw odd-matrix kernel with the polynomial module generated by its Pfaffian vector. That generation assertion is unnecessary here: the actual joint $(\Omega,\eta)$ map is injective on a nonempty open, and torsion-freeness is used only to return a zero section from the scalar fraction field.

## Interface consequence

The bare even-matrix carrier system furnished by the full-label descent is therefore zero for every odd $q\ge11$ and every coefficient degree. Any further use of this vanishing must retain the exact descent map from the original universal-complex section to $b$ and its accompanying repairs. The present theorem proves the carrier statement itself; it does not independently identify every original section with that carrier or remove auxiliary sectors outside this interface.
