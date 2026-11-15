# Odd Abel averaging and the actual breaking defect

Status: complete proposed positive operator comparison, not independently reviewed. On the iid imaginary-time Jacobian event, loss of norm under a Majorana Abel average controls the Abel-averaged incident breaking square, up to an arbitrarily small fixed scalar error. The coefficient stays bounded below uniformly as damping decreases to zero. The resulting positive echo bound retains the dynamically averaged near-zero breaking projection explicitly. The iid growing-moment theorem then makes a fixed nearly unit singular subspace exponentially small in relative rank, simultaneously for all $0<\kappa\le1$. This does not bound the operator norm of the Abel average or the conditional mean of the worst-state echo criterion.

The [entry](../ENTRY.md) and [sign-reversed resolvent formulation](sign-reversed-resolvent.md) were read before this continuation. The argument uses the actual quartic Hamiltonian and its breaking block. No conversion of a trace CAR estimate to operator norm is assumed.

## Operator and normalization

Let $K=\sqrt N H_N$, fix a coordinate Majorana $\gamma=\gamma_a$, and write

$$
K_0=\frac12(K+\gamma K\gamma),
\qquad V=\frac12(K-\gamma K\gamma),
\qquad K'=\gamma K\gamma=K_0-V.
\tag{1}
$$

Then $\gamma V\gamma=-V$ and $\gamma$ commutes with $V^2$. For real time, put $\Gamma(t)=e^{itK}\gamma e^{-itK}$. Define

$$
w_\kappa(t)=\frac\kappa2e^{-\kappa|t|},
\qquad
M_\kappa=\int_{\mathbb R}w_\kappa(t)\Gamma(t)\,dt,
\qquad \kappa>0.
\tag{2}
$$

The operator $M_\kappa$ is odd and Hermitian, with $\|M_\kappa\|\le1$. Its echo is exactly

$$
\mathcal A_\kappa=M_\kappa\gamma
=\int w_\kappa(t)e^{itK}e^{-itK'}\,dt.
\tag{3}
$$

Thus, with the notation of [the resolvent note](sign-reversed-resolvent.md),

$$
\kappa=2\eta,
\qquad
\mathcal D_\eta=I-\operatorname{Re}\mathcal A_\kappa.
\tag{4}
$$

These identities are first written on the full fermionic Hilbert space. All their even operators can then be restricted to either parity sector.

## Norm deficit as a positive variance

The unitarity $\Gamma(t)^2=I$ and the definition of the mean imply the exact operator identity

$$
\boxed{
B_\kappa:=I-M_\kappa^2
=\int w_\kappa(t)(\Gamma(t)-M_\kappa)^2\,dt\ge0.
}
\tag{5}
$$

This identity retains coherent vectors: its right-hand side is an operator, not a trace variance.

For any real integrable kernel $k$ with $\int k=0$, weighted Cauchy–Schwarz gives

$$
\left(\int k(t)\Gamma(t)\,dt\right)^2
\le\left(\int\frac{|k(t)|^2}{w_\kappa(t)}\,dt\right)B_\kappa.
\tag{6}
$$

Indeed the zero integral permits replacement of $\Gamma(t)$ by $\Gamma(t)-M_\kappa$. Apply Hilbert-space Cauchy–Schwarz to the resulting vector integral for every input vector; the integral is Hermitian because $k$ is real. No commutation between different times is used.

## Recovering the actual current with a bounded error

For $K=\sqrt N H_N$, the coefficient parameter in the supplied imaginary-time theorem satisfies

$$
J_N^2=\frac{N^4}{6\binom N4}\le9\qquad(N\ge10).
$$

Set $s_0=(532\cdot3)^{-1}$. The [imaginary-time argument](kramers-window-mass.md) supplies one event of failure at most $2e^{-N}$ on which

$$
\|\Gamma(z)\|\le2\qquad(|\operatorname{Im}z|\le s_0).
$$

Cauchy differentiation at any real time, on a circle of radius $s_0/2$, therefore gives

$$
\sup_{t\in\mathbb R}\|\Gamma'''(t)\|
\le C_3:=96/s_0^3.
\tag{7}
$$

For $0<h\le s_0/2$, choose the explicit odd kernel

$$
k_h(t)=\frac{3t}{2h^3}\mathbf1_{[-h,h]}(t),
\qquad
D_h=\int k_h(t)\Gamma(t)\,dt.
$$

Its zeroth and second moments vanish and its first moment equals one. Taylor's formula and (7) consequently show

$$
D=i[K,\gamma]=\Gamma'(0),
\qquad
\|D-D_h\|\le\delta_h:=C_3h^2/10.
\tag{8}
$$

The weighted kernel norm is bounded by

$$
\int\frac{|k_h(t)|^2}{w_\kappa(t)}\,dt
\le\frac{3e^{\kappa h}}{\kappa h^3}=:C_{\kappa,h}.
\tag{9}
$$

Equations (6), (8), and $(X+Y)^2\le2X^2+2Y^2$ for Hermitian operators give

$$
D^2\le2C_{\kappa,h}B_\kappa+2\delta_h^2I.
$$

Since $[K,\gamma]=2V\gamma$ and $\gamma V\gamma=-V$, one has $D^2=4V^2$. Hence

$$
\boxed{
I-M_\kappa^2\ge a_{\kappa,h}(V^2-r_h^2I),
\qquad
a_{\kappa,h}=\frac{2\kappa h^3e^{-\kappa h}}3,
\qquad
r_h^2=\frac{C_3^2h^4}{200}.
}
\tag{10}
$$

The parameter $h$ is fixed independently of $N$ and may be chosen sufficiently small to make $r_h^2$ any prescribed positive constant. For fixed $h$ and $0<\kappa\le1$, $a_{\kappa,h}$ is bounded above and below by positive constants times $\kappa$.

## Echo coercivity with the defect projection retained

Let

$$
P_{\rm bad}=\mathbf1_{\{|V|<1\}}.
$$

Since $V^2\ge I-P_{\rm bad}$, (10) gives

$$
\boxed{
M_\kappa^2
\le[1-a_{\kappa,h}(1-r_h^2)]I+a_{\kappa,h}P_{\rm bad}.
}
\tag{11}
$$

Conjugating by $\gamma$ gives the same right-hand side for $\mathcal A_\kappa^\dagger\mathcal A_\kappa$, because $\gamma$ commutes with $V^2$ and $P_{\rm bad}$. The elementary positive square $(I-\mathcal A_\kappa)^\dagger(I-\mathcal A_\kappa)\ge0$ implies

$$
\operatorname{Re}\mathcal A_\kappa
\le\frac12(I+\mathcal A_\kappa^\dagger\mathcal A_\kappa).
$$

With $\kappa=2\eta$, this proves the actual positive operator comparison

$$
\boxed{
\mathcal D_\eta
\ge\frac{a_{2\eta,h}}2(V^2-r_h^2I)
\ge\frac{a_{2\eta,h}}2
\big[(1-r_h^2)I-P_{\rm bad}\big].
}
\tag{12}
$$

For example, for any normalized exact eigenvector $K\psi_j=\lambda_j\psi_j$, the positive row mass in the resolvent note obeys

$$
\mathcal R_j(2\eta)
\le1-\frac{a_{2\eta,h}}2
\big(\langle\psi_j,V^2\psi_j\rangle-r_h^2\big).
\tag{13}
$$

The right side of (12) need not be positive on the bad subspace; the exact $\mathcal D_\eta$ remains positive there by its original definition. The projection is not discarded because its rank fraction is small.

The same inequality can be compressed by the smooth band cutoff $B_N$ used for $Z_{\eta,b}$:

$$
B_N\mathcal D_\eta B_N
\ge\frac{a_{2\eta,h}}2
\big[(1-r_h^2)B_N^2-B_NP_{\rm bad}B_N\big].
\tag{14}
$$

This is an operator lower bound with an explicit actual-disorder remainder. It is distinct from the averaged two-resolvent loop.

## Exponentially small nearly unit singular fraction

Choose $h$ so that $r_h^2\le1/4$, and let

$$
F_{\kappa,h}=\mathbf1_{\{M_\kappa^2\ge1-a_{\kappa,h}/2\}}.
$$

For every unit vector in its range, (10) gives $\langle V^2\rangle\le r_h^2+1/2\le3/4$. If its rank exceeded that of $P_{\rm bad}$, its range would meet the range of $I-P_{\rm bad}$ nontrivially, where $V^2\ge I$. Therefore

$$
\boxed{\operatorname{rank}F_{\kappa,h}\le\operatorname{rank}P_{\rm bad}.}
\tag{15}
$$

This applies within either parity sector. The [one-Majorana breaking theorem](breaking-tracial-law.md) states that the rank fraction of $P_{\rm bad}$ is exponentially small with exponentially high probability in the actual iid model. Combining that event with the Jacobian event proves that the rank fraction in (15) is exponentially small as well, simultaneously for every $0<\kappa\le1$.

In addition, (11) implies

$$
F_{\kappa,h}P_{\rm bad}F_{\kappa,h}\ge\frac14F_{\kappa,h}.
\tag{16}
$$

Thus every coherent vector in the nearly unit singular subspace has a fixed positive component in the actual breaking defect. Its absolute dimension can nevertheless remain exponential. Equations (15)–(16) neither exclude a top singular value close to one nor show $\mathbb E(\|M_\kappa\|\mid K_0)\to0$.

## Convolution removes the damping loss

Averaging the derivative comparison over its time center gives a stronger result. Define the unital, trace-preserving completely positive map

$$
\mathcal T_\kappa^K(X)
=\int w_\kappa(t)e^{itK}Xe^{-itK}\,dt.
$$

At each center $t$, put

$$
D_h(t)=\int k_h(s)\big(\Gamma(t+s)-M_\kappa\big)\,ds.
$$

The zero integral of $k_h$ makes this the same derivative approximation as before, and $\|D_h(t)-\Gamma'(t)\|\le\delta_h$ uniformly in $t$. Cauchy–Schwarz with the positive measure $|k_h(s)|\,ds$ gives

$$
D_h(t)^2
\le\|k_h\|_1\int|k_h(s)|
\big(\Gamma(t+s)-M_\kappa\big)^2\,ds.
$$

Since $w_\kappa(u-s)\le e^{\kappa|s|}w_\kappa(u)$ and $\|k_h\|_1=3/(2h)$, integration over $t$ yields

$$
\boxed{
\int w_\kappa(t)D_h(t)^2\,dt
\le\frac{9e^{\kappa h}}{4h^2}B_\kappa.
}
\tag{17}
$$

Also $\Gamma'(t)^2=4e^{itK}V^2e^{-itK}$. Integrating the squared approximation inequality therefore proves

$$
\boxed{
I-M_\kappa^2
\ge\widetilde a_{\kappa,h}
\big(\mathcal T_\kappa^K(V^2)-r_h^2I\big),
\qquad
\widetilde a_{\kappa,h}=\frac{8h^2e^{-\kappa h}}9.
}
\tag{18}
$$

For fixed $h$, this coefficient has the uniform positive lower bound

$$
a_*:=8h^2e^{-h}/9
\le\widetilde a_{\kappa,h}
\qquad(0<\kappa\le1).
$$

Positivity of $\mathcal T_\kappa^K$ and $V^2\ge I-P_{\rm bad}$ give

$$
\boxed{
M_\kappa^2
\le[1-\widetilde a_{\kappa,h}(1-r_h^2)]I
+\widetilde a_{\kappa,h}\mathcal T_\kappa^K(P_{\rm bad}).
}
\tag{19}
$$

Choose $r_h^2\le1/4$ and use the fixed singular threshold

$$
\widetilde F_\kappa
=\mathbf1_{\{M_\kappa^2\ge1-a_*/2\}}.
$$

Compression of (19) gives

$$
\widetilde F_\kappa\mathcal T_\kappa^K(P_{\rm bad})\widetilde F_\kappa
\ge\frac14\widetilde F_\kappa.
$$

The map preserves the trace in each parity sector. Consequently

$$
\boxed{
\tau_\pm\widetilde F_\kappa
\le4\tau_\pm P_{\rm bad},
\qquad0<\kappa\le1.
}
\tag{20}
$$

Thus the iid exponentially small rank fraction holds at one fixed threshold below one, uniformly down to every positive damping. This improves (15), whose threshold approaches one with $\kappa$.

The corresponding echo comparison retains the conjugation correctly:

$$
\boxed{
\mathcal D_{\kappa/2}
\ge\frac{\widetilde a_{\kappa,h}}2
\left[(1-r_h^2)I
-\gamma\mathcal T_\kappa^K(P_{\rm bad})\gamma\right]
=\frac{\widetilde a_{\kappa,h}}2
\left[(1-r_h^2)I
-\mathcal T_\kappa^{K'}(P_{\rm bad})\right].
}
\tag{21}
$$

The equality uses $K'=\gamma K\gamma$ and $\gamma P_{\rm bad}\gamma=P_{\rm bad}$. The time-averaged operator itself need not commute with $\gamma$.

Equation (21) exposes a concrete remaining observability problem for the actual defect: one needs to prevent a coherent vector from staying almost entirely in its dynamically averaged image. Trace preservation proves (20), but does not make the norm of $\mathcal T_\kappa^{K'}(P_{\rm bad})$ small. A small trace of that positive operator can coexist with a large top eigenvalue.

## The deep-core channel issue

There is a precise reason that an argument based only on small rank cannot automatically remove the remaining projection. For the one-Majorana cavity, write $L=N-1$ and use the exact decomposition

$$
V=2i\gamma X,
\qquad V^2=4X^2,
$$

up to an irrelevant overall sign, where $X$ is the normalized real Gaussian Hermitian cubic on the $L$ bath labels. Its square has only scalar and quartic Clifford components:

$$
X^2=qI+R_4,
\qquad q=\tau X^2.
$$

For the independent bath quartic conjugation channel $\Sigma_4$, let $\lambda_{4,L}$ be its degree-four eigenvalue. Then

$$
\Sigma_4(X^2)
=\lambda_{4,L}X^2+(1-\lambda_{4,L})qI,
\qquad
1-\lambda_{4,L}=32/L+O(L^{-2}).
\tag{22}
$$

Set $P_\epsilon=\mathbf1_{\{|X|\le\epsilon\}}$ and $P_\delta=\mathbf1_{\{|X|\le\delta\}}$, with $0<\epsilon<\delta$. Positivity of the channel and $I-P_\delta\le X^2/\delta^2$ imply, for large $L$ where $\lambda_{4,L}\ge0$,

$$
\boxed{
P_\epsilon\Sigma_4(I-P_\delta)P_\epsilon
\le\frac{\lambda_{4,L}\epsilon^2+(1-\lambda_{4,L})q}{\delta^2}P_\epsilon.
}
\tag{23}
$$

Conditional on the cubic draw, this is the mean outgoing square for a variance-one independent quartic bath. If a nonzero deep core $P_{\epsilon_L}$ exists with $\epsilon_L\to0$ and bounded $q$, its unit vectors have vanishing conditional mean leakage outside the wider fixed band $P_\delta$. Existence of such a core at a prescribed shrinking threshold is not established here. The rank theorem does not settle it.

In physical normalization the cavity is $K_0=\sqrt{N-4}\,G_{\rm bath}$, so its mean outgoing square has an additional factor $N-4$. In particular, an $O(L^{-1})$ channel bound becomes order one physically; (23) is not a claim of vanishing physical leakage. It identifies the distinction between leaving a very deep core and leaving the whole wider bad band. Small rank alone does not supply a uniform lower bound for the latter in variance-one units.

## One-sided worst-state criterion

The target uses nonnegative exact row masses, so the absolute operator norm in the earlier $Z_{\eta,b}$ criterion can be sharpened. For its smooth cutoff $B_N=b(K/\sqrt N)$, define

$$
Z_{\eta,b}^+
=\max\left(0,\lambda_{\max}
\big(B_N\operatorname{Re}\mathcal A_{2\eta}B_N\big)\right).
$$

For every exact central eigenstate, $B_N\psi_j=\psi_j$ and $\langle\psi_j,\operatorname{Re}\mathcal A_{2\eta}\psi_j\rangle=\mathcal R_j(2\eta)\ge0$. Hence

$$
\boxed{\max_{|\lambda_j|\le\sqrt N}f_j
\le Z_{\eta,b}^+\le Z_{\eta,b}\le1.}
\tag{24}
$$

The maximum eigenvalue and positive part are both one-Lipschitz. The same conditional Duhamel argument therefore gives $\operatorname{Lip}_g Z_{\eta,b}^+\le C_b/(N\eta)$ and the same dimension-free conditional Gaussian tail as for $Z_{\eta,b}$. No new selector differentiation is required.

The lower bound (21) controls this one-sided statistic directly. With $\kappa=2\eta\le1$ and the fixed small $h$ above,

$$
\boxed{
Z_{\eta,b}^+
\le1-\frac{\widetilde a_{2\eta,h}}2(1-r_h^2)
+\frac{\widetilde a_{2\eta,h}}2
\left\|B_N\mathcal T_{2\eta}^{K'}(P_{\rm bad})B_N\right\|.
}
\tag{25}
$$

The right side uses positivity of the time-averaged projection and $0\le B_N^2\le I$. A bound on its remaining norm would give a corresponding one-sided worst-state improvement. Neither its small conditional mean nor vanishing maximum rigidity is proved here.

## Remaining target

The strongest new estimate is (21): the positive echo loss controls the actual dynamically averaged breaking defect with a coefficient bounded below as damping decreases to zero. Equation (20) makes the nearly unit singular fraction exponentially small at a fixed threshold. A bound on the worst coherent singular vector still requires control of the joint dynamics of that exceptional subspace and the independent cavity. Neither the scalar annealed mean of the odd Abel average nor its trace CAR approximation supplies that control.
