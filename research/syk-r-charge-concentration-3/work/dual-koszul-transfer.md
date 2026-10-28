# Exact transfer for two opposite Koszul bidegrees

Date: 2026-10-28. Status: complete general derivation; independent review pending. This note gives an exact finite transfer for a genuinely mixed coefficient family and exhibits actual nonzero corrections of arbitrarily high order at every fixed odd interaction order. It does not rule out the mixed family as an RC witness.

The entry was reread in full. The construction retains one shared pair of coefficients throughout and uses no finite parameter enumeration or numerical rank certificate.

## Mixed coefficient

Put $q\ge3$ odd, $s=q-2\ge1$, and let $V=U\oplus W$ with dimensions $m,n$. Consider

$$
C=A+B,\qquad
A\in U\otimes\Lambda^{s+1}W,\qquad
B\in\Lambda^{s+1}U\otimes W.
\tag{1}
$$

Both terms have odd total degree $q=s+2$. Their multiplication operators satisfy

$$
A^2=B^2=0,\qquad AB+BA=0.
$$

Unlike a single-bidegree family, (1) can act on each of the two formerly protected Koszul boundary intervals. Its individual extreme volume classes still survive, but that elementary fact does not decide concentration when $m,n$ are close.

Choose a contraction of the actual $A$-complex onto its cohomology $H_A$:

$$
Ah+hA=1-i\pi,\quad \pi i=1,\quad h^2=hi=\pi h=0.
\tag{2}
$$

This can be chosen to respect the bidegree decomposition. Then $i,\pi$ preserve bidegree and $h$ has bidegree $(-1,-s-1)$.

## Exact finite operator

The operator $hB$ has bidegree $(s,-s)$, so it is nilpotent. On a source of bidegree $(a,b)$, its kth power is zero if $a+ks>m$ or $b-ks<0$. Consequently all inverses below are finite geometric series.

For the actual one-parameter family $A+\lambda B$, define

$$
\boxed{
\partial(\lambda)
=\lambda\pi B(1+\lambda hB)^{-1}i
=\sum_{k\ge0}(-1)^k\lambda^{k+1}\pi B(hB)^ki.}
\tag{3}
$$

The coefficient of $\lambda^{k+1}$ has bidegree

$$
\boxed{(1+(k+1)s,\ 1-ks).}
\tag{4}
$$

Its total exterior degree is always $q$. In particular the higher terms move monotonically toward larger $U$ degree and smaller $W$ degree; they are not independent arbitrary maps.

The finite perturbation identities give a homotopy equivalence

$$
(\Lambda V,A+\lambda B)\simeq(H_A,\partial(\lambda)).
\tag{5}
$$

For completeness, the maps are

$$
i_\lambda=(1+\lambda hB)^{-1}i,\qquad
\pi_\lambda=\pi(1+\lambda Bh)^{-1},\qquad
h_\lambda=(1+\lambda hB)^{-1}h,
$$

and substitution into (2), using $(A+\lambda B)^2=0$, gives

$$
(A+\lambda B)i_\lambda=i_\lambda\partial(\lambda),
\qquad
(A+\lambda B)h_\lambda+h_\lambda(A+\lambda B)
=1-i_\lambda\pi_\lambda.
$$

Thus (3) retains both the outgoing cycle condition and the incoming quotient. It is not a raw-kernel model. The transfer convention agrees with the finite identity used in the inherited [six-variable recurrence](../../syk-r-charge-concentration-2/work/six-dimensional-wall-recurrence.md), but here nilpotence comes from the two opposite bidegrees rather than a fixed auxiliary algebra.

## A sufficient support criterion

The first induced operator is $\overline B=\pi Bi$ on $H_A$, and $\overline B^2=0$. There is a finite filtration with first differential $A$ and next differential $\overline B$: use the integer weight

$$
\ell=(s+1)a-b
$$

on bidegree $(a,b)$. The $A$ differential preserves $\ell$, while $B$ raises it by $q s$. The associated spectral sequence therefore has the successive cohomologies $H_A$ and $H(H_A,\overline B)$ before its higher differentials.

In particular,

$$
\boxed{
\dim H_{A+B}^p\le\dim H^p(H_A,\overline B).}
\tag{6}
$$

Hence the actual two-stage condition

$$
H^p(H_A,\overline B)=0\qquad(|2p-m-n|>q)
\tag{7}
$$

is sufficient for a closed-window witness and therefore for RC at that dimension. Establishing (7) by a uniform construction would give a valid all-dimensional route. All its maps come from the same pair $(A,B)$; no generic-matrix assumption enters it.

Condition (7) is sufficient and need not be necessary. Higher terms in (3) can remove extra groups. The following actual family shows that the needed order can grow without bound at fixed $q$, even while $m-n$ stays bounded.

## An arbitrary length actual staircase

Fix an integer $L\ge1$. Use the following independent exterior generators:

* In $U$, take $u_{-1},u_0,\ldots,u_{L+1}$, and $v_{t,j}$ for $0\le t\le L$, $1\le j\le s-1$.
* In $W$, take $w_0,\ldots,w_{L+1}$, and $z_{t,j}$ for $0\le t<L$, $1\le j\le s-1$.

For $s=1$, the $v$ and $z$ lists are empty. Write

$$
V_t=\bigwedge_{j=1}^{s-1}v_{t,j},\qquad
Z_t=\bigwedge_{j=1}^{s-1}z_{t,j},
$$

with empty wedges equal to one. Define the actual coefficients

$$
A=\sum_{t=0}^{L-1}A_t,\qquad A_t=u_t w_t w_{t+2}Z_t,
$$

$$
B=\sum_{t=0}^{L}B_t,\qquad B_t=u_{t-1}u_{t+1}V_t w_t.
\tag{8}
$$

Every $A_t$ has bidegree $(1,s+1)$ and every $B_t$ has bidegree $(s+1,1)$. The dimensions are

$$
m=(L+1)s+2,\qquad n=Ls+2,
\qquad m-n=s=q-2.
\tag{9}
$$

Define source monomials, up to nonzero orientation signs, by

$$
\alpha_t=
\left(\prod_{j=-1}^{t-2}u_j\right)u_t
\left(\prod_{j=0}^{t-1}V_j\right)
\left(\prod_{j=t}^{L-1}w_{j+2}Z_j\right),
\qquad 0\le t\le L.
\tag{10}
$$

Their bidegrees are

$$
\deg_{U,W}\alpha_t=(1+ts,(L-t)s),
\qquad \deg\alpha_t=p:=Ls+1.
\tag{11}
$$

Let $y_t=B_t\alpha_t$. These products are nonzero, and for $t<L$ they have the same monomial support as $A_t\alpha_{t+1}$. Scale the source and target monomials successively so that their restricted differential is exactly

$$
A\alpha_0=0,\qquad A\alpha_t=-y_{t-1}\quad(1\le t\le L),
$$

$$
B\alpha_t=y_t\quad(0\le t\le L),\qquad
Ay_t=By_t=0.
\tag{12}
$$

Here $y_t$ has total degree $p+q$.

## Direct summand property

The span of the $\alpha_t$ and $y_t$ is an actual direct summand of the two-differential exterior complex, not merely an abstract staircase modeled on it.

To check outgoing arrows from $\alpha_t$, an $A_j$ with $j\le t-2$ meets one of its existing $u$ factors, $A_t$ meets $u_t$, and every $A_j$ with $j\ge t+1$ meets its remaining $w_{j+2}Z_j$ factors. Only $A_{t-1}$ can survive. Similarly, $B_j$ with $j<t$ meets $u_{j-1}$, $B_{t+1}$ meets $u_t$, and $B_j$ with $j\ge t+2$ meets $w_j$. Only $B_t$ survives. These are precisely the two arrows in (12).

No coefficient monomial $A_j$ or $B_j$ divides any $\alpha_t$, so there are no incoming arrows to the displayed source. For $t<L$, the only coefficient monomials dividing $y_t$ are $A_t$ and $B_t$, whose complementary monomials are exactly $\alpha_{t+1}$ and $\alpha_t$. The terminal $y_L$ has only the divisor $B_L$: its $W$ part is the single variable $w_L$, while its $U$ part is the full $U$ volume. Thus there are no incoming arrows from the complementary monomial span to the displayed target.

Finally every $A_j$ or $B_j$ has a repeated factor when multiplied by any $y_t$, proving the last part of (12). It follows that both the displayed span and its complementary monomial span are invariant under both multiplication operators. This proves the claimed direct-sum statement without computing an exterior matrix.

## Exact order of the correction

The $A$-cohomology of this summand is the two-dimensional space with basis $[\alpha_0],[y_L]$. Choose the contraction pairing $y_t$ with $-\alpha_{t+1}$ for $t<L$. The exact lifted source is

$$
\widetilde\alpha(\lambda)
=\alpha_0+\lambda\alpha_1+\cdots+\lambda^L\alpha_L.
$$

Equation (12) telescopes to

$$
\boxed{(A+\lambda B)\widetilde\alpha(\lambda)
=\lambda^{L+1}y_L.}
\tag{13}
$$

Equivalently, the exact transferred operator on this cohomology summand is

$$
\boxed{\partial(\lambda)[\alpha_0]=\lambda^{L+1}[y_L],
\qquad \partial(\lambda)[y_L]=0.}
\tag{14}
$$

All its coefficients through order $L$ vanish, and its coefficient at order $L+1$ is nonzero. Because the summand is isolated under both $A$ and $B$, no other classes or lower differentials can remove or alter this assertion. At $\lambda\ne0$ the summand is acyclic, while truncating (3) at any order at most $L$ leaves both classes.

The same conclusion is independent of the chosen contraction in its spectral-sequence meaning: the displayed isolated staircase has no differential between its endpoint classes until that order. Formula (14) supplies one explicit exact contraction realizing it.

## Location relative to RC

For (9),

$$
N=m+n=2p+q.
$$

The two endpoint classes before the last correction occur exactly at the permitted odd-dimensional endpoints $p,p+q$, in the zero-index residue. Thus this construction alone does not violate RC.

Add one unused generator to $W$, retaining the same actual pair $A,B$. The original staircase tensored with its degree-zero spectator factor remains an isolated summand of the transfer. Now

$$
N'=2p+q+1,\qquad
p=\frac{N'-q-1}{2},\qquad
m-(n+1)=q-3.
$$

Its source is the nearest degree below the closed window in even dimension, and its ordinary RC residue has nonzero index by the [absorbing-walk index lemma](balanced-koszul.md#index-sign-from-an-absorbing-walk). The order-$L+1$ correction removes this particular off-window class; every truncation through order $L$ retains it falsely. No claim is made about concentration of the other direct summands of this coefficient.

## Continuation boundary

The completed positive reduction is the exact mixed transfer (3)--(5) and the uniform sufficient criterion (7). The actual construction (8) proves that no fixed correction order can represent this entire mixed family in all dimensions, even at fixed $q$ and bounded dimension imbalance. It therefore prevents transferring a bounded-order formula from a special common-port construction to arbitrary opposite Koszul bidegrees.

This does not exclude a specially chosen mixed family for which the transfer truncates earlier or whose first induced complex already satisfies (7). It also does not exclude an all-order recurrence that controls the complete operator. Such a construction must establish a genuine support or kernel theorem for the shared-coefficient transferred complex; the bidegrees alone do not supply it.
