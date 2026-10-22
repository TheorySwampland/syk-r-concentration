# Exterior tensor stability gap

Date: 2026-10-22. Status: direct representation-theoretic derivation, without a finite rank computation; awaiting independent review.

The unit [entry](../ENTRY.md) was read in full. This note computes the complete infinitesimal action spectrum of the exterior partition tensor. At the balanced parameter needed for the rank-stratum argument, it gives an absolute spectral gap and quantitative approximation by a common one-body operator. The companion Boolean-slice argument turns this approximation into a rank-stratum deficit; the spectral estimate alone does not establish that deficit.

## Exterior partition tensor

Let $V=\mathbb C^n$ with its standard Hermitian structure. For positive integers $a,b,c$ with $a+b+c=n$, put

$$
E_a=\Lambda^aV,\qquad E_b=\Lambda^bV,\qquad E_c=\Lambda^cV,
\qquad d_k=\binom nk.
$$

The normalized exterior partition vector is

$$
\Psi=\left(\frac{a!b!c!}{n!}\right)^{1/2}
\sum_{I\sqcup J\sqcup K=[n]}
\operatorname{sgn}(I,J,K)\,e_I\otimes e_J\otimes e_K,
\tag{1}
$$

where the subset sizes are $a,b,c$. It has norm one and transforms by the determinant under the diagonal unitary action. Each one-slot density matrix is $I_{E_k}/d_k$.

Define

$$
\mathcal L(X_a,X_b,X_c)
=(X_a\otimes I\otimes I+I\otimes X_b\otimes I+I\otimes I\otimes X_c)\Psi,
\tag{2}
$$

with domain inner product

$$
\|(X_a,X_b,X_c)\|_{\mathrm{av}}^2
=\sum_{k\in\{a,b,c\}}\frac{\operatorname{tr}(X_k^*X_k)}{d_k}.
\tag{3}
$$

If the exterior pairing is regarded as a covector tensor, use the restriction projections on its dual slots. Passing between that convention and (1) conjugates the operators and changes none of the spectra or Hilbert–Schmidt estimates below.

## Irreducible operator block

Under conjugation by $SU(n)$,

$$
\operatorname{End}(E_k)
=\bigoplus_{\ell=0}^{\min(k,n-k)}W_\ell,
\tag{4}
$$

where $W_\ell$ has highest weight $(1^\ell,0^{n-2\ell},-1^\ell)$, and each summand occurs once. One direct verification is to use the nonzero highest-weight operator

$$
R_{k,\ell}
=\varepsilon_1\cdots\varepsilon_\ell
\iota_{n-\ell+1}\cdots\iota_n\big|_{E_k}.
\tag{5}
$$

It replaces the last $\ell$ occupied coordinates by the first $\ell$. Commutation with the elementary positive-root operators verifies the highest-weight condition. The Weyl dimension formula gives

$$
\dim W_\ell=\binom n\ell^2-\binom n{\ell-1}^2.
$$

These dimensions telescope to $\dim\operatorname{End}(E_k)$, proving that the displayed inequivalent highest-weight submodules exhaust it. Thus no additional operator component is omitted in (4).

Write $(x)_\ell=x(x-1)\cdots(x-\ell+1)$, with $(x)_0=1$. In the averaged norm,

$$
\|R_{k,\ell}\|_{\mathrm{av}}^2
=\frac{\binom{n-2\ell}{k-\ell}}{\binom nk}
=\frac{(k)_\ell(n-k)_\ell}{(n)_{2\ell}}.
\tag{6}
$$

The cross-slot correlation is

$$
\langle R_{a,\ell}^{(a)}\Psi,
R_{b,\ell}^{(b)}\Psi\rangle
=(-1)^\ell\frac{(a)_\ell(b)_\ell}{(n)_{2\ell}}.
\tag{7}
$$

To obtain (7), fix the first and last $\ell$ coordinates. The two terms can match only when those two coordinate sets exchange their slot assignment. The remaining coordinates have slot sizes $a-\ell,b-\ell,c$. Their multinomial count, divided by the count in (1), is $(a)_\ell(b)_\ell/(n)_{2\ell}$. Exchanging the two sets has sign $(-1)^{\ell^2}=(-1)^\ell$.

Equivariance and multiplicity one imply that this single highest-weight matrix element determines the entire cross map on $W_\ell$. After normalizing each copy by (6), the $W_\ell$ block of $\mathcal L^*\mathcal L$ has diagonal entries one and off-diagonal entries

$$
\boxed{
g_{ab,\ell}
=(-1)^\ell
\sqrt{\frac{(a)_\ell(b)_\ell}
{(n-a)_\ell(n-b)_\ell}}.
}
\tag{8}
$$

Slots not containing $W_\ell$ are simply omitted. The formula is a direct count in the actual exterior tensor, rather than an independent choice of channel entries.

## Critical parameter and exact spectrum

Now take

$$
q\ge5\text{ odd},\qquad
n=3q-1,\qquad a=q-1,\qquad b=c=q,
$$

and set

$$
A=\binom n{q-1},\qquad B=\binom nq=2A.
$$

For $0\le\ell\le q-1$, put

$$
v_\ell=\frac{(q)_\ell}{(2q-1)_\ell},\qquad
u_\ell=\sqrt{
\frac{(q-1)_\ell(q)_\ell}{(2q)_\ell(2q-1)_\ell}},
\qquad s_\ell=(-1)^\ell.
$$

The block is

$$
G_\ell=
\begin{pmatrix}
1&s_\ell u_\ell&s_\ell u_\ell\\
s_\ell u_\ell&1&s_\ell v_\ell\\
s_\ell u_\ell&s_\ell v_\ell&1
\end{pmatrix}.
\tag{9}
$$

Its eigenvalue on the difference of the two equal-degree slots is $1-s_\ell v_\ell$. On their symmetric subspace the eigenvalues are

$$
1+\frac{s_\ell v_\ell}{2}
\ \pm\ \frac{v_\ell}{2}\left(3-\frac{2\ell}{q}\right),
\tag{10}
$$

because

$$
\frac{u_\ell^2}{v_\ell^2}
=\frac{(q-\ell)(2q-\ell)}{2q^2}.
$$

For $\ell=0$, the kernel consists of the two scalar balances. For $\ell=1$, the kernel is one copy of $\mathfrak{sl}(V)$, given by applying the same traceless one-body operator in each exterior degree. All other eigenvalues are positive. In particular,

$$
\ker\mathcal L
=\left\{
\bigl(d\Gamma_a(h)+s_aI,
d\Gamma_b(h)+s_bI,
d\Gamma_c(h)+s_cI\bigr):
\operatorname{tr}h=0,\ s_a+s_b+s_c=0
\right\},
\tag{11}
$$

where $d\Gamma_k(h)$ is the induced derivation on $\Lambda^kV$. This determines the full Lie stabilizer relevant to (2), without assuming a stabilizer classification.

The smallest positive eigenvalue on the full three-slot operator space is

$$
\gamma_q^{\mathrm{full}}
=1-\frac{q}{2(2q-1)}
=\frac{3q-2}{4q-2}.
\tag{12}
$$

It occurs at $\ell=2$ in the difference of the two equal-degree slots. For the rank-stratum application the last two operators are equal. On the subspace of tuples $(X,Y,Y)$, the exact positive spectral gap is the stronger value

$$
\boxed{
\gamma_q=1-\frac{q-2}{2(2q-1)}
=\frac{3q}{4q-2}>\frac34.
}
\tag{13}
$$

Here is a direct comparison over all operator degrees. For even $\ell\ge2$, the smaller eigenvalue in (10) is

$$
1-\frac{q-\ell}{q}v_\ell,
$$

whose subtracted term decreases with $\ell$ and is $(q-2)/(2(2q-1))$ at $\ell=2$. For odd $\ell\ge3$, that eigenvalue is

$$
1-\frac{(q-1)_{\ell-1}}{(2q-1)_{\ell-1}},
$$

with the same minimum at $\ell=3$. The positive $\ell=0,1$ eigenvalues are larger. At $\ell=q$, only the two degree-$q$ slots remain; their equal-operator eigenvalue is $1-v_q$, also larger than (13). This proves the claimed exact gap for every odd $q\ge5$, without a parameter scan.

## Rank-stratum consequence

Let $0\ne\alpha\in\Lambda^{q-1}V$, and consider the alternating slice

$$
M_\alpha:\Lambda^qV\longrightarrow(\Lambda^qV)^*,
\qquad M_\alpha(\beta)(\gamma)=\operatorname{top}(\alpha\beta\gamma).
$$

Let its rank be $\rho$ and its kernel be $K$. Suppose $T\subset\Lambda^{q-1}V$ satisfies

$$
\tau(T,K,K)=0,
\qquad t=\dim T,
\qquad \delta=\rho-t.
\tag{14}
$$

For a smooth constant-rank stratum, its tangent space is such a $T$, by differentiating kernel sections. Let $P_T,P_K$ be the orthogonal restriction projections on the dual tensor slots, and suppress the dual notation. Then

$$
H=P_T\otimes I\otimes I+
I\otimes P_K\otimes I+
I\otimes I\otimes P_K-2I
$$

has no eigenvalue $1$ on the support of $\Psi$, because the triple projection vanishes by (14). Its supported eigenvalues are $0,-1,-2$. The scalar marginal identities give

$$
-\langle\Psi,H\Psi\rangle
=2-\frac{t}{A}-2\frac{B-\rho}{B}
=\frac{\delta}{A}.
$$

Consequently,

$$
\frac{\delta}{A}\le\|H\Psi\|^2\le\frac{2\delta}{A}.
\tag{15}
$$

Apply (13) to the tuple $(P_T-\tfrac23I,P_K-\tfrac23I,P_K-\tfrac23I)$. Orthogonal projection onto (11) respects both Hermitian adjoint and exchange of the equal-degree slots. Hence there are one common traceless Hermitian operator $h$ on $V$ and real scalars $u,v$ satisfying $u+2v=2$ such that

$$
X=d\Gamma_{q-1}(h)+uI,
\qquad Y=d\Gamma_q(h)+vI,
$$

and

$$
\boxed{
\|P_T-X\|_{\mathrm{HS}}^2+
\|P_K-Y\|_{\mathrm{HS}}^2
\le\frac{2\delta}{\gamma_q}
<\frac83\delta.
}
\tag{16}
$$

The unnormalized estimate has no hidden exterior-dimension factor: by $B=2A$, the averaged squared norm of a shared-slot tuple $(X,Y,Y)$ is exactly $(\|X\|_{\mathrm{HS}}^2+\|Y\|_{\mathrm{HS}}^2)/A$.

Thus a small rank-stratum deficit forces both projections to be close to affine functions of the same one-body operator. After diagonalizing $h$, those affine functions are ordinary degree-one functions on the two fixed-cardinality subset slices. This is the precise input required by Boolean-slice stability.

For completeness, equality $\delta=0$ is already impossible when $T$ is the tangent of a nonzero conic rank stratum. Its radial direction contains $\alpha$, whose nonzero slice is supported on $K^\perp\times K^\perp$; this is an eigenvalue-$-1$ part of $H$. Equation (15) would force it to vanish. This only yields the integer deficit one and is weaker than the quantitative Boolean-slice continuation.

## Scope

Equations (8), (13), and (16) are uniform, explicit statements about the actual exterior tensor. In particular, they settle the spectral-gap and infinitesimal-stabilizer components of this approach. They do not by themselves imply a deficit exceeding a moving-plane parameter dimension. That step requires projection rounding and the additional restrictions satisfied by an actual alternating slice kernel.
