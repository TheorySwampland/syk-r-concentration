# Fixed-probe transfer moment and its stationary corrector

Status: the first two normalized even transfer-moment matrices for a fixed finite Majorana family admit an exact-state positive-corrector reduction, with operator error $O_{L^p}(N^{-1})$ uniformly over all eigenspaces. The imaginary entry is retained explicitly. Combining stationarity with the fixed-root quadratic estimate also expresses each quadratic covariance as the expectation of one pure-second-chaos sextic tensor, with uniform error $O_{L^p}(N^{-1/2})$. That tensor has limiting squared trace norm $5/2$, so it is not globally small. No estimate suppressing its adaptive eigenstate expectation is proved. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The inputs are the [scalar Hessian Gram](scalar-hessian-gram.md), the [fixed-probe quadratic-noise estimate](fixed-probe-current-noise.md), and the physical analytic strip used in [uniform-breaking-strength.md](uniform-breaking-strength.md). No previous algebra diagnostic is rerun.

The [cubic-probe extension](fixed-cubic-probe-corrector.md) supplies the corresponding positive-corrector identities for a disjoint Majorana/cubic pair, with a pure-second-chaos seven-form and error $O_{L^p}(N^{-1/2})$. That pair is the one used by the matrix-moment criterion for a local quartic observable.

## Normalization

Write

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom N4,
\qquad K=\sqrt N G,\qquad \delta=\operatorname{ad}_G,
$$

and define

$$
d_a=\tfrac12[\gamma_a,G],\qquad
x_a=[G,d_a]=-\tfrac12\delta^2\gamma_a.
$$

The operators $d_a$ are anti-Hermitian cubic polynomials, while $x_a$ are Hermitian and have Clifford degrees one and five. Let $P_E$ be the entire eigenspace of $G$ at $E$, and fix finitely many Majoranas. The operator-valued transfer moments on that source eigenspace are

$$
\mathsf T_r(E)_{ab}
=\left(\frac N{16}\right)^r
P_E\gamma_a(G-E)^{2r}\gamma_bP_E,
\qquad r\ge0.
\tag{1}
$$

For a normalized $\psi\in\operatorname{Ran}P_E$, their scalar matrices coincide with $T_r(\psi)$ in [transfer-christoffel-criterion.md](transfer-christoffel-criterion.md). In particular,

$$
T_0(\psi)=I-i\Gamma_\psi,
\qquad \Gamma_{ab}=\langle\psi,i\gamma_a\gamma_b\psi\rangle
\quad(a\ne b),
$$

and

$$
\mathsf T_1(E)_{ab}=\frac N4P_Ed_a^\dagger d_bP_E,
\qquad
\mathsf T_2(E)_{ab}=\frac{N^2}{64}P_Ex_ax_bP_E.
\tag{2}
$$

The norm of a fixed-size moment matrix below is its full auxiliary-by-spin operator norm. All errors are simultaneous over the eigenspaces; no eigenstate union bound is used.

## Exact linear current and the five-form corrector

Use the real scalar contraction Gram from the Hessian calculation,

$$
T_{ab}=\sum_{i<j<k}J_{aijk}J_{bijk},
\qquad J_I=g_I/\sqrt M.
$$

Then

$$
\boxed{\mathsf P_1x_a=-2\sum_bT_{ab}\gamma_b.}
\tag{3}
$$

Indeed, trace cyclicity gives

$$
\tau(\gamma_bx_a)
=\tau([\gamma_b,G]d_a)=2\tau(d_bd_a)=-2T_{ab}.
$$

Set

$$
U_a=\mathsf P_5x_a,
\qquad W_a=\frac N8U_a,
\qquad B=\frac N4T.
\tag{4}
$$

Each $W_a$ is a Hermitian Clifford five-form and is pure second Gaussian chaos. Its only possible lower Gaussian chaos would be constant, whereas the mean of $x_a$ has Clifford degree one.

The scalar Gram theorem gives

$$
\|B-I\|_{L^p}=O_p(N^{-1}),
\tag{5}
$$

and $\|B-I\|\le C/N$ with failure at most $Ce^{-cN}$. The same analytic strip used for the uniform breaking bound gives, by second Cauchy differentiation,

$$
\|\delta^2\gamma(v)\|\le C/N
\qquad (v\in\mathbb R^N,\ \|v\|=1)
$$

on one common event. Equations (3)–(4) therefore imply $\|W(v)\|\le C$ on that event, simultaneously in real directions. Crude fixed-degree polynomial bounds on its exponentially small complement give $\|W(v)\|_{L^p}=O_p(1)$ for each fixed $p$.

For $\psi\in\operatorname{Ran}P_E$, put $X_E=N(G-E)^2/16$. The exact current identity yields

$$
\boxed{\quad
X_E\gamma_a\psi
=\sum_b B_{ab}\gamma_b\psi-W_a\psi.
\quad}
\tag{6}
$$

Thus

$$
(1-X_E)\gamma_a\psi=W_a\psi-\varepsilon_a(\psi),
\qquad
\varepsilon_a(\psi)=\gamma((B-I)e_a)\psi.
\tag{7}
$$

For real vectors, $\|\gamma(v)\|=\|v\|$, so $\|\varepsilon_a\|\le\|B-I\|$ uniformly in every normalized state. This error estimate uses the scalar Gram in auxiliary operator norm; it does not treat a disorder-selected state as independent of the coefficients.

## First two matrix moments

Define the operator matrices

$$
\mathcal S(E)_{ab}
=\frac12P_E(\gamma_aW_b+W_a\gamma_b)P_E,
\qquad
\mathcal G_W(E)_{ab}=P_EW_aW_bP_E.
$$

The second matrix is positive: it is the Gram of the full columns $W_aP_E$. Applying (6) on the right and its adjoint on the left, then averaging, gives

$$
\boxed{\quad
\mathsf T_1(E)=\mathsf T_0(E)-\mathcal S(E)
+O_{L^p}(N^{-1}).
\quad}
\tag{8}
$$

Applying (7) to the positive polynomial Gram gives

$$
\boxed{\quad
\mathsf T_2(E)-2\mathsf T_1(E)+\mathsf T_0(E)
=\mathcal G_W(E)+O_{L^p}(N^{-1}).
\quad}
\tag{9}
$$

Both errors are uniform over all exact eigenspaces, hence over every fixed central band. Their constants depend only on the number of prescribed probes and $p$. They follow by multiplying the $O(N^{-1})$ vector error in (7) by the uniformly bounded current vectors; no physical operator factors are reordered.

For orientation, the diagonal corrector variance is explicitly

$$
\mathbb EW_a^2
=\frac{3N(N-4)(N-5)}{(N-1)(N-2)(N-3)}I
=(3+O(N^{-1}))I.
\tag{10}
$$

To obtain this without a new count, use Clifford orthogonality in (3):

$$
\mathbb E\sum_a\tau U_a^2
=j_N-4\mathbb E\operatorname{Tr}(T^2),
$$

where $j_NI=\mathbb E\sum_a x_a^2$. The retained formulas give $j_N=256/N+O(N^{-2})$ exactly as in [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md), and
$\mathbb E\operatorname{Tr}(T^2)=16/N+4(N-2)/M$.
Permutation symmetry and multiplication by $N^2/64$ give (10), including its displayed rational form. Wick pairing makes the expectation scalar.

Equation (10) is an annealed identity. It is not a conditional or adaptive-eigenstate replacement of $\mathcal G_W(E)$.

## The imaginary entry

For $a\ne b$, set

$$
\Omega_{ab}
=\frac1{4i}\bigl([\gamma_a,W_b]-[\gamma_b,W_a]\bigr).
\tag{11}
$$

This is a Hermitian, auxiliary-antisymmetric, pure-second-chaos Clifford six-form. Taking the imaginary part of (8) gives

$$
\boxed{\quad
\operatorname{Im}T_1(\psi)_{ab}
=-\Gamma_{ab}(\psi)-\langle\Omega_{ab}\rangle_\psi
+O_{L^p}(N^{-1}),
\quad}
\tag{12}
$$

with one error uniform over exact states. In contrast, the real symmetric part of $\mathcal S$ is the quartic tensor

$$
\frac12(\mathcal S_{ab}+\mathcal S_{ba})
=\frac12P_E(\partial_aW_b+\partial_bW_a)P_E.
$$

The exact differentiated-current identity

$$
\partial_bx_a=\{d_a,d_b\}+[G,H_{ab}]
$$

and $H_{ab}=-H_{ba}$ give

$$
\partial_aW_b+\partial_bW_a
=-\frac N2\mathsf P_4(H^2)_{ab}.
$$

Thus (8) agrees with the scalar-plus-quartic real Gram decomposition, while (12) retains the sextic imaginary entry that a real quadratic form cannot detect.

The target limits $T_1\to I$ and $T_2\to4I$ would imply

$$
\mathcal G_W(\psi)\to3I-i\Gamma_\psi
$$

up to their moment errors. They would also require $\langle\Omega_{ab}\rangle\to-\Gamma_{ab}$ by (12). Centering $W$ in Gaussian probability does not make either adaptive expectation vanish.

## A stationary sextic representation of covariance

Let

$$
A_{ab}=i\gamma_a\gamma_b,\qquad
S_{ab}=\mathsf P_6\delta^2A_{ab},
\qquad
\alpha_N=\frac{32(N-4)}{N(N-1)}.
$$

The exact product rule gives

$$
\delta^2A_{ab}
=-2i(x_a\gamma_b+\gamma_ax_b)+8i d_ad_b.
\tag{13}
$$

Only Clifford degrees two and six occur. The [fixed-root quadratic estimate](fixed-probe-current-noise.md) uses

$$
X_a=\frac{i\sqrt N}{2}d_a,
\qquad
Y_{ab}=\frac1{2i}[X_a,X_b]=\frac{iN}{8}[d_a,d_b]
$$

and proves

$$
\mathbb EY_{ab}=-\frac3{N-1}A_{ab},
\qquad
\|\mathsf P_2Y_{ab}-\mathbb EY_{ab}\|_{L^p(\mathrm{op})}
=O_p(N^{-1/2}).
\tag{14}
$$

Inserting (3) into the degree-two part of (13), and using
$\mathsf P_2(d_ad_b)=-4i\mathsf P_2Y_{ab}/N$, gives

$$
\boxed{\quad
\mathsf P_2\delta^2A_{ab}
=\alpha_N A_{ab}+\mathcal E_{ab},
\qquad
\|\mathcal E_{ab}\|_{L^p(\mathrm{op})}=O_p(N^{-3/2}).
\quad}
\tag{15}
$$

The coefficient is $32/N-96/[N(N-1)]$. The scalar Gram error contributes only $O(N^{-2})$; the larger error is the centered quadratic part in (14).

Define the dimensionless stationary corrector

$$
Z_{ab}=-\alpha_N^{-1}S_{ab}.
\tag{16}
$$

This is a Hermitian pure-second-chaos Clifford six-form. Exact stationarity gives $P_E\delta^2A_{ab}P_E=0$, so (15) proves

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)}
\|P_E(A_{ab}-Z_{ab})P_E\|
=O_{L^p}(N^{-1/2}).
\quad}
\tag{17}
$$

The statement includes every vector in every degenerate eigenspace. It is not a bound on $A_{ab}-Z_{ab}$ outside eigenspace compression.

The relation to the two moment entries is explicit. Equations (11) and (13) give, as a full operator identity,

$$
S_{ab}=\frac{32}{N}\left(\Omega_{ab}+\mathsf P_6Y_{ab}\right),
\qquad
\boxed{Z_{ab}=-\frac{N-1}{N-4}
\left(\Omega_{ab}+\mathsf P_6Y_{ab}\right).}
\tag{18}
$$

Thus the stationary sextic corrector combines the leading imaginary current Gram with the gamma-to-five-form current correlation. The same-Hamiltonian dependence remains in these two expectations.

## Natural size and remaining estimate

The normalized stationary tensor has nonvanishing annealed size:

$$
\boxed{\mathbb E\tau Z_{ab}^2=\frac52+O(N^{-1}).}
\tag{19}
$$

Indeed, the retained [fixed-degree dynamical moment theorem](dynamical-limit.md) applies to the degree-two probe $A_{ab}$. The limiting fourth moment is that of $\mu^{*2}$,

$$
2\cdot1024+6\cdot16^2=3584.
$$

Hence $\mathbb E\tau(\delta^2A_{ab})^2=3584N^{-2}+O(N^{-3})$. The mean of its degree-two component is exactly $\alpha_NA_{ab}$, because the quartic conjugation channel gives $\mathbb E\delta^2A_{ab}=\alpha_NA_{ab}$. Its centered degree-two contribution has squared Hilbert–Schmidt expectation $O(N^{-3})$ by (15). Clifford orthogonality therefore gives

$$
\mathbb E\tau S_{ab}^2
=(3584-1024)N^{-2}+O(N^{-3}),
$$

which proves (19). In particular a full-space $o_{L^2}(1)$ operator bound for $Z_{ab}$ is impossible. This is not a lower bound on any exact-eigenstate diagonal.

The stationarity error can also be quantified for approximate eigenvectors. On the common directional Jacobian event, $\|\delta A_{ab}\|\le C N^{-1/2}$. For a normalized $\phi$ with $\|(G-E)\phi\|\le\varepsilon$,

$$
|\langle\phi,\delta^2A_{ab}\phi\rangle|
\le2\varepsilon\|\delta A_{ab}\|
\le C\varepsilon N^{-1/2}.
$$

Consequently (15)–(16) give, with a common random error $r_N=O_{L^p}(N^{-1/2})$,

$$
\boxed{\quad
|\langle A_{ab}-Z_{ab}\rangle_\phi|
\le r_N+C\sqrt N\,\varepsilon.
\quad}
\tag{20}
$$

Thus transferring this stationary identity from a basis chosen independently of incident coefficients would require eigenvector residual $o(N^{-1/2})$ in the variance-one normalization. An incident perturbation of its natural size $O(N^{-1/2})$ leaves an order-one error in (20). Conditional fixed-basis isotropy alone does not remove that error.

The fixed-pair ETH target is now equivalent, up to (17), to vanishing of the exact-state expectation of this specified sextic tensor uniformly on the central band. The first transfer moment separately requires control of the quartic symmetric Gram and of $\mathsf P_6Y_{ab}$; equations (8)–(18) do not supply those adaptive bounds. The positive corrector identity (9) provides a precise common formulation for subsequent matrix-moment estimates, rather than replacing them by flavor averages or annealed scalar contractions.
