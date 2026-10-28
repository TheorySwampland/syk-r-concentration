# Deficit and control in the actual collision Schur equation

Date: 2026-10-28. Status: the exact Rees resummation, full control-cone equivalence, and finite-memory residual system below are proved. Their rank consequence and a proper closed residual module remain open. Independent review pending. This continuation starts from checkpoint `28623f0` and keeps the completed principal calculation frozen.

The unit [entry](../ENTRY.md) was reread in full. The accepted [principal factorization](collision-current-principal.md) is an input, not an actual-kernel conclusion. The present calculation retains higher moments, downward current feedback, every actual H,G coefficient, and arbitrary old-kernel controls. It shows why the principal graph can be used in a finite calculation at each current deficit, but also why a first-deficit test on that graph alone is not automatically the complete normal quotient.

## Actual splitting and deficit variable

Retain the actual family $A(t)=A_0+\Delta(t)$, its scalar-string partial inverse U, and

$$
Q=I-A_0U,\qquad K_0=\ker A_0,\qquad
\mathcal S(t)=Q\Delta(t)(I+U\Delta(t))^{-1}|_{K_0}.
\tag{1}
$$

Use the balanced filtration $\delta=\text{D current degree}-\text{C primitive index}$. The actual coefficient bound is $A_m\mathcal F_rS\subset\mathcal F_{r+m}T$. Choose compatible complements of this filtration in the actual primitive multiplicity spaces, using the same complements in every scalar string copy. Then $A_0,U,Q$ preserve the chosen grades. This is a specified vector-space splitting, not an assertion that the actual current filtration was a grading.

Let $D_S(\epsilon)$ and $D_T(\epsilon)$ act by $\epsilon^r$ in grade r. Define the exact Rees matrix

$$
\boxed{
\widehat A(t,\epsilon)
=D_T(\epsilon)^{-1}A(\epsilon t)D_S(\epsilon).}
\tag{2}
$$

A block of $A_m$ from grade r to grade s contributes $t^m\epsilon^{m+r-s}$. The coefficient bound makes every exponent nonnegative. Thus

$$
\widehat A(t,\epsilon)=A_0+\Delta_0(t)+\sum_{d\ge1}\epsilon^d V_d(t),
\tag{3}
$$

where $A_0+\Delta_0$ is precisely the full accepted balanced-current principal family, including all its actual principal Taylor coefficients. The sum in (3) is finite before taking inverses. Higher moments, repeated-site contractions, and downward blocks occur among the $V_d$; none is dropped.

Over $K((\epsilon))$, (2) is an exact change of variables and bases. At $\epsilon=1$ it is the original matrix. The grade-zero old-image inverse is still U.

## A finite path sum at each deficit

Put

$$
E_0(t)=(I+U\Delta_0(t))^{-1},\qquad
\mathcal S_0(t)=Q\Delta_0(t)E_0(t)|_{K_0},
$$

$$
Q_0(t)=Q-Q\Delta_0(t)E_0(t)U,
\qquad
V(t,\epsilon)=\sum_{d\ge1}\epsilon^dV_d(t).
$$

These are polynomial matrix functions of t. Indeed the actual source has balanced grades in $[-1,2q]$: in a source pair of primitive indices i,j the minimal D current degree is its spin $q-j$, while $i+j\le q+1$ in the even source and $i+j\le q$ in the odd source. Thus its minimal balanced grade is at least minus one. The upper bound follows from $\mathcal J_{2q}(Z)=T_D$ and $i\ge0$. Every coefficient of $U\Delta_0$ raises balanced grade by exactly its positive Taylor order. Its geometric inverse therefore terminates, and

$$
\deg_tE_0\le2q+1.
\tag{3a}
$$

The accepted [global current-annihilator theorem](collision-current-annihilator.md) sharpens this bound. The harmonic-cubic ideal annihilates the entire associated-graded D current module, including every field reached after a defect insertion and every old-kernel control. A principal path beginning at C index i can make at most i C primitive lowerings and at most four same-weight D-current steps. Hence

$$
\boxed{\deg_t(E_0|_{i_C=i})\le i+4,\qquad
\deg_tE_0\le\lfloor q/2\rfloor+4.}
\tag{3b}
$$

This is a bound on the full intervening principal propagation in (5), not only its original graph input. It does not assert that the nonprincipal matrices $V_d$ preserve the five-column graph or a fixed moment cutoff.

The actual target grades lie in $[0,2q]$: every target degree is at least $2q$, hence its primitive indices obey $i+j\le q$. The same argument bounds $\deg_tQ_0\le2q$. The exact Schur resolvent identity gives

$$
\boxed{
\widehat{\mathcal S}(t,\epsilon)
=\mathcal S_0(t)
+Q_0(t)V(t,\epsilon)
(I+E_0(t)UV(t,\epsilon))^{-1}E_0(t)|_{K_0}.}
\tag{4}
$$

Consequently, writing $\widehat{\mathcal S}=\sum_{d\ge0}\epsilon^d\mathcal S_d$, one has for $d\ge1$

$$
\boxed{
\mathcal S_d(t)
=Q_0(t)\sum_{h=0}^{d-1}(-1)^h
\sum_{\substack{d_0+\cdots+d_h=d\\d_i\ge1}}
V_{d_0}E_0U V_{d_1}\cdots E_0U V_{d_h}E_0|_{K_0}.}
\tag{5}
$$

There are at most d strictly nonprincipal insertions in (5). This is a finite polynomial correlated expression for each deficit, even though the fixed-current-degree expansion can contain arbitrarily long positive/negative paths. The whole principal propagation has been retained in $E_0$, rather than approximated by its first two coefficients. More precisely, a block of $\mathcal S_d$ from source grade r to target grade s has exactly Taylor degree $d+s-r$, whenever it is nonzero. In particular $\deg_t\mathcal S_d\le d+2q+1$.

On the completed graph the accepted theorem gives

$$
\mathcal S_0(t)\Gamma_q(z)=0,
\qquad
E_0(t)\Gamma_q(z)\text{ is polynomial of degree at most four.}
\tag{6}
$$

Only the rightmost $E_0$ in (5) has the sharper four-step restriction (6). After a $V_d$ insertion, its image need not remain in the five-column primary space. The intervening principal propagation is still finite by (3a), but replacing it by the same four-step graph lift would require a new invariant-module theorem. Equation (5) does not assume it.

## The complete control cone

The original old-kernel field is unrestricted apart from its prescribed leading term:

$$
k(t)=\Gamma_q(z)+\sum_{n\ge1}t^n k_n,
\qquad k_n\in K_0.
\tag{7}
$$

Let $K_0\langle s\rangle$ be its chosen balanced-grade components, and let $s_{\min},s_{\max}$ be their finite extreme grades. The graph is pure grade zero in this splitting: its C-degree-$\ell$ field $F_w^\ell z$ has D spin and current degree exactly $\ell$ whenever nonzero.

Under (2), the corresponding old-kernel coordinate is

$$
\widehat k(t,\epsilon)
=D_{K_0}(\epsilon)^{-1}k(\epsilon t)
=\sum_d\epsilon^d\kappa_d(t),
$$

$$
\boxed{
\kappa_d(t)=
\sum_{\substack{s_{\min}\le s\le s_{\max}\\n=s+d\ge0}}
t^{s+d}(k_{s+d})_s.}
\tag{8}
$$

The prescribed $n=0$ term is only $\Gamma_q(z)$ in grade zero. Thus each $\kappa_d$ is a finite polynomial in t with its coefficient of $t^{s+d}$ in $K_0\langle s\rangle$. For a free control, its exponent satisfies $s+d\ge1$.

Crucially, negative deficits are allowed:

$$
\boxed{d\ge1-s_{\max}\quad\text{for free controls},}
\tag{9}
$$

and the lower bound is finite. A later source coefficient may have balanced grade greater than its Taylor order. Such a coefficient is an admissible original control in (7), even though it has negative epsilon degree in (8). Excluding it would impose the unproved extra condition $k_n\in\mathcal F_nK_0$.

For this current module, $\mathcal J_{2q}(Z)=T_D$ when $Z\ne0$. Hence one may use $s_{\max}\le2q$ as a uniform finite bound, although the exact extreme grade can be smaller. No elimination conclusion follows from this ambient bound.

Conversely every family of polynomials $\kappa_d$ satisfying (8), the leading-term condition, and the coefficient-grade constraint reconstructs exactly one old-kernel field (7). At each fixed Taylor order only finitely many grades contribute, so evaluating the reconstructed epsilon expression at one is well defined t-adically. Thus (8) is an exact control-cone equivalence, not a restricted ansatz.

## Full residual recurrence

Let $d_* = \min(0,1-s_{\max})$. The actual Schur equation is equivalent to

$$
\boxed{
\mathcal S_0(t)\kappa_d(t)
+\sum_{e=1}^{d-d_*}\mathcal S_e(t)\kappa_{d-e}(t)=0
\quad(d\ge d_*),}
\tag{10}
$$

with $\kappa_d=0$ below $d_*$ and with the finite polynomial cone from (8) imposed at every stage. This includes every row of the actual old-cokernel target. At each deficit the path sum is finite, and only finitely many earlier control deficits occur. The displayed matrices are polynomial, so this is a finite polynomial equation for that stage without altering the actual family.

The first equation on a negative leading control is $\mathcal S_0\kappa_{d_*}=0$. Such controls may propagate into the deficit-zero or positive equations through the genuine $\mathcal S_e$. Therefore the first residual on $\Gamma_q(z)$ alone is not automatically a well-defined map on the complete eventual kernel quotient. A valid graph-only residual would require a proof that the negative-deficit control cone can be eliminated, or an explicit simultaneous quotient retaining its image.

## A finite-memory actual residual system

The common Taylor factors in (10) can be removed without losing the control cone. A grade-s component of its deficit-d equation always has the factor $t^{d+s}$. Put

$$
u_d=\kappa_d(1),\quad E_*=E_0(1),\quad Q_*=Q_0(1),\quad
\Sigma_0=\mathcal S_0(1),\quad V_e^*=V_e(1).
$$

The vector $u_d$ retains its grade components; in grade s it is the actual original control coefficient of Taylor order $s+d$. Thus its allowed-grade mask is exactly (8), not a new free vector in every grade.

Let $x_d$ denote the correspondingly reindexed complete source coefficient. Principal resummation gives the exact finite-memory system

$$
\boxed{
x_d=E_*u_d-E_*U\sum_{e=1}^{E_{\max}}V_e^*x_{d-e},}
$$

$$
\boxed{
0=\Sigma_0u_d+Q_*\sum_{e=1}^{E_{\max}}V_e^*x_{d-e}.}
\tag{11}
$$

Here $E_{\max}=\max\{e:V_e\ne0\}$ is finite and satisfies the actual-family bound

$$
E_{\max}\le3q+1.
\tag{12}
$$

Indeed a nonprincipal block has deficit $e=m+r-s$, with $m\le q+1$, source grade $r\le2q$, and target grade $s\ge0$. All matrices in (11) are the actual correlated coefficient maps, their specified old-image inverse, or the finite full-principal propagator. No numerical rank or independently chosen feedback matrix enters.

To verify (11), solve the old-image equation after separating the principal part:

$$
\widehat x=E_0\widehat k-E_0UV\widehat x.
$$

Its old-cokernel output is $\mathcal S_0\widehat k+Q_0V\widehat x$. Take epsilon coefficients and remove the common Taylor monomial in each grade. This gives exactly (11). Conversely restore those monomials using (8); the original old-image and old-cokernel equations follow. The source masks are preserved: principal propagation only increases grade, and every nonprincipal coefficient carries positive original Taylor order.

Thus (11), with the finite negative-deficit initial band and the exact masks from (8), is equivalent to the full actual Schur/control problem (1), (7). It is a finite correlated residual-state recurrence. It does not yet prove that its controlled invariant space is zero, or that the extra graph has a nonzero actual kernel extension.

The next module to characterize is the principal-kernel polynomial controls allowed by (8), together with their images under the finite matrices in (11). The accepted principal factorization identifies one large part of its seed, but does not classify the whole seed or its controlled invariant closure. In particular neither the four-step graph lift nor the positive-deficit expansion permits the negative initial control band to be discarded.

No finite model instance, numerical exterior rank, RESULT edit, or commit was used.
