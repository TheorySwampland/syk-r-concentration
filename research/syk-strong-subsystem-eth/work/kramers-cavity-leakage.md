# Independent breaking of a Kramers cavity

Status: complete proposed positive iid result, not independently reviewed. For the particle-hole cavity associated with a fixed cubic probe, every cavity eigenspace is generically a Kramers doublet. The independent symmetry-breaking block has vanishing compression inside every doublet but asymptotically constant outgoing strength $12$, uniformly over all doublets with exponentially small failure probability. The estimate extends to every contiguous cavity spectral window of rank $o(N^2)$. These are exact statements about the iid quartic model and its independent cavity; they do not yet estimate the imaginary current entry or residual for eigenstates of the full Hamiltonian.

The [entry](../ENTRY.md) was reread in full before this continuation. This note develops the particle-hole grade distinction in [the transfer realization record](transfer-realization.md), rather than repeating the scalar transfer-moment calculation or introducing a correlated countermodel.

The [exact-state extension](kramers-window-mass.md) combines this operator leakage with an imaginary-time cocycle. It forces every exact full eigenstate to retain a fixed positive mass outside all sufficiently small cavity intervals and sparse unions of doublets, and gives logarithmic cavity measurement entropy. The correlated sign-reversed resolvent overlap remains unproved.

## Independent symplectic cavity

Work at $N=8k+2$ in physical normalization

$$
K=\sqrt N H_N=-a_N\sum_{|I|=4}J_I\gamma_I,
\qquad a_N^2=\frac{N}{\binom N4}.
\tag{1}
$$

Let $Q$ be a fixed odd Hermitian coordinate Clifford monomial with support $S$, where $d=|S|\equiv3\pmod4$ is fixed as $N$ grows. The principal case is $Q=i\gamma_1\gamma_2\gamma_3$, $d=3$. The particle-hole antiunitary obeys

$$
C^2=1,\qquad C\gamma_a=\gamma_aC,\qquad CP=-PC,\qquad CK=KC.
$$

Since $CQC^{-1}=-Q$, the antiunitary $\mathsf T=QC$ preserves each parity sector and satisfies $\mathsf T^2=-1$.

Split

$$
K_0=\frac12(K+QKQ),\qquad V=\frac12(K-QKQ),\qquad K=K_0+V.
\tag{2}
$$

Conjugation of an even quartic by $Q$ has sign $(-1)^{|I\cap S|}$. Thus $K_0$ and $V$ use disjoint sets of the independent Gaussian coefficients:

$$
V=-a_N\sum_{\substack{|I|=4\\ |I\cap S|\text{ odd}}}J_I\gamma_I.
\tag{3}
$$

They are independent, $\mathsf TK_0\mathsf T^{-1}=K_0$, and $\mathsf TV\mathsf T^{-1}=-V$. The breaking block contains exactly

$$
m_{N,d}=d\binom{N-d}{3}+\binom d3(N-d)
\tag{4}
$$

Gaussian coefficients. Its conditional mean square is scalar:

$$
\mathbb E_V V^2=v_{N,d}I,
\qquad
v_{N,d}=a_N^2m_{N,d}=4d+O_d(N^{-1}).
\tag{5}
$$

For the cubic case,

$$
\boxed{v_{N,3}=
\frac{12(N^2-9N+22)}{(N-1)(N-2)}
=12-\frac{72}{N}+O(N^{-2}).}
\tag{6}
$$

The leading block in (3) consists of $d$ fixed local Majorana factors multiplying independent cubic sums on the complement of $S$. The remaining $\binom d3$ blocks are fixed local triple factors multiplying linear sums. The sharp cubic coefficient bound therefore makes $V$ an $O_d(N^{-1})$-Lipschitz function of its coefficient vector in operator norm. The normalized Gaussian cubic norm estimate also gives $\|V\|=O_{\Pr,d}(1)$. In particular, the breaking has order-one physical size, while the supplied many-body spectrum has exponentially many levels. It cannot be treated as an isolated-doublet perturbation merely because $H_N-K_0/\sqrt N=O_{\Pr}(N^{-1/2})$.

## The cavity has only Kramers degeneracy

Almost surely, every eigenspace of $(K_0)_+$ has dimension exactly two. The same holds in the other parity sector.

Here is a fixed-size witness and algebraic proof. A coordinate permutation puts the odd support into the form of several complete fermionic mode pairs and one unpaired Majorana. In this frame, $Q$ conjugates exactly one occupation operator, say $Z_b$, to $-Z_b$, and leaves all other $Z_j$ fixed. The cavity family contains

$$
K_{\rm diag}=\sum_{j<\ell,\ j,\ell\ne b}c_{j\ell}Z_jZ_\ell.
\tag{7}
$$

The $n-1$ occupation signs outside $b$ determine $z_b$ in a fixed parity sector. Since $n=N/2$ is odd, $n-1$ is even. The pair-product vector outside $b$ determines these signs up to their simultaneous reversal; this reversal preserves $z_b$ and produces exactly one distinct partner in the same parity sector. Generic coefficients in (7) distinguish all other pair-product vectors. Thus (7) has exactly double eigenvalues in that sector.

Kramers symmetry makes the characteristic polynomial of every cavity matrix a perfect square, $p(z,J)=q(z,J)^2$. The coefficients of the monic square root $q$ are polynomial functions of those of $p$, obtained recursively by division by the fixed number two. The witness shows that the discriminant of $q$ is not the zero polynomial. Absolute continuity of the independent Gaussian cavity coefficients proves that it is nonzero almost surely. This proves the claim without assuming a particular eigenbasis inside each doublet.

## Conditional Gaussian estimate

The following bounds hold for any deterministic unit vectors $u,v$, and hence conditionally for vectors chosen from $K_0$ alone:

$$
\boxed{\mathbb E_V|\langle u,Vv\rangle|^2\le\frac{C_d}{N^2}.}
\tag{8}
$$

Moreover, writing the real Gaussian coefficient vector in (3) as $g$,

$$
\|Vu\|^2=g^{\mathsf T}\mathcal K_ug,
\qquad \mathcal K_u\ge0,
$$

one has

$$
\boxed{
\operatorname{Tr}\mathcal K_u=v_{N,d},\qquad
\|\mathcal K_u\|\le\frac{C_d}{N^2},\qquad
\operatorname{Tr}\mathcal K_u^2\le\frac{C_d}{N^3}.
}
\tag{9}
$$

No averaging of the source vector is used in (8)–(9).

### Coefficient norm

Group a deterministic coefficient vector in (3) by its fixed local support. Each one-local block is a fixed unitary times a bath cubic, and each three-local block is a fixed unitary times a bath linear polynomial. The [sharp cubic coefficient estimate](cubic-coefficient-norm.md) and finite-dimensional Cauchy–Schwarz give

$$
\left\|\sum_{|I\cap S|\text{ odd}}x_I\gamma_I\right\|
\le C_d\sqrt N\,|x|_2.
\tag{10}
$$

This bound also holds for complex coefficients, with a changed constant. Duality proves that the sum of squared transition matrix elements over this family is at most $C_dN$. Multiplying by $a_N^2=O(N^{-3})$ proves (8). Applying (10) directly to $Vu$ proves the operator-norm bound in (9). Its trace follows from (5).

### Quadratic variance

The real Gram entries are

$$
(\mathcal K_u)_{I,J}
=a_N^2\operatorname{Re}\langle\gamma_Iu,\gamma_Ju\rangle.
$$

Quartic monomials anticommute when $|I\cap J|$ is odd. Their product is then anti-Hermitian, so the displayed real part vanishes. Only even total intersections contribute to $\operatorname{Tr}\mathcal K_u^2$.

For fixed local factors, group the remaining products by their bath support. The deterministic even-degree transition estimate gives

$$
\sum_{|B|=q}|\langle v,\Gamma_Bu\rangle|^2\le C_qN^{q/2},
\qquad q=2,4,6,
\tag{11}
$$

for arbitrary unit $u,v$; see [the coefficient estimate record](cubic-frame-concentration.md). Multiplying by a fixed local unitary only changes one of these vectors. There are finitely many local choices because $d$ is fixed.

The two one-local families give the leading count. Let $t$ be the intersection size of their bath triples.

| Local choice | Surviving $t$ | Bath degree of the product | Multiplicity per bath support | Total squared sum |
| --- | --- | --- | --- | --- |
| Same local index | $1$ | $4$ | $O(N)$ | $O(N^3)$ |
| Same local index | $3$ | $0$ | Diagonal pairs | $O(N^3)$ |
| Distinct local indices | $0$ | $6$ | $O(1)$ | $O(N^3)$ |
| Distinct local indices | $2$ | $2$ | $O(N^2)$ | $O(N^3)$ |

A one-local/three-local pair has a bath triple and a bath singleton. If their local intersection is one, a surviving pair must have bath intersection one: its bath product has degree two with multiplicity $O(N)$, for total $O(N^2)$ by (11). If their local intersection is zero, a surviving pair has disjoint bath supports: its bath product has degree four with bounded multiplicity, again for total $O(N^2)$. Two three-local blocks have either a degree-two bath product with bounded multiplicity or a diagonal bath product, giving $O(N)$. All other pairs have odd total intersection and vanish from the real Gram.

Thus the unnormalized sum of squared real Gram entries is $O_d(N^3)$. Since $a_N^4=O(N^{-6})$, this proves the last bound in (9).

### Tail and projection

The Gaussian quadratic-form estimate applied to (9) gives

$$
\Pr_V\left[
\left|\|Vu\|^2-v_{N,d}\right|>
C_d\left(\sqrt{\frac{x}{N^3}}+\frac{x}{N^2}\right)
\right]\le2e^{-x}.
\tag{12}
$$

For a fixed unit vector, (8) gives the real Gaussian tail

$$
\Pr_V[|\langle u,Vu\rangle|>C_d\sqrt{x}/N]\le2e^{-x}.
\tag{13}
$$

Both statements are conditional on the entire cavity matrix. They remain valid for every point of a sphere net selected measurably from a cavity eigenspace. They cannot be applied after choosing a vector using $V$.

## Uniform outgoing strength from every doublet

Let $P_E$ denote an entire positive-parity cavity eigenspace. With probability at least $1-C_de^{-c_dN}$, simultaneously for every such eigenspace,

$$
\boxed{
\|P_EVP_E\|\le\frac{C_d}{\sqrt N},
\qquad
\|P_EV^2P_E-v_{N,d}P_E\|\le\frac{C_d}{N}.
}
\tag{14}
$$

Indeed, each doublet has a complex unit-sphere $1/4$-net of fixed cardinality. There are at most $D_N/2=2^{N/2-2}$ doublets. Take $x$ a sufficiently large multiple of $N$ in (12)–(13), union over those nets, and use the Hermitian quadratic-form net bound. The conditioning is legitimate because $K_0$ and $V$ are independent. No preferred choice of Kramers basis survives in the conclusion.

Subtracting $(P_EVP_E)^2$ from the second expression in (14) yields

$$
\boxed{
\|P_EV(I-P_E)VP_E-v_{N,d}P_E\|\le\frac{C_d}{N}.
}
\tag{15}
$$

For a cubic probe, every unit vector in every exact cavity doublet therefore has outgoing squared strength $12+O(N^{-1})$, with the more precise center (6), while its direct within-doublet perturbation tends uniformly to zero. The two claims coexist because the breaking couples each doublet to many other cavity levels. They preclude replacing the full iid breaking by independent isolated $2\times2$ splittings.

The finite family of coordinate probes relevant to a fixed subsystem can be included simultaneously by a finite union. More generally, for fixed $d$, the polynomial number of coordinate supports can be absorbed into the same exponential failure bound. No uniform claim over disorder-selected continuous Majorana frames is made.

## Contiguous spectral window

Let $r\ge2$ be deterministic and put

$$
\varepsilon_{N,r}
=C_d\left[\frac{\sqrt{N+r}}{N^{3/2}}+\frac{N+r}{N^2}\right].
\tag{16}
$$

With probability at least $1-C_de^{-c_d(N+r)}$, simultaneously for every interval $I\subset\mathbb R$ whose cavity projection $P_I=\mathbf1_I((K_0)_+)$ has rank at most $r$,

$$
\|P_IVP_I\|\le C_d\frac{\sqrt{N+r}}N,
\tag{17}
$$

$$
\|P_IV^2P_I-v_{N,d}P_I\|\le\varepsilon_{N,r},
\tag{18}
$$

$$
\boxed{
P_IV(I-P_I)VP_I\ge(v_{N,d}-C_d\varepsilon_{N,r})P_I.
}
\tag{19}
$$

To prove this, condition on $K_0$. There are at most $(D_N/2+1)^2$ distinct interval projections. The net of a complex rank-$r$ sphere has at most $9^{2r}$ points. Taking $x$ a sufficiently large multiple of $N+r$ in (12)–(13) proves (17)–(18). The square of (17) is $O_d((N+r)/N^2)$ and is absorbed by (16), giving (19).

The number of interval projections is essential: this is not a union over all subsets of $r$ cavity eigenvectors. The latter family has a larger entropy cost.

For every deterministic $r_N=o(N^2)$, (19) has a positive limiting lower bound $4d$. Consequently every normalized $u$ supported in any such cavity window obeys, simultaneously for every real $e$,

$$
\boxed{
\|(K-e)u\|^2
\ge\|(I-P_I)Vu\|^2
\ge4d-o(1).
}
\tag{20}
$$

The first inequality uses $(I-P_I)K_0P_I=0$. Thus no exact full-Hamiltonian eigenstate can be wholly supported in these cavity windows, and no physical-scale quasimode with residual $o(1)$ can be supported there. This auxiliary consequence is not substituted for the exact eigenstate target. A cavity window of fixed or polynomially small physical width can contain exponentially many states, so (20) does not cover the windows needed by the unresolved residual estimate.

## Relation to the actual pole-free residual

For a positive-parity eigenvector $K\psi_j=e_j\psi_j$, the diagonal residual associated with the odd probe $Q$ can be written on the same parity sector as

$$
\begin{aligned}
R_{j,Q}(\eta)
&=\eta^2\langle Q\psi_j,((K_--e_j)^2+\eta^2)^{-1}Q\psi_j\rangle\\
&=\eta^2\langle\psi_j,((K'_+-e_j)^2+\eta^2)^{-1}\psi_j\rangle,
\qquad K'=K_0-V.
\end{aligned}
\tag{21}
$$

The sign-reversed matrix is exactly $K'=\mathsf TK\mathsf T^{-1}$. Its eigenvectors are $\mathsf T\psi_k$, with the same eigenvalues $e_k$. Since $\mathsf T^2=-1$, $\langle\psi_j,\mathsf T\psi_j\rangle=0$. Hence

$$
\boxed{
R_{j,Q}(\eta)
=\sum_{k\ne j}\frac{\eta^2}{(e_k-e_j)^2+\eta^2}
|\langle\psi_j,\mathsf T\psi_k\rangle|^2.
}
\tag{22}
$$

This is a pole-free overlap between the two exact sign-reversed matrices sharing the independent cavity $K_0$. It identifies the relevant iid comparison without assuming their eigenvectors are independent. The corresponding exact current is $[K,Q]=2VQ$.

For a degree-$0\bmod4$ local observable $A$, take $Q=i\gamma_aA$ as in [the grade-sensitive reduction](transfer-realization.md). Uniform control of (22) and the accompanying imaginary current cross entry would control $\langle A\rangle$ through that reduction. Equations (14)–(20) do not yet give this: the full eigenvectors $\psi_j$ depend on $V$ and can involve exponentially many cavity doublets. Conditioning on them in (12) would invalidate the independence used in the proof.

The new positive conclusion is therefore precise: iid symmetry breaking is nearly invisible within each exact Kramers doublet, but uniformly sends every vector of that doublet into its complement with nonvanishing strength. The missing step is a correlated spectral comparison for the collective mixing of $K_0+V$ and $K_0-V$, rather than an additional isolated-pair splitting estimate.
