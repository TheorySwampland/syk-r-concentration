# The actual output space in the minimal rank-two response

Date: 2026-10-28. Status: the complete elementary upper-rank-two matrix classification, the graded purity argument, the density constraints on the affine constant, and the common two-dimensional actual output conclusion below are proved. The contraction equality classification is used from [shadow-space-equality.md](shadow-space-equality.md). The first corank is arbitrary; it is not set to one. No generic global section or RC conclusion is inferred from the matrix normal forms.

The unit [entry](../ENTRY.md) was reread in full. The same actual base, joint-column quotient, and compatible first constant are retained. No finite parameter instance or numerical rank certificate is used. The proof of the matrix classification below is included, so no maximality or reducedness hypothesis is imported from a classification theorem.

## Dense compatible source incidence

Put $p=2s\ge4$ and let $K\subseteq K_1$ be a fixed coefficient-field source subspace. Write

$$
h=\dim K,\qquad
\Phi_\tau=c+E_\tau:K\longrightarrow V,
\qquad R=\operatorname{rank}_{\mathrm{gen}}\Phi_\tau=2p-1,
\qquad f=h-R\ge1.
\tag{1}
$$

Assume that the projective source image of the first-compatible incidence over the maximal-rank omitted open is dense in $\mathbb P(K)$, and that the generic actual coefficient response has rank two:

$$
\Gamma_k:\mathcal A\longrightarrow\mathcal R=\bar T^2/JP,
\qquad
E_k(\tau)(v)=\Gamma_k(v\tau),
\qquad \operatorname{rank}\Gamma_k=2\text{ generically}.
$$

The actual rank gap gives $\operatorname{rank}E_k\ge2p-1$ for a rank-two response. Extending any chosen kernel vector locally inside the constant-rank first kernel gives the tangent inclusion $\operatorname{im}E_k\subseteq\operatorname{im}\Phi_\tau$. Density therefore implies

$$
\operatorname{rank}E_k=2p-1,
\qquad -c(k)\in\operatorname{im}E_k
\quad\text{for generic }k\in K.
\tag{2}
$$

The first-compatible incidence has dimension $\dim\mathcal E+f-1$. Its generic source fiber has dimension $\dim\mathcal E-R$, giving the same identity $h=R+f$. In particular, the hypotheses do not force $h=2p$; that equality holds only when $f=1$.

## Graded purity before the equality theorem

Let $L\subseteq E_p^*\oplus(E_{p+1}^*)^2\oplus E_{p+2}^*$ be the two-dimensional row space of a rank-two response with contraction shadow $2p-1$. Project it to the three noncritical slots, and let $r_N$ be the dimension of that projection.

If $r_N=1$, the kernel is a nonzero critical line whose shadow has dimension at least $p$. This shadow lies in the kernel of the projection of the full shadow to the noncritical omitted slots. The projected noncritical line has shadow dimension at least $p+1$. Therefore the full shadow has dimension at least $2p+1$, a contradiction.

If $r_N=2$, encode the noncritical row space by

$$
(\lambda_b,\lambda_c,\lambda_d)
\longmapsto e\wedge\lambda_b+f\wedge\lambda_c+\lambda_d
\in\Lambda^{p+2}(W^*\oplus\mathbf ke\oplus\mathbf kf).
$$

Every monomial of this encoding has at most one auxiliary factor and hence at least $p+1$ factors from $W^*$. Degenerate this two-dimensional space by a diagonal one-parameter subgroup with distinct exterior-monomial weights to a monomial coordinate plane. Contraction by vectors of $W$ is equivariant, so its shadow dimension cannot increase in the limit. Each of the two distinct limiting monomials has at least $p+1$ distinct $W$-deletions, and their deletion families meet in at most one monomial. The limiting shadow, and hence the original one, has dimension at least $2(p+1)-1=2p+1$, again a contradiction.

Thus $r_N=0$: the row space is entirely critical. The degree-$p$, two-dimensional case of the [contraction equality theorem, equation (1)](shadow-space-equality.md) now applies. It puts $L$ in $\Lambda^pH$ for a $(p+1)$-plane $H$. Two independent $p$-forms in this space have supports meeting in a $(p-1)$-plane, so the exact actual row shape is

$$
\boxed{
\operatorname{im}\Gamma_k^*
=\rho_k\wedge\operatorname{span}\{a_k,b_k\},
\quad\rho_k\in\Lambda^{p-1}R_k\setminus0,
\quad \dim R_k=p-1,
}
\tag{3}
$$

with $a_k,b_k$ independent modulo $R_k$. This proves the graded critical forcing before using the ungraded exterior equality classification. The common-row reduction below uses (3) explicitly.

## An upper-rank-two matrix classification with zero blocks retained

**Theorem.** Over an infinite field of characteristic zero, a linear matrix space of upper rank two is contained, after constant invertible row and column operations, in at least one of the following forms:

* A common image of dimension at most two.
* A common row space of dimension at most two.
* A $(1,1)$ compression: matrices supported on one fixed row and one fixed column.
* A zero extension of the full $3\times3$ alternating space.

The fourth case is needed only when none of the preceding cases applies. Common zero rows and columns are retained as zero extensions, and the statement does not assume that the original space is maximal.

**Proof.** If the upper rank is at most one, the usual two-tensor argument gives a common image line or common row line. Otherwise choose a member of rank two and put it in the form

$$
M_0=\begin{pmatrix}I_2&0\\0&0\end{pmatrix}.
$$

Write every other member as $M=\begin{pmatrix}A&B\\C&D\end{pmatrix}$. The Schur complement of $M_0+tM$ must vanish identically. Expanding at $t=0$ gives

$$
D=0,\qquad CB=0,\qquad CAB=0.
\tag{4}
$$

Polarization gives $C(M)B(N)+C(N)B(M)=0$ for every pair of members. If some $B$ has rank two, the corresponding $C$ is zero and this polarized identity makes every $C$ zero. This is the common-image case. If some $C$ has rank two, every $B$ is zero, giving the common-row case.

Assume both block spaces are nonzero and have upper rank one. A linear rank-one matrix space has either a common image line or a common row line; this follows because two independent image factors and two independent row factors would have a rank-two sum.

If the $B$ space has a common image line $\mathbf kb_0$, (4) makes every $C$ kill $b_0$. The middle space has dimension two, so $C=c(M)\gamma_0$ with one fixed row $\gamma_0$ annihilating $b_0$. The identity $CAB=0$ then forces $\gamma_0A(M)b_0=0$ for every $M$. In bases $b_0=e_1$, $\gamma_0=e_2^*$, every full matrix is supported on its first row and its second column, which is a $(1,1)$ compression. A common row for the $C$ space reduces to the same case.

The remaining possibility is

$$
B(M)=b(M)\beta_0,\qquad C(M)=c_0\gamma(M),
$$

where $b$ and $\gamma$ have two-dimensional images, while $\beta_0,c_0$ are fixed nonzero factors. All matrices are now supported in one $3\times3$ block. The equation $\gamma(M)b(M)=0$ and its polarization imply that $\gamma$ kills $\ker b$ and descends to a nonzero alternating map on the two-dimensional image of $b$. After normalization,

$$
\gamma(M)=b(M)^{\mathsf T}J,
\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

For $M\in\ker b$, the identity $CAB=0$ polarized against arbitrary members says that $A(M)$ is scalar. Splitting off these scalar terms, write $A=aI+\widetilde A(b)$ with $\widetilde A$ linear in $b$. The remaining identity is

$$
b^{\mathsf T}J\widetilde A(b)b=0.
$$

Thus $\widetilde A(b)b$ is proportional to $b$; coprimeness of the two coordinates of $b$ makes the proportionality factor linear. After absorbing that scalar term into $a$, each row of $\widetilde A(b)$ annihilates $b$, so $\widetilde A(b)=c\,\gamma(b)$ for one fixed column $c$.

Subtracting $c$ times the last row from the first two rows leaves

$$
\begin{pmatrix}aI_2&b\\b^{\mathsf T}J&0\end{pmatrix}.
$$

Multiplying the first two rows by $J$ turns this into an alternating $3\times3$ matrix. The original member $M_0$ supplies the scalar parameter independently of the two coordinates of $b$, so this genuine exceptional image is the full three-dimensional alternating space. A proper subspace of that alternating space has at most two parameters and is already contained in a $(1,1)$ compression. This proves the theorem. $\square$

Apply the theorem to the actual linear image $\Gamma(K)$. Its upper rank is two because the generic rank is two and rank bounds are closed. The row and column operations only identify intrinsic linear subspaces: every coefficient functional is then interpreted back in the original actual coefficient space, and the multiplication maps $F_\theta$ are unchanged. The source kernel $Z=\ker\Gamma$ has not been removed or identified with a first-compatible kernel.

## What density says about the source kernel

For every $z\in Z$, vary a generic source by $k+tz$. Its response and free image are unchanged. Applying (2) on the resulting source line gives

$$
\boxed{
c(Z)\subseteq\mathcal I,
\qquad
\mathcal I=\bigcap_{k\text{ generic}}\operatorname{im}E_k.
}
\tag{5}
$$

Thus the fixed first-compatible subspace is $Z_c=Z\cap\ker c$. One must not replace it by $Z$ unless $c(Z)=0$ has actually been proved. If $m=\dim\Gamma(K)$, the elementary source count is

$$
\dim Z_c=h-m-\operatorname{rank}(c|_Z)\le f,
\qquad R\le m+\operatorname{rank}(c|_Z).
\tag{6}
$$

All projections of $c$ outside the span of the relevant actual free images vanish by (2) and density. This observation justifies the tensor projections used next.

## The genuine alternating exception is impossible

In the genuine exceptional case, $\Gamma(K)$ is the full $3\times3$ alternating space, with possible common zero rows and columns. Its nonzero rank-two output planes run through every two-plane in one fixed three-dimensional output space. Their intersection is zero. Equation (5) therefore gives $c(Z)=0$.

Both $E_\tau$ and $c$ factor through the three-dimensional quotient $K/Z$. Hence $\operatorname{rank}\Phi_\tau\le3$, contradicting $R=2p-1\ge7$.

This argument does not assume $f=1$. It also does not apply indiscriminately to a proper subspace of the alternating space: such a subspace belongs to an earlier compression class, which is handled separately.

## A genuine compression reduces to two output dimensions

A $(1,1)$ compression can be written

$$
\Gamma_k=q_0\otimes\lambda(k)+q(k)\otimes\lambda_0,
\tag{7}
$$

with fixed $q_0,\lambda_0$, allowing a scalar multiple of $\lambda_0$ in $\lambda(k)$. Project the output modulo $\mathbf kq_0$, and write $\bar q(k)$ for the projected linear map. Let $U_0=\operatorname{im}(\tau\mapsto\lambda_0(v\tau))\subseteq W^*$.

Density gives

$$
\bar c(k)\in\bar q(k)\otimes U_0
\quad\text{for generic }k.
$$

If $\dim\bar q(K)\ge2$, linearity forces $\bar c(k)=\bar q(k)\otimes u_0$ for one fixed $u_0\in U_0$. To verify this familiar pointwise-dependence assertion, first vary a source inside $\ker\bar q$ and use two independent output values to show that $\bar c$ kills that kernel. On the quotient, compare two independent vectors and their sum; their second tensor factors must agree.

The projected first equation becomes

$$
\bar q(k)\otimes\bigl(u_0+f_{\lambda_0}(\tau)\bigr)=0.
$$

The fixed nonzero coefficient functional $\lambda_0$ has a nonzero free polarization, so the parenthesized vector is nonzero for generic $\tau$. The entire generic first kernel would lie in the fixed proper space $\ker\bar q$, contradicting density of its source image and the generic response rank two.

Therefore $\dim\bar q(K)\le1$. The total common output in (7) has dimension at most two. Generic rank two makes it exactly two. This compression reduction does not require the detailed equality input (3).

## A common row plane has only one remaining degeneracy

Suppose the matrix classification gives a fixed common row plane. Under (3), choose its basis as

$$
\lambda_1=\rho\wedge a,\qquad
\lambda_2=\rho\wedge b,
\qquad \rho\in\Lambda^{p-1}R_0,\quad\dim R_0=p-1,
$$

where $a,b$ are independent modulo $R_0$. Write

$$
\Gamma_k=q_1(k)\otimes\lambda_1+q_2(k)\otimes\lambda_2.
\tag{8}
$$

Modulo $R_0$, its free response is

$$
E_\tau(k)\bmod R_0
=\ell(\tau)W(k),
\qquad
W(k)=q_1(k)\otimes a+q_2(k)\otimes b,
$$

where $\ell(\tau)=\pm\rho(\tau_a)$ is one nonzero scalar linear functional. The remaining free image is $\operatorname{span}(q_1(k),q_2(k))\otimes R_0$. This gives its exact dimension $1+2(p-1)=2p-1$.

Density makes the projected constant pointwise proportional to $W(k)$. If $\dim W(K)=\dim\Gamma(K)\ge2$, linearity gives $c\bmod R_0=c_0W$ for one scalar $c_0$. For generic $\tau$, the projected first equation then forces $W(k)=0$, hence $\Gamma_k=0$, for every first-compatible source. This contradicts density and the generic response rank two.

Thus the only remaining common-row possibility is

$$
\boxed{\Gamma_k=\alpha(k)\Gamma_0,}
\tag{9}
$$

where $\Gamma_0$ is one fixed rank-two map and $\alpha\in K^*$ is nonzero. This image also has a common output space of dimension two.

The affine constant in this degeneracy has an exact description. Put $S=\operatorname{im}E_{\Gamma_0}$, of dimension $R=2p-1$, and $Z=\ker\alpha$. Density puts $c(K)\subseteq S$ and forces

$$
c(Z)=S.
\tag{10}
$$

If the image were proper, projection to $S/c(Z)$ would force every generic first-compatible source into $Z$, contradicting density. Thus $Z_c=\ker(c|_Z)$ has dimension $f-1$. Choose a linear section $z:S\to Z$ of $c$ and normalize $k_*$ by $\alpha(k_*)=1$, $c(k_*)=0$. The full first kernel is

$$
\boxed{
\ker\Phi_\tau=Z_c\oplus
\mathbf k\bigl(k_*-z(E_{\Gamma_0}(\tau))\bigr).
}
\tag{11}
$$

For $f=1$ this is a single moving affine line. For larger $f$, the fixed summand remains and cannot be discarded in a Cartan argument. Also, despite pointwise rank $\Gamma_k=2$, the two coefficient rows as functions of the source share the factor $\alpha(k)$; a multirow factorization argument must not assume that those source rows are independent.

When $f=1$ and this generic first line is assumed global, the separate [rank-two Cartan exclusion](global-section-rank-two-cartan.md) rules out (9)--(11). That result uses the actual affine fibers and their cycle equations. It is not used here to remove the fixed summand when $f>1$.

## The actual common-output conclusion

Combining the classification with the actual exclusions gives the following structural result, using (3) for the common-row step:

$$
\boxed{
\Gamma(K)\subseteq Q\otimes\Lambda^pW^*
\quad\text{for one fixed two-dimensional actual output }Q\subseteq\mathcal R.
}
\tag{12}
$$

The noncritical coefficient-dual slots vanish by the equality input and linearity. The output $Q$ lies in the actual effective quadratic-generator target under the already established socle identification; no arbitrary target plane replaces it.

Choose a basis $q_1,q_2$ of $Q$, and write

$$
\Gamma_k=q_1\otimes\lambda_1(k)+q_2\otimes\lambda_2(k),
\qquad
c(k)=q_1\otimes b_1(k)+q_2\otimes b_2(k).
$$

For generic $k$, the row forms have the common-factor shape (3). Compatibility is then equivalent to the following exact conditions on the retained affine constant:

$$
\boxed{
b_1(k)\wedge\lambda_1(k)=0,\qquad
b_2(k)\wedge\lambda_2(k)=0,\qquad
b_1(k)\wedge\lambda_2(k)+b_2(k)\wedge\lambda_1(k)=0.
}
\tag{13}
$$

Indeed, write $\lambda_1=\rho a$, $\lambda_2=\rho b$. The first two equations give $b_1=r_1+t_1a$, $b_2=r_2+t_2b$ with $r_j\in R_0$. The third makes $t_1=t_2$, which is precisely the shared scalar in the actual contraction shadow. Conversely those forms are obtained from one omitted coefficient, since the $2p-1$ shadow coordinates are independent.

Equations (13) are quadratic identities in the source and hence extend from the generic source open to all of $K$. For $z\in\ker\Gamma$, their polarizations retain the constraints

$$
b_1(z)\wedge\lambda_1(k)=0,\qquad
b_2(z)\wedge\lambda_2(k)=0,
$$

$$
b_1(z)\wedge\lambda_2(k)+b_2(z)\wedge\lambda_1(k)=0
\quad(k\in K).
\tag{14}
$$

They do not generally imply $c(z)=0$. Equations (5)--(6) and the possible fixed first-compatible source $Z_c$ remain part of the actual problem.

There is one further conditional restriction on this common-output family. If its total row span lies in $\rho\wedge U$ for one fixed decomposable $(p-1)$-form $\rho$, project the two-output first equation modulo the support of $\rho$. Its free term is one scalar linear function of $\tau$ times the linear tensor $W(k)=q_1\otimes u_1(k)+q_2\otimes u_2(k)$. The same pointwise-dependence argument as above excludes density whenever $\dim\Gamma(K)>1$. Thus a fixed common exterior factor also reduces to the scalar matrix-space degeneracy (9). This statement does not assert that an arbitrary varying family of minimal row planes has such a fixed factor.

## Continuation boundary

The structural gain is that genuine compression and exceptional alternating matrix spaces cannot support this dense actual incidence, and the common-row case either contradicts density or reduces to the explicitly retained degeneracy (9)--(11). The graded purity and contraction equality theorem therefore place every remaining response in one common two-dimensional output space, with the constant identities (13).

This is the appropriate setting for a two-row Cartan and actual-multiplier analysis. Polynomial row factorization still requires its own argument: pointwise coefficient-response rank two does not exclude a divisorial row-rank drop, nor does a dense first-compatible source image assert that every compatible source is global. No such step is supplied by the matrix classification alone.
