# Multi-time CAR limit and the time-average norm

Status: proposed complete derivation of a quantitative finite-flavor CAR limit, an explicit moment-order error, and a slowly growing-time **central-band** operator-norm obstruction. These new arguments have not received independent review. The target strong subsystem ETH proposition remains unresolved. The preceding [two-point dynamical limit](dynamical-limit.md) is used as established within this exploration; it is not re-audited here.

The complete entry and current report were read before this batch. Time $t$ in this note is physical time for $K_N=\sqrt N H_N$; the time in the target Hamiltonian normalization is $T=\sqrt N\,t$.

The strongest conclusion is that, for $A=i\gamma_1\gamma_2$ and a sufficiently small constant $a>0$,

$$
\left\|\Pi_{[-1,1]}\mathcal A_{a\log\log N}\Pi_{[-1,1]}\right\|
\xrightarrow{\Pr}1,
\qquad
\mathbb E\tau_+(\mathcal A_{a\log\log N}^2)\longrightarrow0.
\tag{0}
$$

Here $\mathcal A_t$ denotes the average under $K_N$ and the norm is in positive parity. These nearly polarized vectors are coherent superpositions of energies; (0) does not contradict strong diagonal ETH.

## Quantitative scalar CAR

Let $X_i(t)=e^{itK_N}\gamma_i e^{-itK_N}$, use the full normalized trace $\tau$ initially, and let $C(t)$ be the single-Majorana limiting autocorrelation from the preceding batch. Define

$$
R_{ij}(t,u)=\frac12\{X_i(t),X_j(u)\}-\delta_{ij}C(t-u)I.
$$

There are positive constants $c,C$ such that, for sufficiently large $N$,

$$
\boxed{
\sup_{i,j}\sup_{|t|,|u|\le L}
\left(\mathbb E\|R_{ij}(t,u)\|_{2,\tau}^2\right)^{1/2}
\le\delta_N(L):=C\exp[-c\log N\,e^{-CL}].
}
\tag{1}
$$

The constants are fixed, independent of word length. In particular, after choosing a sufficiently small $a>0$, (1) gives $\delta_N(a\log\log N)\le C e^{-b\sqrt{\log N}}$ for a fixed $b>0$.

### Off-flavor estimate near zero time

Write an odd operator $Y$ in the orthonormal Hermitian Clifford basis. For $j\ne i$, permutation symmetry among the indices other than $i$ gives

$$
\mathbb E\|\{Y,\gamma_j\}\|_2^2
\le\frac4{N-1}\mathbb E\|\mathcal N^{1/2}Y\|_2^2,
\tag{2}
$$

when $Y=X_i(z)$ or a polynomial in $\operatorname{ad}_{K_N}$ applied to $\gamma_i$. Here $\mathcal N$ counts Clifford degree. Indeed, the anticommutator selects precisely the odd strings containing $j$; summing over $j\ne i$ counts each coefficient at most its degree.

For a complex $z$ near zero, expand $X_i(z)$ in its commutator Taylor series. The $r$th coefficient has degree at most $1+2r$. The uniform commutator estimate of the preceding batch gives, with an absolute constant $D$,

$$
\frac{\|\operatorname{ad}_{K_N}^r\gamma_i\|_{2,\mathrm{av}}}{r!}
\le D^r,
\qquad
\|Y\|_{2,\mathrm{av}}^2=\mathbb E\|Y\|_2^2.
$$

Therefore

$$
\|\mathcal N^{1/2}X_i(z)\|_{2,\mathrm{av}}
\le\sum_{r\ge0}\sqrt{1+2r}\,(D|z|)^r
$$

is uniformly bounded on a fixed disk. Equation (2) is consequently $O(N^{-1})$ there.

For $i\ne j$, set

$$
F_{ij,N}(z)=\mathbb E\tau[X_i(z)\gamma_jX_i(z)\gamma_j]+1.
$$

Since $X_i(z)^2=I$, cyclicity gives $F_{ij,N}(z)=\tfrac12\mathbb E\tau\{X_i(z),\gamma_j\}^2$, so the preceding estimate bounds $|F_{ij,N}(z)|$ by $C/N$ on that disk.

### Extension along real time

The uniform exponential moment of the single-root Liouvillian measure gives a fixed complex strip on which

$$
|\mathbb E\tau[X_i(z)\gamma_jX_i(z)\gamma_j]|
\le\mathbb E\|X_i(z)\|_2^2
=\int e^{-2\operatorname{Im}z\,\omega}\,d\mu_{N,1}(\omega)
$$

is uniformly bounded. Real parts of $z$ disappear from this norm by unitary invariance. The three-circle disk-chain argument from the preceding batch then gives

$$
|F_{ij,N}(t)|\le C\exp[-c\log N\,e^{-C|t|}].
$$

For real $t$, $F_{ij,N}(t)=2\mathbb E\|\{X_i(t),\gamma_j\}/2\|_2^2\ge0$. This proves the off-flavor part of (1), with constants adjusted after taking a square root.

### Same-flavor estimate from an invariant four-tensor

Two-point convergence alone would not imply Gaussian multi-time behavior. The extra step is the following exact four-point identity. Orthogonal invariance of the ensemble implies that

$$
F_{abcd}(t):=\mathbb E\tau[X_a(t)\gamma_bX_c(t)\gamma_d]
$$

is a linear combination of the three invariant Kronecker tensors. Hence

$$
F_{1111}=F_{1122}+F_{1212}+F_{1221}.
\tag{3}
$$

Cyclicity, a common time translation, and $H_N\overset d=-H_N$ give $F_{1221}(t)=F_{1122}(t)$ exactly. The off-flavor estimate gives $F_{1212}(t)=-1+O(\delta_{\mathrm{off}}^2)$.

Let $A=i\gamma_1\gamma_2$. Commuting $X_2(t)$ past $\gamma_1$ using the already controlled off-flavor anticommutator shows

$$
F_{1122}(t)=\mathbb E\tau[A(t)A]+O(\delta_{\mathrm{off}}).
$$

The preceding dynamical theorem identifies the last autocorrelation with $C(t)^2$, with the same type of quantitative growing-time error. Consequently $F_{1111}(t)=2C(t)^2-1+o(1)$ quantitatively.

For $B=\{X_1(t),\gamma_1\}/2$, exact algebra gives $\tau(B^2)=(1+\tau[X_1(t)\gamma_1X_1(t)\gamma_1])/2$. Also $\mathbb E\tau B$ is the single-root autocorrelation. It follows that

$$
\mathbb E\|B-C(t)I\|_2^2
\le C\bigl(\delta_{\mathrm{off}}+
|C_{N,2}(t)-C(t)^2|+|C_{N,1}(t)-C(t)|\bigr).
$$

This proves the same-flavor part of (1). A simultaneous time translation reduces arbitrary $t,u$ to $t-u,0$ in all these normalized Hilbert–Schmidt norms.

## A matrix-word proof with moment-order dependence

Let $Y_j=X_{i_j}(t_j)$, with $|t_j|\le L$, and set $g_{jk}=\delta_{i_ji_k}C(t_j-t_k)$. The tracial CAR moment is the Pfaffian pairing rule with covariance $g_{jk}$ and the usual fermionic crossing signs. For every even word length $\ell=2k$,

$$
\boxed{
\mathbb E\left|\tau(Y_1\cdots Y_{2k})
-\operatorname{Pf}(g_{jk})_{1\le j,k\le2k}\right|
\le3(2k-1)!!\,\delta_N(L).
}
\tag{4}
$$

In the Pfaffian, the matrix has entries $g_{jk}$ for $j<k$, $-g_{kj}$ for $j>k$, and zero diagonal. Odd words have zero trace by parity.

To prove (4), move the first field through the remaining $2k-1$ fields. Replace each anticommutator by $2g_{1j}I+2R_{i_1i_j}(t_1,t_j)$. Cyclicity makes the final reordered word equal to minus the original trace, yielding the Pfaffian recursion plus error terms. Every remaining field is unitary, so each error has expected absolute trace at most $\delta_N(L)$ by Cauchy–Schwarz. If $D_k$ is the largest error at word length $2k$,

$$
D_k\le(2k-1)D_{k-1}+(2k-1)\delta_N(L),\qquad D_0=0.
$$

Dividing by $(2k-1)!!$ and summing gives (4). This establishes the matrix-word limit; Gaussianity is not inferred merely from a two-point function.

### Positive-parity expectation

The reordering proof uses the full trace, which is tracial on odd fields. The positive-parity trace cannot be used in that step. Nevertheless, its **annealed even-word expectation** equals the full-trace expectation exactly whenever an unused initial flavor is available. The odd unitary $P_N\gamma_j$ reflects only that unused Majorana, fixes all inserted initial flavors, preserves the Gaussian Hamiltonian law, and swaps parity sectors. It therefore gives $\mathbb E\tau_+W=\mathbb E\tau_-W=\mathbb E\tau W$.

Thus the absolute difference of positive-parity expected moments from the Pfaffian is bounded by (4). This transfer applies to words of arbitrarily large length using only the two fixed initial flavors needed below.

For fixed $L$, the error tends to zero uniformly for $k=o(\log N/\log\log N)$. At $L=a\log\log N$ with $a$ sufficiently small, it also tends to zero for $k=o(\sqrt{\log N}/\log\log N)$. These ranges are far below $k\asymp N/\log N$; equation (4) keeps the cost visible.

### Macroscopic energy weight

The CAR recursion also proves joint independence from a smooth macroscopic energy weight, with an explicit error. Let $f$ be bounded and Lipschitz. Spectral decomposition gives the Hilbert–Schmidt commutator bound

$$
\|[f(H_N),X_i(t)]\|_2
\le\operatorname{Lip}(f)\|[H_N,X_i(t)]\|_2.
$$

Because $H_N$ commutes with the evolution,

$$
\mathbb E\|[H_N,X_i(t)]\|_2^2
=\mathbb E\|[H_N,\gamma_i]\|_2^2=\frac{16}{N}
$$

uniformly for every real $t$. Moving the first field through a weighted trace introduces, besides the CAR errors, only the cyclicity defect $\tfrac12\tau([X_1,f(H_N)]X_2\cdots X_\ell)$. Its expected absolute value is at most $2\operatorname{Lip}(f)/\sqrt N$. Repeating the preceding recursion proves, for even $\ell$,

$$
\begin{aligned}
&\left|\mathbb E\tau_+\bigl(f(H_N)X_1\cdots X_\ell\bigr)
-\mathbb E\tau_+f(H_N)\,\operatorname{Pf}(g)\right|\\
&\hspace{1em}\le3(\ell-1)!!
\left[\|f\|_\infty\delta_N(L)
+\frac{2\operatorname{Lip}(f)}{\sqrt N}\right].
\end{aligned}
\tag{4a}
$$

The calculation is first performed in the full trace and then transferred to the annealed positive-parity trace by the unused-flavor reflection. The weight may depend on $N$; its displayed norm and Lipschitz constant must then be retained. No independence between $f(H_N)$ and the fields is assumed.

## The limiting time average

Let $\mathfrak h$ be the real Hilbert space generated by unit vectors $v_t$ with $\langle v_t,v_u\rangle=C(t-u)$. Positivity of this kernel follows from the limiting spectral measure. Let $c_1(v),c_2(v)$ be two orthogonal copies of the tracial CAR field on $\mathfrak h\oplus\mathfrak h$.

For the one-mode observable $A=i\gamma_1\gamma_2$ and a physical averaging time $t>0$, define

$$
B_t=\frac{i}{t}\int_0^t c_1(v_u)c_2(v_u)\,du,
\qquad
K_t=\frac1t\int_0^t|v_u\rangle\langle v_u|\,du.
$$

The positive trace-class operator $K_t$ has trace one. If its eigenvalues are $\lambda_j(t)\ge0$, then

$$
B_t=i\sum_j\lambda_j(t)c_1(e_j)c_2(e_j),
\qquad \sum_j\lambda_j(t)=1.
\tag{5}
$$

The series converges in operator norm. Its summands are commuting Hermitian involutions, independent Rademacher variables in the tracial state. Therefore

$$
\boxed{
\operatorname{law}_\tau(B_t)
=\operatorname{law}\left(\sum_j\lambda_j(t)\varepsilon_j\right),
\qquad \|B_t\|=1,
}
\tag{6}
$$

where the $\varepsilon_j$ are independent uniform signs. The norm assertion follows by choosing any finite initial set of signs positive and then letting its omitted trace weight tend to zero.

Let $\mathcal A_t=t^{-1}\int_0^t e^{iuK_N}Ae^{-iuK_N}\,du$ and $M_{2p}(t)=\mathbb E_\varepsilon(\sum_j\lambda_j(t)\varepsilon_j)^{2p}$. Integrating (4) with word length $4p$ proves the actual finite-$N$ matrix-moment estimate

$$
\boxed{
\left|\mathbb E\tau_+(\mathcal A_t^{2p})-M_{2p}(t)\right|
\le3(4p-1)!!\,\delta_N(t).
}
\tag{7}
$$

There is no independence assumption about different times of the finite-$N$ evolution.

The limiting variance is $\operatorname{Tr}K_t^2=t^{-2}\int_0^t\int_0^t C(u-v)^2\,du\,dv\le Ct^{-1/2}$ by the preceding batch. Rademacher moment comparison with a Gaussian of the same variance gives

$$
M_{2p}(t)\le(2p-1)!!\,[Ct^{-1/2}]^p.
\tag{8}
$$

This improves the fixed-$p$ decay rate. It cannot make the limiting operator norm small, as (6) makes explicit.

## Uniformly accessible near-polarized weight

The variance of the limiting single-particle measure is $16$, so

$$
\|v_u-v_v\|^2=2[1-C(u-v)]\le16|u-v|^2.
$$

Approximate the curve $v_u$, $0\le u\le t$, by a grid of spacing $h=\sqrt\epsilon/8$. The span of the grid vectors has dimension at most $2+8t/\sqrt\epsilon$, and the trace of $K_t$ outside that span is at most $16h^2=\epsilon/4$. By the variational principle, the sum of that many largest eigenvalues is at least $1-\epsilon/4$.

Forcing their Rademacher signs to be positive therefore gives

$$
\Pr\left(\sum_j\lambda_j(t)\varepsilon_j\ge1-\epsilon\right)
\ge2^{-2-8t/\sqrt\epsilon},
$$

and hence

$$
M_{2p}(t)
\ge2^{-2-8t/\sqrt\epsilon}(1-\epsilon)^{2p}.
\tag{9}
$$

This quantitative lower bound is useful when both $p$ and $t$ increase. It is a tracial spectral weight, not a claim about a fixed energy eigenstate.

## A slowly growing-time norm obstruction

Choose $t_N=a\log\log N$ with $a>0$ small enough that $\delta_N(t_N)\le C e^{-b\sqrt{\log N}}$. Choose

$$
p_N=\left\lfloor\kappa\frac{\sqrt{\log N}}{\log\log N}\right\rfloor
$$

with $\kappa>0$ sufficiently small compared with $b$. Then the error in (7) is $e^{-c\sqrt{\log N}}$. For fixed $\epsilon>0$, (9) is exponentially larger than this error, because $t_N+p_N=o(\sqrt{\log N})$.

The normalized trace moment also concentrates. Quartic orthogonality gives $\|\delta K_N\|_{2,+}=\sqrt{N/M}\,\|\delta J\|_2$. Duhamel's formula and $\|A(u)\|=1$ imply $\|\delta\mathcal A_t\|_{2,+}\le t\sqrt{N/M}\,\|\delta J\|_2$. Therefore the real function $J\mapsto\tau_+(\mathcal A_t^{2p})$ is globally Lipschitz with constant

$$
2pt\sqrt{N/M},
$$

and its Gaussian variance is at most $4p^2t^2N/M$. At $p_N,t_N$ this is negligible relative to the square of the lower bound (9). With probability tending to one, the normalized trace moment is at least half that lower bound. Taking its $2p_N$th root and using $t_N/p_N\to0$ yields

$$
\boxed{
\|\mathcal A_{t_N}\|_{P_N=1}\longrightarrow1
\quad\text{in probability}.
}
\tag{10}
$$

At the same times the preceding dynamical theorem gives $\mathbb E\tau_+(\mathcal A_{t_N}^2)\to0$. Thus positive trace relaxation and nearly maximal operator norm coexist for the actual quartic ensemble. The same proof with fixed $t>0$ and a slowly increasing $p_N$ shows $\|\mathcal A_t\|\to1$ in probability at every fixed physical time.

## Central-band compression

Here is a direct transfer to the central band, using (4a) rather than inferring it from the uncompressed norm. Fix a real smooth function $g\in C_c^\infty((-1,1))$ such that $0\le g\le1$ and $g=1$ on an interval $I_0$ of positive Gaussian mass. Set

$$
G=g(H_N),\qquad B_t=G\mathcal A_tG,
\qquad \Pi=\mathbf1_{[-1,1]}(H_N)|_{P_N=1}.
$$

In this section $B_t$ denotes the finite-$N$ cutoff operator, not the limiting CAR operator in (5). Since $G=\Pi G$ and $\|G\|\le1$,

$$
\|B_t\|\le\|\Pi\mathcal A_t\Pi\|\le1.
\tag{11}
$$

### Expected cutoff moment

The commutator bound for the bilinear $A$ is

$$
\mathbb E\|[H_N,A]\|_{2,+}^2
=\frac{32(N-4)}{N(N-1)}\le\frac{32}{N}.
$$

The same Hilbert–Schmidt estimate applies to $[H_N,\mathcal A_t]$ by time averaging, uniformly in $t$. Functional calculus therefore gives

$$
\mathbb E\|[G,\mathcal A_t]\|_{2,+}
\le\operatorname{Lip}(g)\sqrt{32/N}.
$$

Reorder the $4p$ copies of $G$ in $(G\mathcal A_tG)^{2p}$ to the left. At most $8p^2$ swaps are needed. All other factors are contractions, so each trace error is bounded by $\|[G,\mathcal A_t]\|_{2,+}$. Consequently

$$
\left|\mathbb E\tau_+(B_t^{2p})
-\mathbb E\tau_+(G^{4p}\mathcal A_t^{2p})\right|
\le\frac{C_g p^2}{\sqrt N}.
\tag{12}
$$

Apply (4a) with $f=g^{4p}$ and integrate the $4p$-field word representing $\mathcal A_t^{2p}$. Since $\|g^{4p}\|_\infty\le1$ and $\operatorname{Lip}(g^{4p})\le4p\operatorname{Lip}(g)$,

$$
\begin{aligned}
\mathbb E\tau_+(B_t^{2p})
\ge{}&\mathbb E\tau_+(G^{4p})\,M_{2p}(t)\\
&-3(4p-1)!!\left[\delta_N(t)+\frac{8p\operatorname{Lip}(g)}{\sqrt N}\right]
-\frac{C_gp^2}{\sqrt N}.
\end{aligned}
\tag{13}
$$

The plateau of $g$ is important: $\tau_+(G^{4p})\ge\tau_+\mathbf1_{I_0}(H_N)$ for every $p$. The supplied global law gives a constant $p_0>0$ such that $\mathbb E\tau_+(G^{4p})\ge p_0$ for all sufficiently large $N$, uniformly in $p$.

### Choice of moment order

Choose $a>0$ small enough that $\delta_N(t_N)\le C e^{-b\sqrt{\log N}}$, where $t_N=a\log\log N$. Take

$$
p_N=\left\lfloor\kappa\frac{\sqrt{\log N}}{\log\log N}\right\rfloor,
\qquad0<\kappa<b/8.
$$

For sufficiently large $N$,

$$
\log(4p_N-1)!!\le2p_N\log(4p_N)\le2\kappa\sqrt{\log N}.
$$

The CAR term in (13) is therefore at most $C e^{-b\sqrt{\log N}/2}$ after enlarging the threshold on $N$. The terms with $N^{-1/2}$ are smaller still. For every fixed $\epsilon\in(0,1)$, the Rademacher lower bound (9) is $\exp[-O_\epsilon(t_N+p_N)]=\exp[-o(\sqrt{\log N})]$. Thus the total error in (13) is negligible relative to that lower bound.

### Concentration in the selected sector

The smooth cutoff also preserves a dimension-free trace Lipschitz estimate. For a coupling variation $\delta J$, quartic orthogonality gives

$$
\|\delta H_N\|_{2,+}=M^{-1/2}\|\delta J\|_2,
\qquad
\|\delta K_N\|_{2,+}=\sqrt{N/M}\|\delta J\|_2.
$$

The Hilbert–Schmidt Fréchet derivative bound for a smooth real scalar function follows from its divided differences:

$$
\|Dg(H_N)[\delta H_N]\|_{2,+}
\le\operatorname{Lip}(g)\|\delta H_N\|_{2,+}.
$$

Together with the Duhamel estimate used above, this yields

$$
\|\delta B_t\|_{2,+}
\le\left(\frac{2\operatorname{Lip}(g)}{\sqrt M}
+t\sqrt{\frac NM}\right)\|\delta J\|_2.
$$

Since $\|B_t\|\le1$, the trace moment $J\mapsto\tau_+(B_t^{2p})$ is globally Lipschitz with constant

$$
L_{N,p,t}=2p\left(\frac{2\operatorname{Lip}(g)}{\sqrt M}
+t\sqrt{\frac NM}\right).
\tag{14}
$$

Gaussian Poincaré gives variance at most $L_{N,p,t}^2$. At $p_N,t_N$, this is negligible relative to the square of the lower bound supplied by (13) and (9). Hence, with probability tending to one,

$$
\tau_+(B_{t_N}^{2p_N})
\ge\frac{p_0}{4}\,2^{-2-8t_N/\sqrt\epsilon}(1-\epsilon)^{2p_N}.
$$

Taking $2p_N$th roots, using $t_N/p_N\to0$, and then letting the fixed $\epsilon$ decrease proves

$$
\boxed{
\|\Pi\mathcal A_{t_N}\Pi\|\xrightarrow{\Pr}1.
}
\tag{15}
$$

The same cutoff argument gives this conclusion for every fixed physical $t>0$. It preserves the exact positive-parity sector and central band from the research target.

### Consequence for the proposed high-moment route

For every $p\ge1$, a unit eigenvector of the Hermitian compression $\Pi\mathcal A_t\Pi$ and scalar Jensen's inequality give

$$
\operatorname{Tr}(\Pi\mathcal A_t^{2p})
\ge\|\Pi\mathcal A_t\Pi\|^{2p}.
$$

Thus the sufficient time-moment criterion cannot prove a small worst diagonal value at the times of (15): its positive trace includes nearly polarized coherent vectors. For any fixed threshold below one, the corresponding Markov bound cannot tend to zero. Longer times or a genuinely energy-diagonal mechanism are required. This is an obstruction to that finite-time proof strategy, not a counterexample to the original eigenstate assertion.

## Remaining target

The quantitative CAR and weighted-Rademacher law explain what the finite-flavor melonic limit can and cannot provide. They give matrix moments with an explicit increasing-$p$ range and show why trace relaxation does not immediately become small operator norm. The available range still falls far short of $p\asymp N/\log N$, where the exceptional-eigenstate question lives.

The time-average operator includes coherent superpositions of different energy eigenstates. Its large norm is compatible with the original strong diagonal ETH proposition. Further work must either reach genuinely longer time scales with nonleading multi-time corrections or control the exact energy-diagonal part by another mechanism.
