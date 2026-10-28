# Universal threshold continuation

Date: 2026-10-28. Continuation from `68090d7`. Status: the all-degree constituent exclusion below has a complete algebraic proof; the full RC proposition remains unresolved and the new arguments await independent review.

The unit [entry](../ENTRY.md) and [exact proposition](../input/39-syk-r-charge-concentration.md) were reread in full. This branch treats the exact Fischer/Toeplitz identity and the first-wall torsionfreeness theorem from [the previous universal note](universal-complex.md) as setup. It uses no finite $(q,N)$ enumeration, numerical rank certificate, or independent audit. The two delegated continuations are [highest-vector division](matching-ray-threshold.md) and [the Capelli hierarchy](universal-capelli-threshold.md).

## Main advance

Write $S=\operatorname{Sym}((\Lambda^qV)^*)$, $\mathcal C=\sum c_Ie_I$, and $\mathcal H_m^p=H^p(S\otimes\Lambda V,\mathcal C\wedge)_m$. Let $r=N-p$. For the matching partition $\lambda\vdash qm+r$, define

$$
\tau_q(\lambda)=\sum_i(\lambda_i-q)_+.
$$

For odd $q\ge5$, $p\ge q$, and $N\ge2p+q+1$, every nonzero matching constituent contributing to $\mathcal H_m^p$, in any coefficient degree $m$, satisfies

$$
\boxed{\tau_q(\lambda)\ge6p+r-q-6.}
\tag{1}
$$

In particular, at the first wall $p=q+1$, $N=3q+3$,

$$
\boxed{\tau_q(\lambda)\ge7q+2.}
\tag{2}
$$

The total Cartan family

$$
\lambda=(q+r-a,q^{m-1},a),\qquad0\le a\le\min(q,r),
\tag{3}
$$

has $\tau_q=r-a$, and is therefore absent for every $m\ge1$. This is a statement about the entire total Schur isotypic component, including every coefficient representation that feeds it. The alternate coefficient channels exhibited in [the previous syzygy note](universal-equivariant-syzygy.md) are retained.

The new step is not a larger finite coefficient cutoff. It converts the inherited cutoff into an exclusion uniform over an infinite family of coefficient degrees, with an explicit stabilization threshold along each row-insertion ray.

## Exact shear mechanism

Choose $V=W\oplus U$, where $U$ is the last $q$ coordinate directions. Then $t=c_U$ is a highest coefficient coordinate. Decompose

$$
\mathcal C=\mathcal C_0+\cdots+\mathcal C_q,
\qquad \mathcal C_j\in\Lambda^{q-j}U\otimes\Lambda^jW,
\qquad\mathcal C_0=t\omega_U.
$$

On $t\ne0$, the upper-unipotent shear $g_Y:u\mapsto u+Y(u)$, fixing $W$, uniquely removes $\mathcal C_1$ and gives

$$
g_{-Y}\mathcal C=t(\omega_U+Z_2+\cdots+Z_q).
\tag{4}
$$

The shear coordinates have denominator $t$, while a coordinate of $Z_j$ has denominator at most $t^j$ and a homogeneous numerator of coefficient degree $j$. All higher coefficient components remain independent on this chart; this is an actual coordinate change in the full coefficient space.

Let $\alpha\in S_m\otimes\Lambda^pV$ be a highest polynomial vector, with weight $w$ under scaling $W$ and fixing $U$. Its covariance reconstructs it from the slice by

$$
\alpha(\mathcal C)=t^m g_Y\alpha(\omega_U+Z_2+\cdots+Z_q).
$$

A slice monomial whose physical output has $W$ degree $b$ has weighted normal degree $J=b-w$. Its coefficient denominator costs at most $t^J$, and undoing the shear costs at most another $t^{p-b}$. Thus every term has denominator at most $t^{p-w}$. Put $B=p-w$. For $m\ge B$ this proves the polynomial identity

$$
\boxed{\alpha=t^{m-B}\alpha_B,
\qquad\alpha_B\in S_B\otimes\Lambda^pV.}
\tag{5}
$$

The divided vector remains highest. A cycle remains a cycle, because $S$ is a domain. A nonboundary remains a nonboundary after division, because a primitive for $\alpha_B$ would multiply to a primitive for $\alpha$. Every highest cohomology class has a highest cycle lift by finite-dimensional reductivity. Consequently every nonzero highest class has a nonzero ancestor in coefficient degree at most $B$.

The complete root, denominator, and boundary bookkeeping is in [the division proof](matching-ray-threshold.md). In particular, this argument does not replace the actual cycle equation with a condition on a single coefficient representation.

## Matching dictionary and stabilization

The inherited matching identification is

$$
(\mathcal H_m^p)^*\otimes\det V
\cong\bigoplus_{\lambda_1\le N}
\mathbb S_{\lambda'}V^{\oplus h_{m,\lambda}},
$$

where $h_{m,\lambda}$ is the Specht multiplicity in $\widetilde H_{m-1}(\mathcal M_q(qm+r);\mathbb C)$. The odd-$q$ sign is essential: twisting matching chains by the total sign representation makes each $q$-block exterior; the sign from interchanging two odd blocks cancels the orientation sign of the matching chain, making the coefficient factors symmetric. The unmatched labels give the remaining exterior factor. No homology theorem for a nonuniform matching complex is used.

For $\nu=\lambda'$, the highest weight in $\mathcal H_m^p$ is $(1-\nu_N,\ldots,1-\nu_1)$. Hence

$$
w=N-q-\tau_q(\lambda),
\qquad
\boxed{B=\tau_q(\lambda)+q-r.}
\tag{6}
$$

Multiplication by $t$ inserts one length-$q$ row in $\lambda$. This leaves $B$ unchanged. Boundary descent strengthens (5) to an exact isomorphism of highest multiplicity spaces along this ray from degree $B$ onward: a highest primitive of $\alpha_m$ has physical degree $p-q$ and threshold $B-q$, so it is divisible by $t^{m-B+q-1}$. Dividing the boundary identity therefore produces a polynomial primitive of $\alpha_B$. This exact stabilization does not require torsionfreeness.

If fewer than $m-B$ rows of length $q$ are available for removal, the putative degree-$B$ highest weight is not dominant, and the constituent vanishes already by (5). The inherited [strict-lower coefficient theorem](../../syk-r-charge-concentration/msg/matching-laplacian-coefficient-vanishing.md), namely $\mathcal H_d^p=0$ for $0\le d\le6p-7$, then forces $B\ge6p-6$ and proves (1).

## Residual representation range

At the first wall, each row longer than $q$ contributes at most $N-q=2q+3$ to $\tau_q$. Equation (2) therefore requires at least four such rows for odd $q\ge9$, and at least three for $q=5,7$. Equivalently, the total Schur partition $\nu=\lambda'$ must have $\nu_{q+1}\ge4$ for $q\ge9$.

These inequalities do not exhaust the allowed partitions. The tail can grow with coefficient degree, so exact stabilization of every fixed insertion ray does not supply a uniform vanishing theorem for all rays. The first-wall torsionfreeness result means that a nonzero class on any surviving ray would still be a generic RC defect. A further result must eliminate those larger-tail ancestors or establish nonzero homology in one of them. Neither conclusion is claimed here.

## Full maximal-row spectral gap

The [Capelli continuation](universal-capelli-threshold.md) proves an additional all-degree exclusion. This result applies to every odd $q\ge3$, $q\le p$, and $r=N-p\ge q+1$. Fix an $\ell$-plane $U\subset V$, $1\le\ell\le q$, put $W=U^\perp$ and $a=q-\ell$, and use the coefficient subalgebra generated by $\det U\otimes\Lambda^aW$. Then the actual full Fischer Laplacian preserves

$$
\mathcal B_m(U)=\operatorname{Sym}^m((\det U\otimes\Lambda^aW)^*)\otimes\Lambda^pW,
$$

and satisfies the exact identity

$$
\boxed{
\Delta_q|_{\mathcal B_m(U)}
=\left[\binom rq-\binom{r-\ell}{q-\ell}\right]I+d_a^*d_a.
}
\tag{7}
$$

Here $d_a$ is multiplication by the universal $a$-form on $W$. Its Gram operator is positive even when $a$ is even. The scalar gap is at least $\binom{r-1}{q}>0$, independent of $m$.

Under determinant duality, $\mathcal B_m(U)$ is the joint torus-weight space where each of the $\ell$ chosen basis vectors has exponent $m+1$. Every total partition $\nu$ in $\operatorname{Sym}^m(\Lambda^qV)\otimes\Lambda^rV$ has $\nu_1\le m+1$. Its highest multiplicity space is contained in this block exactly when $\nu_1=\cdots=\nu_\ell=m+1$. The unitary group span of the block is therefore the whole indicated total-isotypic sum, and equivariance transports the same gap to that whole sum. This retains every coefficient channel.

At the first wall, the result for $\ell=1$ gives

$$
\boxed{\nu_1=m+1\quad\Longrightarrow\quad
\widehat\Delta|_{[\nu]}\ge\binom{2q+1}{q}I.}
\tag{8}
$$

The same note now excludes the next entire exponent sector, $\nu_1=m$, by an exact two-component argument. Write $V=\mathbb Cu\oplus W$ and $\mathcal C=\mathcal Y+u\wedge\mathcal B$, where $\mathcal Y$ and $\mathcal B$ are the independent universal forms of degrees $q$ and $q-1$ on $W$. At this torus weight, a cycle $\alpha_0+u\alpha_1$ has $\mathcal Y$ coefficient degrees $1$ and $0$. The actual degree-one pair spectrum proves $\mathcal H_Y^{1,q+1}=0$ at $\dim W=3q+2$, including this endpoint where the strict-lower cutoff does not apply. Hence $\alpha_0=\mathcal Y\beta$. The remaining equation and degree-zero injection then force $\alpha_1=\mathcal B\beta$, making the entire cycle a boundary. This gives vanishing, with no quantitative gap asserted, on every full total type $\nu_1=m$.

Consequently every surviving first-wall matching constituent must satisfy both

$$
\boxed{\ell(\lambda)\le m-1,\qquad \tau_q(\lambda)\ge7q+2}
\tag{9}
$$

for odd $q\ge5$. The first inequality also holds for $q=3$; the second uses the inherited $q\ge5$ coefficient cutoff. The Cartan total family with $a\ge1$ is spectrally excluded by (8), while the next-exponent argument also excludes its $a=0$ member, independently of the shear proof.

The same spectral note proves exact limitations of a broader proposed argument. The universal Laplacian is a scalar plus alternating positive contraction Gram operators. The collective negative pair mass can grow linearly in $m$ even on actual outgoing cycles, and also on vectors satisfying the incoming-adjoint equation. Those two families are different and are not harmonic. A degree-independent bound on negative pair mass cannot be deduced from either harmonic equation separately.

## The remaining endpoint action

The one-site decomposition also yields an exact description for every torus deficit, retaining all larger-tail types. Put $R=\operatorname{Sym}((\Lambda^qW)^*)$ and $P=\operatorname{Sym}((\Lambda^{q-1}W)^*)$. For $m=s+k$, the original $u$ weight $-s$ has coefficient bidegrees $(P_s,R_k)$ without $u$ and $(P_{s+1},R_{k-1})$ with $u$. The differential is the actual matrix

$$
\begin{pmatrix}\mathcal Y\wedge&0\\\mathcal B\wedge&-\mathcal Y\wedge\end{pmatrix}.
$$

The inherited physical-degree-$q$ vanishing and primitive incoming scalar column give $\mathcal H_Y^{k,q}=0$ for all $k$ when $\dim W=3q+2$. The mapping-cone exact sequence therefore simplifies to

$$
\boxed{
\mathcal H_C^{s+k,q+1}[-s]
\cong\ker\left[
\mathcal B\wedge:P_s\otimes\mathcal H_Y^{k,q+1}
\longrightarrow P_{s+1}\otimes\mathcal H_Y^{k,2q}
\right].}
\tag{10}
$$

Here the superscript $k$ is the coefficient degree in the odd form $\mathcal Y$, and $[-s]$ is the original physical-minus-coefficient weight of $u$. Every nonzero total type has a highest vector in one of these blocks, so injectivity of (10) for all $s,k\ge0$ is equivalent to first-wall universal vanishing. The source is lower-dimensional endpoint cohomology; it is not known to vanish in all coefficient degrees. The required even multiplier is independent of $\mathcal Y$, but a kernel vector may depend polynomially on its coefficients. No-common-annihilator statements test only $s=0$ and do not settle (10).

The spectral note also gives a uniform special-pair obstruction to deriving (10) from ambient symplectic Lefschetz injectivity. For $W=\mathbb Cu_0\oplus Z$, $\dim Z=3q+1$, choose $\mathcal B_0=\omega^{(q-1)/2}$ and $\mathcal Y_0=u_0\mathcal B_0$. Multiplication by $\mathcal B_0$ is injective on the ambient degree $q+1$, but kills the nonzero cohomology subspace $u_0(\Lambda^qZ/(\mathcal B_0Z))$. This pair is correlated and nongeneric. It identifies the missing relative-position argument without claiming a generic defect.

## Multiplication does not force an excluded face

There is a simple obstruction to completing the argument by coefficient multiplication alone. Let $R$ be a highest constituent of $\mathcal H_m^p$, with $W$-prefix highest weight sum $w$. Every weight in $R$ has prefix sum at most $w$, and every weight in $S_k$ has this prefix sum at most zero, since the omitted coordinate space has dimension $q$. Thus every constituent reached by multiplication $S_k\otimes R\to\mathcal H_{m+k}^p$ has $w'\le w$. In matching notation,

$$
\tau_q(\widetilde\lambda)\ge\tau_q(\lambda).
\tag{11}
$$

Here $\widetilde\lambda$ labels a constituent in degree $m+k$. The same dominance argument for a prefix of length $N-1$ shows that the deficit $m+1-\nu_1$ cannot decrease under coefficient multiplication: an $S_k$ weight has that prefix sum at most $-k(q-1)$, so $\widetilde\nu_1\le\nu_1+k$.

Therefore torsionfree multiplication does not by itself move a surviving large-tail, nonmaximal-row class into either excluded region in (9). The Cartan ray preserves both quantities. Additional information from the actual normalized-slice differential, compatibility between different shear charts, or the two harmonic equations together is required. These are the continuing obligations of the branch; no assertion of full first-wall vanishing is made.
