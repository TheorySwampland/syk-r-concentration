# Central pinching and the moment-order barrier

Status: the new growing trace-moment estimate gives an exponentially small fraction of exceptional exact-source directions. It does not control the largest exact-state column. A precise rank-one construction shows why moments below order $L/\log L$, even at their ideal trace scale, cannot resolve that maximum without an additional iid or spectral mechanism. The construction is an information obstruction to a trace-only implication, not an SYK counterexample. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Let $V=V_8$ be the Hermitian degree-eight odd current, let $G=\sum_EEP_E$, and put $A=V^2\ge0$. The [top-degree reduction](odd-tree-square-reduction.md) identifies the actual outstanding operator as $\mathcal T_{16}=\Pi_6\mathsf P_{16}(V^2)$, with

$$
\|A-\mathcal T_{16}\|_{L^p(\mathrm{op})}=O_p(L^{-2})
\tag{1}
$$

for each fixed finite $p$. Thus the target is the full-column quantity $\sup_{|E|\le R}L\|VP_E\|^2$, equivalently $\sup_{|E|\le R}L\|P_E\mathcal T_{16}P_E\|$ up to $O_{L^p}(L^{-1})$.

## Positive central pinching

Define

$$
B_R=\sum_{|E|\le R}P_EAP_E.
\tag{2}
$$

This is positive and

$$
\|B_R\|=\sup_{|E|\le R}\|VP_E\|^2.
\tag{3}
$$

In particular it retains transitions out of a source eigenspace; $A$ has not been replaced by $(P_EVP_E)^2$. Distinct source energies are pinched, so (2) does not assert a bound for a coherent source superposition across energies.

For every integer $m\ge1$,

$$
\boxed{\qquad \tau B_R^m\le\tau A^m=\tau V^{2m}.\qquad}
\tag{4}
$$

Indeed, full spectral pinching is an average of unitary conjugations and contracts every Schatten norm. Keeping a subset of its positive diagonal blocks further decreases the trace power. This argument remains valid for degenerate eigenspaces and for either selected parity sector.

Let $D$ be the spin-space dimension and

$$
f_{L,R}(\epsilon)=D^{-1}\operatorname{rank}\mathbf1_{(\epsilon/L,\infty)}(B_R).
$$

Then

$$
f_{L,R}(\epsilon)
\le (L/\epsilon)^m\tau V^{2m}.
\tag{5}
$$

The same right side bounds the fraction of any energy eigenbasis whose column satisfies $L\|V\psi\|^2>\epsilon$: apply scalar Jensen to each diagonal entry of $A$ before summing. The rank definition also records the bad eigen-directions inside each degenerate source block.

## Quantitative exceptional fraction

The [Gaussian derivative-frame moment theorem](odd-current-gaussian-moment.md) proves a universal constant $C$ such that, for every integer $m\ge1$,

$$
\mathbb E\tau V^{2m}
\le\left[\frac{Cm}{L^2}\left(1+\frac m{L^2}\right)^2\right]^m.
\tag{6}
$$

Its constants are uniform in the growing moment order; no fixed-moment estimate is extrapolated. The independent [Wick-component count](odd-current-growing-trace-moment.md) proves the weaker but direct graph bounds $(Cm^3/L^2)^m$ for every $m$, and $(Cm/L^2)^m\exp(Cm^2/L)$ for $m\le\sqrt L/2$. The derivative-frame estimate is the quantitative input used here.

Combining (5) and (6) gives

$$
\boxed{\qquad
\mathbb E f_{L,R}(\epsilon)
\le\inf_{m\ge1}
\left[\frac{Cm}{\epsilon L}\left(1+\frac m{L^2}\right)^2\right]^m.
\qquad}
\tag{7}
$$

Choose $m=\lfloor c_0\epsilon L\rfloor$ with a sufficiently small universal $c_0$. There are constants $C_1,c_1,c_2>0$ such that

$$
\boxed{\qquad
\mathbb E f_{L,R}(\epsilon)
\le C_1e^{-c_1\epsilon L},
\qquad C_1/L\le\epsilon\le c_2L.
\qquad}
\tag{8}
$$

The upper threshold ensures $m=O(L^2)$, so the last factor in (7) remains bounded. The lower threshold ensures an admissible positive moment order and absorbs the floor. This bound is uniform in $R$, since no central-band property was needed in (4). Markov's inequality also gives a high-probability fraction bound with the same form after halving the exponent.

For every fixed $0\le\alpha<1$, (8) yields

$$
\mathbb E f_{L,R}(L^{-\alpha})
\le C\exp[-cL^{1-\alpha}].
\tag{9}
$$

Thus nearly every exact-source direction has the positive correction smaller than any fixed power $L^{-\alpha}$ below the trace-scale exponent one. These bounds still permit $\exp[\frac12(\log2)L-o(L)]$ exceptional directions when the threshold tends to zero. A fixed central band containing a positive fraction of all levels has the same issue; normalizing by its dimension changes only a bounded factor on that event.

## What a trace-to-maximum estimate requires

The direct Schatten estimate is

$$
\mathbb P\{L\|B_R\|>\epsilon\}
\le D\left(\frac L\epsilon\right)^m\mathbb E\tau V^{2m}.
\tag{10}
$$

For full spin space $\log D=(\log2)L/2$; parity restriction changes it by a constant. Combining (10) with the optimized fraction estimate (8) would only give $CD\exp(-c\epsilon L)$. For $\epsilon\to0$, the negative exponent is $o(L)$ and cannot offset $\log D=\Theta(L)$. This is a limitation of the proved estimate, not a lower bound on the actual SYK maximum.

The same limitation can be read directly from the moment norm: even the stronger hypothetical bound $(Cm/L^2)^m$ at every order would give the scaled Schatten bound $D^{1/m}Cm/L$. Its minimum over positive $m$ equals

$$
\inf_{m>0}D^{1/m}\frac{Cm}{L}
=\frac{Ce\log D}{L}=\Theta(1).
\tag{11}
$$

The additional factor $(1+m/L^2)^2$ in the actual estimate cannot improve this. Such bounds alone yield an $O(1)$ scaled maximum rather than the required little-o limit. A new central gain in the moment bound, a different estimate for exact-state diagonal blocks, or other correlated spectral information is needed.

## Explicit low-order obstruction

Here is a deterministic construction with a central rank-one spike. Let $D_L=\lceil e^{sL}\rceil$, $s>0$, choose an arbitrary Hermitian $G_L$ with a unit vector $u_L$ at energy zero, and set

$$
A_L=L^{-2}I+L^{-1}|u_L\rangle\langle u_L|.
\tag{12}
$$

Then $A_L\ge0$ commutes with $G_L$, and its central scaled maximum obeys

$$
L\|P_0A_LP_0\|=1+L^{-1}.
\tag{13}
$$

Nevertheless its normalized trace moment is exactly

$$
\tau A_L^m
=L^{-2m}\left[1+D_L^{-1}\big((1+L)^m-1\big)\right].
\tag{14}
$$

Uniformly for $1\le m\le m_L$ with $m_L=o(L/\log L)$,

$$
\tau A_L^m=L^{-2m}[1+e^{-sL+o(L)}].
\tag{15}
$$

More quantitatively, for any fixed $\delta\in(0,s)$ the same relative error is at most $e^{-\delta L+o(L)}$ whenever $m\le(s-\delta)L/\log L$. Thus all moments through this order can agree with the ideal trace-scale bulk to exponential accuracy while the target maximum fails.

A fixed bounded nonnegative central weight $w(G_L)$ with $w(0)>0$ does not remove the spike: its contribution remains $w(0)D_L^{-1}(L^{-2}+L^{-1})^m$. Polynomially narrow source windows whose dimensions remain $\exp[sL-o(L)]$ have the same entropy obstruction. To exploit such a weight in the actual iid problem, its correlation with $V^2$ must supply information beyond the inequality $\tau(w(G)V^{2m})\le\|w\|\tau V^{2m}$.

The construction is not asserted to be a Gaussian Clifford polynomial or an SYK current. It proves only that normalized moment information at these orders, even with exact central support of the spike, cannot by itself imply the desired maximum. The sixth-chaos tree tensor may have additional structure capable of excluding that spike; establishing such a mechanism remains the specific open step.
