# A spin invariant obstruction to coherent window avoidance

Status: complete proposed comparison construction, awaiting independent review. Independent spin-invariant cubic and quartic ensembles can have the correct coefficient second moments, an exponentially small genuine cubic singular-value outlier space, and a simple central quartic window of width and rank fraction $\Theta(L^{-1/2})$, while the norm of their projection overlap is exactly one almost surely. The same single-eigenstate dressing argument still applies to this comparison ensemble. Its quartic bath is not iid and violates the supplied physical Jacobian estimate by an exponential factor. The construction therefore isolates a limitation of spin-based window concentration, not of the full current toolkit or of the research proposition.

The [entry](../ENTRY.md) was read in full. The missing quantity is the coherent bath-window norm in equation (18) of [cavity-imaginary-time-localization.md](cavity-imaginary-time-localization.md). The counterexample below keeps the small projection as an actual pure-cubic singular-value outlier rather than an arbitrary auxiliary subspace.

The subsequent [actual iid implication](outlier-window-lower-bound.md) uses that stronger Jacobian input directly. Conditional on a deeper cubic outlier persisting, it forces nearly unit outlier overlap in some slowly widening central coherent window. Broad-window avoidance would therefore require operator disappearance of deeper outliers, whose probability remains unknown.

## A normalized quartic clock

Let $L=8k$, $n=L/2$, and $d=2^{n-1}$. Work in positive bath parity, while defining all Clifford operators on the full bath space. In each block of eight Majoranas use the four commuting quartic involutions with supports

$$
1234,\qquad1256,\qquad1357,\qquad5678.
$$

Their binary supports are independent and pairwise have even intersection. Over all blocks they give $n$ independent commuting quartic involutions $S_1,\ldots,S_n$. Every full-space joint eigenspace is one dimensional. Bath parity is a product of generators and has a nontrivial factor in each eight-Majorana block.

Put

$$
q=\left\lfloor\frac12\log_2 L\right\rfloor,
\qquad
\sigma_q^2=\sum_{j=1}^q4^{j-1}=\frac{4^q-1}{3},
\qquad \epsilon_L=\frac1{16\sigma_q},
$$

and choose the first $q$ generators so that at least one whole block remains unselected. Define

$$
\widetilde G_L=
\frac1{\sigma_q}\sum_{j=1}^q2^{j-1}S_j
+\epsilon_L\sum_{r=1}^{n-q}2^{-r}S_{q+r},
\qquad
t_L^2=1+\epsilon_L^2\sum_{r=1}^{n-q}4^{-r},
\qquad G_L^{\rm cl}=\widetilde G_L/t_L.
\tag{1}
$$

The distinct quartic monomials are orthogonal, so $G_L^{\rm cl}$ has normalized squared trace one. Also $t_L=1+O(L^{-1})$ and $\|G_L^{\rm cl}\|\le\sqrt3+o(1)$.

All full-space eigenvalues are simple. Distinct first-$q$ sign patterns differ in their dominant signed sum by at least $2/\sigma_q$, whereas the total tail difference is less than $2\epsilon_L$. Within one first-$q$ pattern, the finite signed binary sums of the remaining weights $2^{-r}$ are distinct. Restriction to either parity sector preserves simplicity.

Let $\tau_j=-1$ for $j<q$ and $\tau_q=+1$, so $\sum_{j\le q}2^{j-1}\tau_j=1$. Set

$$
e_L=\frac1{\sigma_qt_L},\qquad
w_L=\frac1{4\sigma_qt_L},\qquad
Q_L=\prod_{j=1}^q\frac{I+\tau_jS_j}{2}.
\tag{2}
$$

The tail norm is less than $1/(16\sigma_qt_L)$. Therefore the interval in (2) contains exactly this dominant sign pattern:

$$
\boxed{
Q_L=\mathbf1_{[e_L-w_L,e_L+w_L]}(G_L^{\rm cl}),
\qquad e_L,w_L=\Theta(L^{-1/2}),
\qquad \operatorname{rank}Q_L=d\,2^{-q}=\Theta(d/\sqrt L).
}
\tag{3}
$$

The rank formula uses the remaining unselected parity generator. Every assignment of the first $q$ signs leaves equally many states in each parity sector. In particular this is a simple-spectrum central window, not a large exactly degenerate eigenspace. Its projection has Clifford degree at most $4q=O(\log L)$.

## A pure cubic with a small outlier space

Write $Z_j=-i\gamma_{2j-1}\gamma_{2j}$ and let $\Omega$ be the occupation vacuum, $Z_j\Omega=\Omega$. Reserve the first three complex modes and put

$$
M_L=\frac1{n-3}\sum_{j=4}^nZ_j,
\qquad r=n-3,
\qquad \varepsilon^2=1+\sqrt2,
$$

$$
\widetilde C_L=
\frac{\gamma_1+i\gamma_2}{\sqrt2}\,Z_3
+\varepsilon\gamma_3M_L,
\qquad
C_L^{\rm cl}=\frac{\widetilde C_L}{\sqrt{1+\varepsilon^2/r}}.
\tag{4}
$$

Every term is a cubic Majorana monomial; there is no linear or higher-degree component. Moreover $\tau((C_L^{\rm cl})^*C_L^{\rm cl})=1$ and its operator norm is bounded uniformly in $L$.

The squared singular values can be evaluated exactly. Before the scalar normalization,

$$
\widetilde C_L^*\widetilde C_L
=I+i\gamma_1\gamma_2+\varepsilon^2M_L^2
+\sqrt2\,i\varepsilon\gamma_3\gamma_2Z_3M_L.
\tag{5}
$$

The two displayed Hermitian Clifford involutions anticommute and commute with $M_L$. Conditional on an eigenvalue $m$ of $M_L$, the two eigenvalues are

$$
f_\pm(m)=1+\varepsilon^2m^2\pm\sqrt{1+2\varepsilon^2m^2}.
\tag{6}
$$

The operator $\widetilde C_L\widetilde C_L^*$ has the same two functions, with the two involution signs reversed. At $m=0$ these are $0,2$, while at $m=1$ they are

$$
f_-(1)=1,\qquad f_+(1)=3+2\sqrt2.
\tag{7}
$$

Fix any $0<\delta<1$. Let $P_L$ be the squared-singular-value outlier projection of $C_L^{\rm cl}(C_L^{\rm cl})^*$ in positive bath parity, with the same definition as the actual target:

$$
P_L=\mathbf1_{\{\operatorname{dist}(C_L^{\rm cl}(C_L^{\rm cl})^*,\{0,2\})>\delta\}}.
\tag{8}
$$

Continuity of (6), and the normalization factor tending to one, give two consequences for sufficiently large $L$.

First, some fixed $m_\delta>0$ satisfies $P_L\le\mathbf1_{|M_L|>m_\delta}$. In either parity sector the spectral distribution of $M_L$ under normalized trace is exactly that of an average of $r$ independent Rademacher signs: the three reserved modes absorb the parity constraint. Hence

$$
\boxed{\operatorname{rank}P_L/d\le2e^{-r m_\delta^2/2}\le C_\delta e^{-\kappa_\delta L}.}
\tag{9}
$$

Second, there is a fixed $\theta_\delta>0$ such that $P_L$ is the identity on all sectors with $M_L\ge1-\theta_\delta$. Thus it contains the entire reference Fock space of at most $4q$ excitations once $L$ is large enough:

$$
\boxed{\mathcal F_{\le4q}(\Omega)\cap\mathcal H_b^+\subseteq\operatorname{Ran}P_L.}
\tag{10}
$$

Indeed at most $4q$ occupied modes change $M_L$ by at most $8q/r=o(1)$, and both singular branches are strict outliers near $m=1$. This argument allows arbitrary superpositions and arbitrary states of the reserved modes. The opposite-parity $C^*C$ projection has the same properties.

## Independent spin rotation and exact overlap

Draw independent Haar spin rotations $U_R,U_S$, and define

$$
G=U_RG_L^{\rm cl}U_R^*,\qquad
C=e^{i\vartheta}U_SC_L^{\rm cl}U_S^*,
$$

with an independent uniform phase $\vartheta\in[0,2\pi)$. These two random operators are independent, and their laws are spin-conjugation invariant. Their window and outlier projections are

$$
Q=U_RQ_LU_R^*,\qquad P=U_SP_LU_S^*.
$$

Set $\Omega_S=U_S\Omega$. Because $Q$ has Clifford degree at most $4q$,

$$
U_S^*Q\Omega_S
=(U_S^*QU_S)\Omega\in\mathcal F_{\le4q}(\Omega).
$$

By (10), $Q\Omega_S$ therefore belongs to both $\operatorname{Ran}P$ and $\operatorname{Ran}Q$. It is nonzero almost surely. Conditional on $S$, the relative spin rotation is Haar; the squared norm is a nonnegative real-analytic function of that rotation and is not identically zero. For example its Haar average is $\operatorname{rank}Q/d>0$, since the chiral spin representation is irreducible. Irreducibility here also follows directly because even Majorana products belong to the spin group and span the full matrix algebra in a parity sector.

Consequently

$$
\boxed{
\|PQ\|=1\quad\text{almost surely},
\qquad \operatorname{rank}P/d\le Ce^{-\kappa L},
\qquad \operatorname{rank}Q/d=\Theta(L^{-1/2}).
}
\tag{11}
$$

The common unit vector is a coherent superposition of the simple bath eigenstates in the exact central window (3). No claim that an individual bath eigenstate lies in $P$ is made.

## Coefficient covariance and the dressing theorem

The comparison also matches the normalized iid coefficient covariances. In the Hermitian quartic basis, the coefficient vector of $G_L^{\rm cl}$ has Euclidean norm one. For $L\ge16$, spin averaging makes distinct coefficient covariances zero and all diagonal variances equal. One can see this without a representation-theory assumption: an even Majorana sign flip containing exactly one label in the symmetric difference of two distinct four-subsets changes the sign of their covariance, while leaving the law invariant; an additional label outside that difference makes the flip orientation preserving. Even signed permutations exchange the diagonal variances. The same sign action gives zero coefficient means. Thus

$$
\mathbb E g_Ig_J=\binom L4^{-1}\delta_{IJ}.
\tag{12}
$$

For the cubic operator write $C=(X+iY)/\sqrt2$ with Hermitian cubic $X,Y$. Its complex coefficient vector has squared norm one. Spin averaging gives diagonal complex covariance $\binom L3^{-1}I$, and the independent phase kills its complex pseudocovariance. Consequently

$$
\mathbb E x_Tx_U=\mathbb E y_Ty_U=\binom L3^{-1}\delta_{TU},
\qquad \mathbb E x_Ty_U=0.
\tag{13}
$$

The real cubic families are not independent or jointly Gaussian. The quartic coefficients are not jointly Gaussian either. Equations (12)–(13) are exact second-moment matches, not equality of laws.

The proof of [cubic-outlier-dressing.md](cubic-outlier-dressing.md) applies to this comparison ensemble as well: the bath has simple spectrum and spin-invariant law, its outlier projection is independent and exponentially small, and the low-degree dressing spaces rotate covariantly. Thus, for sufficiently small fixed $\alpha>0$, every coherent degree-$\alpha L$ dressing of every individual bath eigenstate still has exponentially small outlier weight, with exponentially high probability under this comparison law. This statement follows by applying that proof to the comparison distribution; it does not identify the comparison with the iid bath event.

The coexistence with (11) shows concretely that single-eigenstate dressing avoidance, independence, spin invariance, coefficient second moments and the correct window rank cannot by themselves control the coherent window norm.

## The supplied Jacobian excludes this clock

The stronger physical Jacobian input is not reproduced. In fact its failure is quantitative. Let

$$
G_0=\sum_{j=1}^n a_jS_j
$$

be any linear combination of independent commuting quartic involutions of this type, and let $K_0=\sqrt L G_0$. For a Majorana $\gamma_\ell$, conjugation flips precisely the generator signs whose supports contain $\ell$. Since every joint sign pattern occurs, an appropriate joint eigenvector realizes the maximal energy difference

$$
\Delta_\ell=2\sqrt L\sum_{j:\,\ell\in\operatorname{supp}S_j}|a_j|.
$$

It follows exactly that

$$
\boxed{
\|e^{-sK_0}\gamma_\ell e^{sK_0}\|
=\exp\left(2|s|\sqrt L\sum_{j:\,\ell\in\operatorname{supp}S_j}|a_j|\right).
}
\tag{14}
$$

In the clock (1), the largest dominant coefficient $a_q$ is bounded below by a fixed positive constant. Choosing any Majorana in that generator gives $\|\gamma_\ell(s)\|\ge e^{c|s|\sqrt L}$. After spin rotation the same statement holds for the correspondingly rotated Majorana, and the block Jacobian norm is rotation invariant.

The mixed-CAR similarity used in the preceding cavity note translates this into a violated Jacobian bound: its relevant diagonal block is similar to $\{\gamma_\ell(s),\gamma_\ell(s)^*\}/2$, whose norm is at least $\|\gamma_\ell(s)\|^2/2$. Hence, at any fixed nonzero physical $s$,

$$
\|D\gamma(2s)-I\|\ge\tfrac12e^{c'|s|\sqrt L}-1.
\tag{15}
$$

This diverges instead of satisfying the fixed-strip bound of the iid theorem.

There is a useful restricted complexity consequence. If a normalized independent commuting-stabilizer Hamiltonian satisfies $\|\gamma_\ell(s_*)\|\le B$ for every Majorana at some fixed $s_*>0$, then (14) gives

$$
|a_j|\le\frac{\log B}{2s_*\sqrt L}
\quad\text{for every nonzero coefficient},
$$

and $\sum_j a_j^2=1$ forces at least

$$
\boxed{\#\{j:a_j\ne0\}\ge\frac{4s_*^2}{(\log B)^2}\,L.}
\tag{16}
$$

More generally, coefficients outside any small remainder must carry their variance across linearly many such commuting terms. The logarithmic clock with a variance-one dominant part is therefore incompatible with the supplied imaginary-time estimate. This is a result for the independent commuting-stabilizer class, not a general lower bound on the Clifford degree of every spectral projector.

## Consequence for the actual open interface

An estimate of $\|P_{\rm out}\mathbf1_{|K_0-e|\le r}\|$ cannot follow from spin randomization and the two ranks alone, even after retaining the algebraic cubic outlier definition and simple quartic central spectrum. The explicit common vector in (11) demonstrates the failure at the required resonant width.

The iid Jacobian estimate is a concrete additional ingredient that excludes this mechanism; it has not yet been combined with the outlier geometry to bound a general coherent bath window. The real target remains a joint estimate using the interacting iid bath structure, rather than a general concentration statement for independently spin-rotated small subspaces. No counterexample to the iid strong subsystem ETH proposition is obtained.
