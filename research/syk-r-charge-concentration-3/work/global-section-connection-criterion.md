# A connection criterion for the proper invisible pencil subspace

Date: 2026-10-28. Status: the derivative identities and the exact preservation criterion below are proved. The criterion is not established by the actual second Cartan equation. This is a separate continuation of the frozen [moving-line-value note](global-section-second-obstruction.md).

## Actual coefficient field

Fix the actual base and work over the coefficient field of the two independent generic layers

$$
A=\sum_i a_iF_i,\qquad B=\sum_i b_iF_i.
$$

Retain the injective actual common-column map

$$
J:P\hookrightarrow\bar T^2,\qquad Jp=(Ap,Bp),
$$

and the line-kernel space

$$
K=\ker[(xA+yB):P\otimes S_1\to\bar T\otimes S_2].
$$

Let $Z_{\mathrm{inv}}\subseteq K$ be the subspace invisible to every corrected free coefficient direction. Thus, for $k=xu_0+yu_1\in Z_{\mathrm{inv}}$, there is a unique rational coefficient transport

$$
T_i(k)\in P,
\qquad JT_i(k)=(F_i u_0,F_i u_1).
\tag{1}
$$

All maps $F_i$ and the actual base are held fixed under $\partial_{a_i}$ and $\partial_{b_i}$. This notation $Z_{\mathrm{inv}}$ does not denote the base source space $Z$ in the line map.

## Canonical endpoint derivative

Define, for a rational section $k$ of $Z_{\mathrm{inv}}$,

$$
\nabla_{a_i}k=\partial_{a_i}k+xT_i(k),
\qquad
\nabla_{b_i}k=\partial_{b_i}k+yT_i(k).
\tag{2}
$$

These derivatives take values in $K$, although they need not take values in $Z_{\mathrm{inv}}$. Indeed, differentiating the pencil equation gives

$$
(xA+yB)\partial_{a_i}k=-xF_i k,
\qquad
(xA+yB)\partial_{b_i}k=-yF_i k,
$$

whereas (1) gives $(xA+yB)T_i(k)=F_i k$. The two cancellations prove the assertion. The derivatives satisfy the usual Leibniz rule, because $T_i$ is linear over the coefficient field.

For $j$, write the corrected response of $\ell=x\ell_0+y\ell_1\in K$ as

$$
\Gamma_j(\ell)=[(F_j\ell_0,F_j\ell_1)]\in\bar T^2/JP.
$$

**Theorem.** For every $k\in Z_{\mathrm{inv}}$,

$$
\boxed{
\begin{aligned}
\Gamma_j(\nabla_{a_i}k)
&=[(F_iT_j(k)+F_jT_i(k),0)],\\
\Gamma_j(\nabla_{b_i}k)
&=[(0,F_iT_j(k)+F_jT_i(k))].
\end{aligned}}
\tag{3}
$$

**Proof.** Differentiate $JT_j(k)=(F_j u_0,F_j u_1)$ in $a_i$. Since $\partial_{a_i}J$ has rows $(F_i,0)$, it gives

$$
(F_j\partial_{a_i}u_0,F_j\partial_{a_i}u_1)
=J\partial_{a_i}T_j(k)+(F_iT_j(k),0).
$$

The added source $xT_i(k)$ contributes $(F_jT_i(k),0)$. Quotienting by $JP$ proves the first formula. The second follows with $\partial_{b_i}J=(0,F_i)$. $\square$

## Exact preservation condition

The line kernel has a canonical injective cross-image map

$$
\Omega:K\hookrightarrow\bar T,
\qquad
\Omega(xu_0+yu_1)=Bu_0=-Au_1.
\tag{4}
$$

Injectivity follows from $J$-injectivity: if $Bu_0=0$, then also $Au_0=0$, so $u_0=0$; the remaining two pencil equations similarly give $u_1=0$.

For a target $t\in\bar T$, the two simultaneous containments

$$
(t,0)\in JP,
\qquad (0,t)\in JP
$$

hold if and only if $t\in\Omega(K)$. To see the nontrivial direction, take $p,q\in P$ with $Jp=(t,0)$ and $Jq=(0,t)$. Then $xq-yp\in K$ and $\Omega(xq-yp)=t$. The converse uses $q=u_0$ and $p=-u_1$.

The two conditions separately are

$$
(t,0)\in JP\iff t\in A(\ker B),
\qquad
(0,t)\in JP\iff t\in B(\ker A).
$$

Thus the precise target intersection is

$$
\Omega(K)=A(\ker B)\cap B(\ker A).
$$

Combining this observation with (3) gives the exact criterion

$$
\boxed{
\nabla_{a_i}k,\nabla_{b_i}k\in Z_{\mathrm{inv}}
\text{ for all }i
\quad\Longleftrightarrow\quad
F_iT_j(k)+F_jT_i(k)\in\Omega(K)
\text{ for all }i,j.
}
\tag{5}
$$

In particular, preservation of the whole proper invisible subspace requires (5) for every rational section of that subspace. Vanishing of the symmetric transport response would be sufficient, but (5) itself permits a nonzero response in the cross-image of the full pencil kernel.

These canonical endpoint derivatives should be distinguished from the raw raising operator used in pencil descent. They obey

$$
\mathscr D_i k
=(y\partial_{a_i}-x\partial_{b_i})k
=y\nabla_{a_i}k-x\nabla_{b_i}k,
$$

because the two transport terms cancel. Moreover, $K_0=0$ implies

$$
xK\cap yK=xyK_0=0.
$$

Indeed, a relation $xk_1=yk_2$ forces $k_1=yp$ and $k_2=xp$ for a constant source $p$ by coprimeness of $x,y$; the pencil equation then puts $p$ in $K_0$. Consequently the two summands in the displayed expression for $\mathscr D_i k$ are unique. Preservation under both endpoint derivatives is therefore equivalent to

$$
\mathscr D_i Z_{\mathrm{inv}}
\subseteq xZ_{\mathrm{inv}}+yZ_{\mathrm{inv}},
$$

the corresponding raw closure condition for a descended pencil subspace. Formula (5) exactly characterizes this raw closure for $Z_{\mathrm{inv}}$.

## What the Cartan condition supplies

For a fixed invisible $k$, its first free correction is $-T_k(v\tau)$, where $T_k(\theta)=\sum_i\theta_iT_i(k)$. If the quadratic Cartan potential vanishes for every $\tau$, wedging it with $v$ gives

$$
F_{v\tau}T_k(v\tau)=0.
\tag{6}
$$

Polarization gives the symmetric response identity on coefficient tuples with the same common exterior factor. It does not directly give the arbitrary mixed response containment in (5). The derivation example from [quadratic-jet-separation.md](quadratic-jet-separation.md) shows why extending (6) to all coefficient pairs merely by spanning is invalid.

For a genuinely moving line value $k(\tau)$, even membership in $Z_{\mathrm{inv}}$ is not supplied by the leading first equation: that equation only says $D_{v\tau}k(\tau)=0$ for the same tuple $\tau$. Thus (5) concerns a narrower possible continuation in which one has first identified a proper common invisible subspace.

No preservation of such a subspace, no descent from it to a full universal coefficient-linear syzygy, and no generic global-section vanishing follow here. Formula (5) states the precise extra coefficient-response condition needed to justify that preservation step.
