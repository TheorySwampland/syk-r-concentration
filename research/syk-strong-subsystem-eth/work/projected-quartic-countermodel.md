# A quartic countermodel to a global-complexity implication

Status: complete proposed argument, not independently reviewed. A Gaussian quartic coefficient projection has the full optimized low-excitation mass bound, small Gaussian overlap, and extensive covariance deficit proved in [positive-density-virial.md](positive-density-virial.md), yet every selected eigenstate has an exactly pure first mode. This is not the iid ensemble of the problem and is not spin-rotation invariant. It isolates a limitation of the global-complexity conclusions as a route to local ETH.

The [entry](../ENTRY.md) was read in full on resumption. No assertion about the iid exact eigenstates is negated by this construction.

## Projected ensemble

Let $N=8k+2=2n$, $L=N-2=8k$, and $M=\binom N4$. Couple the original iid Hamiltonian to

$$
H_N^{(0)}=-M^{-1/2}
\sum_{I\subset\{3,\ldots,N\},\ |I|=4}J_I\gamma_I
=I_2\otimes\sqrt{a_0}\,G_L,
\qquad
a_0=\frac{\binom{N-2}{4}}{\binom N4}
=\frac{(N-4)(N-5)}{N(N-1)},
\tag{1}
$$

where $G_L$ is variance-one iid quartic SYK on the bath. The Jordan–Wigner strings from four bath Majoranas cancel, giving the tensor-product identity.

In the positive total-parity sector, the eigenstates are

$$
|0\rangle\otimes\phi_+,
\qquad
|1\rangle\otimes\phi_-,
\tag{2}
$$

where $\phi_\pm$ are bath eigenstates of the indicated parity. Almost surely all eigenvalues in this selected sector are simple, as shown below. In particular the supremum over vectors in eigenspaces introduces no additional states.

For every state in (2), its first-mode trace distance from $I_2/2$ is exactly one. The global Gaussian spectral law makes the prescribed central band nonempty with probability tending to one, since $a_0\to1$. Therefore

$$
\boxed{\Delta_{N,1}(H_N^{(0)})\xrightarrow{\Pr}1.}
\tag{3}
$$

## Postselection of an optimized excitation space

Let $V_s:\mathcal H_b\to\mathcal H_N$ be $V_s\phi=|s\rangle\otimes\phi$, for $s\in\{0,1\}$. For every global Bogoliubov frame $R$ and each outcome $s$, there is a bath Bogoliubov frame $R_{b,s}$ such that, for every integer $r\ge0$,

$$
\boxed{
V_s^*P_{R,\le r}V_s\le P_{R_{b,s},\le r},
\qquad s=0,1.
}
\tag{4}
$$

For each outcome, the same bath frame works for every $r$. It depends only on the global Gaussian vacuum and the outcome, not on the tested bath vector. In particular there is no additive loss in excitation number.

### One-mode Gaussian Schmidt form

Every pure global Gaussian vacuum $\Omega_R$ has a one-mode Schmidt form in which its two bath components lie in the vacuum-plus-one-excitation sector of a single bath frame. Up to phases and exchanging the two local occupations, the form is

$$
\Omega_R=u|0\rangle\otimes\Omega_b
+v|1\rangle\otimes b_1^\dagger\Omega_b,
\qquad |u|^2+|v|^2=1.
\tag{5}
$$

An odd-parity vacuum has the analogous form with the two bath components interchanged. Cases with a zero component are included.

Here is an elementary covariance derivation. A pure Gaussian covariance satisfies $\Gamma^2=-I$. Its $2\times2$ first-mode block is $\alpha J_2$. If $B$ is its cross block, purity gives $BB^T=(1-\alpha^2)I_2$. When $|\alpha|<1$, the two rows of $B$ define an orthogonal bath two-plane, and the off-diagonal purity equation makes that plane invariant under the bath covariance. Its orthogonal complement has pure covariance. A bath orthogonal rotation therefore isolates one bath mode entangled with the first mode and leaves all remaining bath modes in a Gaussian vacuum. The resulting two-mode pure state has either even form $u|00\rangle+v|11\rangle$ or odd form $u|01\rangle+v|10\rangle$. If $|\alpha|=1$, the first mode already factors and the bath state is Gaussian. This proves (5), including both frame orientations.

To retain the exact excitation cutoff, take $u,v\ge0$ by phase choices and use creators adapted to the entangled pair,

$$
\beta_0^\dagger=u a^\dagger-vb_1,
\qquad
\beta_1^\dagger=u b_1^\dagger+v a.
\tag{6}
$$

Changing the orthonormal basis of quasiparticle creators for a fixed vacuum does not change the total quasiparticle-number operator or its low-excitation subspaces. Thus the adapted creators may be used for $P_{R,\le r}$. The pair states of global excitation number $0,1,1,2$ are, respectively,

$$
u|00\rangle+v|11\rangle,\qquad
|10\rangle,\qquad|01\rangle,\qquad
u|11\rangle-v|00\rangle.
$$

Postselecting the first occupation to zero gives $u|0\rangle,0,|1\rangle,-v|0\rangle$. Their bath excitation counts relative to $|0\rangle$ are at most the corresponding global counts. Postselecting it to one gives $v|1\rangle,|0\rangle,0,u|1\rangle$; relative to the occupied Gaussian bath vacuum $|1\rangle$, the same degree comparison holds using the hole creator. The other bath creators add exactly the same excitation count. The argument includes $u=0$ and $v=0$, and the odd-parity version follows by exchanging a local or bath occupation.

It follows that $V_s^*\mathcal F_{\le r}(R)\subseteq\mathcal F_{\le r}(R_{b,s})$. Therefore $V_s^*P_{R,\le r}=P_{R_{b,s},\le r}V_s^*P_{R,\le r}$. The positive contraction $V_s^*P_{R,\le r}V_s$ is supported in $P_{R_{b,s},\le r}$, proving (4).

By iterating this argument, postselection onto any fixed Fock occupation pattern of any number of physical modes also preserves the cutoff $\le r$, in a suitable remaining-mode Bogoliubov frame. No excitation shift accumulates.

### Exact Gaussian-fidelity transfer

Each nonzero bath component obtained by projecting a pure Gaussian vacuum onto $|s\rangle$ is itself a pure Gaussian state: the two possibilities in (5) are a Gaussian vacuum and that vacuum with one quasiparticle occupied. Its squared norm is at most one. Conversely $|s\rangle\otimes\Omega_b$ is a global Gaussian state for every bath Gaussian state. Therefore

$$
\boxed{
\sup_{\Omega\ {m global\ Gaussian}}
|\langle\Omega,|s\rangle\otimes\phi\rangle|^2
=\sup_{\Omega_b\ {m bath\ Gaussian}}
|\langle\Omega_b,\phi\rangle|^2.
}
\tag{7}
$$

This also follows from the exact-cutoff lemma at $r=0$; the explicit component argument shows equality.

## Transfer of the global restriction

The positive-density theorem applies to the iid quartic bath on $L=8k$ Majoranas, at every energy and in both parity sectors. Its proof and statement do not require $L\equiv2\pmod8$. On its event of probability at least $1-Ce^{-cL}$, every bath eigenstate and every bath frame satisfy

$$
\langle\phi,P_{R_b,\le t}\phi\rangle
\le C\left(\frac{t+24}{\rho_0(n-1)+24}\right)^\alpha
\quad(0\le t\le\rho_0(n-1)).
$$

Combining with (4) gives, simultaneously for every eigenstate in (2) and every global frame,

$$
\boxed{
\langle\psi,P_{R,\le r}\psi\rangle
\le C\left(\frac{r+24}{\rho_0(n-1)+24}\right)^\alpha,
\qquad r\le\rho_0(n-1).
}
\tag{8}
$$

After harmless changes of constants and cutoff density, this has the same form as the original global bound. In particular, every optimized sublinear excitation sector has vanishing eigenstate weight. Equation (7) transfers the Gaussian-overlap bound $Cn^{-\alpha}$ without an excitation shift.

The covariance and optimized mean excitation transfer even more directly. For a product eigenstate,

$$
\Gamma(\psi)=\pm J_2\oplus\Gamma(\phi).
$$

Its canonical covariance singular values are therefore $1$ together with the bath singular values. Hence

$$
\min_R\langle\psi,\mathcal N_R\psi\rangle
=\min_{R_b}\langle\phi,\mathcal N_{R_b}\phi\rangle
\ge c(n-1),
\tag{9}
$$

and

$$
\sum_{a<b}|\Gamma_{ab}(\psi)|^2
=1+\sum_{a<b}|\Gamma_{ab}(\phi)|^2
\le1+(1-c)(n-1)
\le(1-c/2)n
\tag{10}
$$

for sufficiently large $n$. The covariance-matched Gaussian entropy likewise equals the bath value, because the extra pure mode contributes zero entropy.

Thus the full optimized excitation-mass bound, extensive optimized mean number, polynomially small Gaussian overlap, and extensive covariance deficit all coexist with an exactly pure fixed first mode.

## Simplicity of the selected spectrum

It suffices to show that iid quartic SYK on $L=8k$ bath Majoranas has simple spectrum on the full bath space almost surely. The full discriminant is a polynomial in the quartic coefficients. The following quartic point makes it nonzero.

In each block of eight Majoranas, choose the four quartic supports

$$
1234,\qquad1256,\qquad1357,\qquad5678.
$$

Their intersections have even size, so the associated Hermitian involutions commute. Their binary supports are independent. Over $k$ disjoint blocks, this gives $4k=L/2$ independent commuting quartic involutions. Every joint sign projector has trace one: all nontrivial products have nonempty Majorana support and zero full trace. The full Hilbert space consequently has one vector for each sign pattern.

Give these generators coefficients $1,2,4,\ldots,2^{4k-1}$. Their signed sums are distinct, so the resulting quartic Hamiltonian has simple full spectrum. Thus the discriminant polynomial is not identically zero and vanishes with probability zero under the continuous Gaussian law.

In particular the two bath parity spectra are disjoint almost surely. The selected positive-parity spectrum of (1), which consists of one copy of their union, is therefore simple. The tensor-product Hamiltonian has a degeneracy across the two total-parity sectors, but this does not affect the specified sector.

## Size of the coefficient projection

The deleted quartic supports are those containing at least one of the first two Majoranas. Their count is

$$
d_N=2\binom{N-2}{3}+\binom{N-2}{2},
\qquad
\frac{d_N}{M}=1-a_0
=\frac{4(2N-5)}{N(N-1)}
=\frac8N+O(N^{-2}).
\tag{11}
$$

Thus only an $O(N^{-1})$ fraction of the iid coefficient variances is removed. If $\Pi$ denotes the coefficient-space projection, the projected covariance is $\Pi$, with

$$
\frac{\|I-\Pi\|_{\mathrm F}}{\|I\|_{\mathrm F}}
=\sqrt{d_N/M}=O(N^{-1/2}),
\qquad
\|I-\Pi\|_{\mathrm{op}}=1.
$$

The two coefficient laws are nevertheless mutually singular because the projected law sets $d_N$ coordinates exactly to zero. This is not closeness in total variation to the iid law.

Under the natural common-coupling realization, the [cavity operator estimate](cavity-route.md) gives

$$
\mathbb E\|H_N-H_N^{(0)}\|^2\le C/N.
\tag{12}
$$

The variant $I_2\otimes G_L$ has variance-one normalization and the same eigenvectors. It also differs from $H_N$ by $O_{\Pr}(N^{-1/2})$ in operator norm, since $1-\sqrt{a_0}=O(N^{-1})$ and $\|G_L\|=O_{\Pr}(\sqrt N)$.

The operator difference is much larger than microscopic level spacings. Equation (12) therefore does not transfer the product eigenvectors to iid SYK and is not a counterexample to the research target.

## Consequence

The global excitation and covariance restrictions cannot by themselves establish local subsystem ETH, even among Gaussian Hamiltonians of exactly quartic Majorana degree. A further argument must use how the iid couplings involving the selected mode affect exact eigenstates. The present countermodel removes those couplings completely; the missing coefficient fraction and the physical norm distance tend to zero, while the local eigenstate defect remains maximal for one mode.
