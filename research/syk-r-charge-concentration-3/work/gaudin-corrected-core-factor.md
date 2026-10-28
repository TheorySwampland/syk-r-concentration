# A divisor obstruction to a regular smaller-core factor

Date: 2026-10-28. Status: the corrected pair-normal square and the regular-factorization obstruction below are proved. They exclude a specified nonvanishing-propagating factorization over the local ring of a core collision. They do not exclude a factorization that introduces new collision-singular factors or meromorphic gauges, and they do not determine either determinant constant.

The unit entry was reread in full. The accepted [complete three-site Schur representation](gaudin-three-site-schur.md) is used without changing its coefficients or re-auditing its construction. The argument concerns its fully corrected block, including all inverse variations and source corrections. No finite-instance ranks are used.

## The corrected pair-normal square

Retain $r=p-1\ge2$, a critical core of $n=3r-1$ sites, and

$$
\nu=\binom{3r+1}{r-1},\qquad
d_r=\binom{3r-1}{r-1},\qquad
\kappa_p=\frac1r\binom{3r}{r-1}.
$$

Let $\epsilon$ be the normalized one-site parameter and $\delta,-\delta$ the two old-site weights. Write the accepted Schur square in pair-parity coordinates as

$$
\mathcal S(\epsilon,\delta)=
\begin{pmatrix}
\mathcal S_+(\epsilon)+O(\delta^2)&
\delta\mathcal B(\epsilon)+O(\delta^3)\\
\delta\mathcal C(\epsilon)+O(\delta^3)&
\mathcal S_-(\epsilon)+O(\delta^2)
\end{pmatrix}.
\tag{1}
$$

Here $\mathcal B(\epsilon)$ is the derivative of the entire corrected off-diagonal block. It includes the derivatives of $I^{-1}$, the forced source lift, and every other term in the accepted mixed formula. No raw $\dot H$ block is substituted for it.

The odd source has dimension $d_r$ and the odd target has dimension $d_r-\kappa_p$. Multiply the odd source coordinates by $\delta^{-1}$ and the odd target coordinates by $\delta$. The resulting square has a regular limit

$$
\boxed{
\mathcal A(\epsilon)=
\begin{pmatrix}
\mathcal S_+(\epsilon)&\mathcal B(\epsilon)\\
0&\mathcal S_-(\epsilon)
\end{pmatrix},\qquad
\dim\mathcal A=2\nu.}
\tag{2}
$$

Its diagonal blocks are rectangular. Its determinant is therefore not the product of two diagonal determinants.

The parity rescaling has determinant $\delta^{-\kappa_p}$. The exact determinant in the accepted note consequently gives

$$
\boxed{
\det\mathcal A(\epsilon)
=c_p\,\epsilon^\nu\,
\Delta(a_{\rm core})^{\kappa_p}
\Omega(\epsilon,a_{\rm core}),}
\tag{3}
$$

where $\Omega$ is a nonzero rational factor built from the proved Schur units, nonzero scalar normalizations, $\prod_i a_i^{2\kappa_p}$, and $\prod_i(1-\rho a_i\epsilon)^{\kappa_p}$, with $\rho=p^2/(p+1)$. This extraction does not require maximal rank of either diagonal block.

Equation (2) is the full corrected square to which the obstruction below applies.

## The local ring at a core collision

Choose two core weights and write

$$
a_1=s+t,\qquad a_2=s-t.
$$

Treat $\epsilon,s,a_3,\ldots,a_n$ as generic rational parameters, and work over the discrete valuation ring

$$
\mathcal O=\mathbb C(\epsilon,s,a_3,\ldots,a_n)[t]_{(t)}.
\tag{4}
$$

Its valuation is the order along the generic core reflection divisor $a_1=a_2$. The other differences, the common weight $s$, and the factors $1-\rho a_i\epsilon$ are units there. This is a local statement with $\epsilon$ generic, rather than a claim about the lattice at $\epsilon=0$.

All accepted Schur inverses are units over this local ring. The only coefficient-dependent ambient inverse is $I=M_{\Lambda G}$. To justify its restriction to the divisor, use its accepted forced-kernel witness with $r$ weight-one sites entirely in the critical core, avoiding the chosen colliding sites. Put both chosen core sites and both old pair sites in the weight-zero cluster. There are enough remaining core sites because $3r-3\ge r$ for $r\ge2$.

At this witness the old zero cluster has size $2r+1$, and the same forced-kernel theorem makes $\Lambda G$ invertible. Hence $\det I$ is not identically zero on $a_1=a_2$, so it is a unit at the generic point of that divisor. The witness is used only for this polynomial-open assertion; the other core weights may then be taken generic and nonzero on the divisor.

The primitive elimination block has constant term $-2/p$ times the identity in $\epsilon$. Its determinant is therefore also nonzero on the divisor as a rational function of generic $\epsilon$. The fixed Lefschetz inverses and projectors have no weight poles. Differentiating the inverse uses $-I^{-1}\dot I I^{-1}$ and does not introduce a core-collision pole once $I$ is a unit.

Thus $\mathcal A(\epsilon)$ has entries in $\mathcal O$. If $c_p\ne0$, equation (3) gives

$$
\boxed{v_t(\det\mathcal A)=\kappa_p.}
\tag{5}
$$

This valuation belongs to the corrected block. It is unchanged by its proved unit source and target operations.

## The smaller actual critical map

The smaller critical map on this same core is

$$
M_r:P_r(T_{3r-1})\longrightarrow T_{2r}(T_{3r-1}),
\qquad
u\longmapsto h_ru,
\qquad h_r=\pi_r(W^r).
$$

Its size is $d_r$, and its inherited determinant is

$$
\det M_r=c_r\Delta(a_{\rm core})^{\kappa_r},\qquad
\kappa_r=\frac1{r-1}\binom{3r-3}{r-2}.
\tag{6}
$$

Under the induction hypothesis $c_r\ne0$,

$$
v_t(\det M_r)=\kappa_r.
\tag{7}
$$

The hypothesis is explicit. No nonzero value of $c_r$ is inferred from the present argument.

## No nonvanishing-propagating regular factorization

Consider a proposed factorization that would prove $c_p\ne0$ from $c_r\ne0$ by extracting one or more copies of this smaller actual map, with only regular invertible changes and a regular invertible complement. More precisely, suppose for some integer $s_0\ge1$ there were

$$
P,Q\in\operatorname{GL}_{2\nu}(\mathcal O),\qquad
J\in\operatorname{GL}_{2\nu-s_0d_r}(\mathcal O),
$$

such that

$$
\boxed{
P\mathcal A(\epsilon)Q
=\operatorname{diag}(
\underbrace{M_r,\ldots,M_r}_{s_0\ {\rm copies}},J).}
\tag{8}
$$

Regular unit multiples, transposes, or regular basis reformulations of the copies do not change the argument. Factors depending on generic $\epsilon$ are allowed.

Assume $c_r\ne0$. Equation (8) would force $c_p\ne0$, so (5) and (7) would imply

$$
s_0\kappa_r=\kappa_p.
\tag{9}
$$

Its size would also require

$$
s_0d_r\le2\nu.
\tag{10}
$$

These two conditions are incompatible for every $r\ge2$. The exact ratios are

$$
\frac{\kappa_p}{\kappa_r}
=\frac{3(3r-1)(3r-2)}{2r(2r+1)},
\qquad
\frac{2\nu}{d_r}
=\frac{3r(3r+1)}{(r+1)(2r+1)}.
$$

Their difference is

$$
\boxed{
\frac{\kappa_p}{\kappa_r}-\frac{2\nu}{d_r}
=
\frac{3\bigl[(r-2)(3r+1)(r+1)+4\bigr]}
{2r(r+1)(2r+1)}
>0\qquad(r\ge2).}
\tag{11}
$$

Therefore:

**Regular-factor obstruction.** Under $c_r\ne0$, the fully corrected square (2) admits no factorization (8). In particular one cannot propagate nonvanishing by extracting a single smaller critical determinant, or even several copies fitting inside the square, while using only regular invertible complements and gauges at the core reflection divisor.

This is not an exclusion of every abstract rank-defective equivalence when both constants vanish. The finite valuation argument assumes the nonzero smaller determinant, exactly as a nonvanishing induction would.

## The singular factor a recurrence would have to retain

The obstruction gives a quantitative requirement for any broader recurrence. Keep the gauges $P,Q$ unimodular over $\mathcal O$, but allow a generically invertible complement $J$ with a zero on the divisor. Then any factorization of the form (8) must satisfy

$$
\boxed{v_t(\det J)=\kappa_p-s_0\kappa_r>0}
\tag{12}
$$

whenever its size fits. The strict inequality follows from (11). In particular its required multiplicity is at least

$$
\kappa_p-
\left\lfloor\frac{2\nu}{d_r}\right\rfloor\kappa_r>0.
$$

Alternatively, if $J$ remains a unit but meromorphic gauges are allowed, their determinant valuations must obey

$$
\boxed{v_t(\det P)+v_t(\det Q)
=s_0\kappa_r-\kappa_p<0.}
\tag{13}
$$

Thus at least a net pole must occur in the gauges. A rational equivalence on the distinct-core locus is not ruled out, but it must account for this additional collision behavior.

The already proved ambient inverses and primitive elimination blocks are units at the divisor, so they cannot supply (12) or (13) by themselves. A successful recurrence needs a new collision-singular complementary map or a controlled meromorphic lattice change, together with its actual nonvanishing proof.

## Remaining full-rank question

The corrected pair normal $\mathcal B(\epsilon)$ and both rectangular diagonal blocks in (2) remain the actual full-gap problem. The smaller critical multiplication appears in a raw mixed coefficient, but the corrected square has strictly more core-collision multiplicity per available matrix dimension than any collection of smaller critical blocks with a regular unit complement.

No factorization with the required singular correction, no generic pole dimension, and no recurrence for $c_p$ has been proved. The completed statement is the obstruction (11) on the full corrected block and the exact additional divisor multiplicity or gauge pole that any proposed recurrence must retain.
