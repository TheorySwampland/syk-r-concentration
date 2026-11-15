# The exact terminal source in the depth-zero chain

Date: 2026-11-15. Status: the polynomial normal form and complete terminal-kernel classification below have uniform derivations, pending independent review. They identify actual first-factor sources and strengthen the necessary mixed-rank bound. They do not prove that these sources survive the mixed top-star quotient.

The [entry](../ENTRY.md) was read in full. The accepted [depth-zero body model](depth-zero-body-model.md), [ordered first-factor equation](repaired-chain-recurrence.md), and [exact mixed quotient](star-diagonal-primitive-factor.md) are the starting points. No finite physical parameter instance or numerical rank calculation is used. The Markdown style skill is applied to this note.

## Actual polynomial model

Fix $c\ge1$, put $n=c+1$ and $k=c-1$, and let

$$
R=\mathbb C[u,v],\qquad
\mathcal B=\operatorname{Sym}^n\langle e,f\rangle\otimes R_k.
$$

The complete body multipliers on this critical source are

$$
x=u\partial_f,\qquad
y=\frac{v\partial_f-u\partial_e}{2},\qquad
z=-v\partial_e.
\tag{1}
$$

For arbitrary scalar nodes $t_0,\ldots,t_{h-1}$, write

$$
F_i=x+t_i y
=\left(u+\frac{t_i v}{2}\right)\partial_f
-\frac{t_i u}{2}\partial_e.
$$

The literal first-factor source is

$$
K_z=\{(p_0,\ldots,p_h)\in\mathcal B^{h+1}:
F_ip_i+zp_{i+1}=0\text{ for }0\le i<h\}.
\tag{2}
$$

The theorem below does not require distinct or nonzero nodes. In particular it applies to the distinct, nonzero-node family used by the full Schur construction.

## A commuting polynomial transfer with retained integration constant

Define the fixed nilpotent operator on $\operatorname{Sym}^n\langle e,f\rangle$ by

$$
J(e^j f^{n-j})=
\frac{n-j}{j+1}e^{j+1}f^{n-j-1}
\quad(0\le j<n),\qquad J(e^n)=0.
\tag{3}
$$

Then $J^{n+1}=0$ and $\partial_eJ=\partial_f$. In the binomial basis $\binom nj e^j f^{n-j}$ it is one ordinary nilpotent Jordan shift. Put

$$
A_i(u,v)=
\left(u+\frac{t_i v}{2}\right)J-\frac{t_i u}{2}I.
\tag{4}
$$

The actual chain equation in (2) is exactly equivalent to

$$
\boxed{
vp_{i+1}=A_i(u,v)p_i+f^n C_i(u,v),
\qquad C_i\in R_{k+1}.
}
\tag{5}
$$

Indeed, applying $\partial_e$ to (5) gives $v\partial_ep_{i+1}=F_ip_i$. Conversely this derivative identity says the difference in (5) is independent of $e$, hence is $f^n$ times a homogeneous polynomial of degree $k+1$ in $u,v$.

All $A_i$ are polynomials in the same $J$, with commuting scalar coefficients, so they commute. This does not remove the constants $C_i$ or the divisibility by $v$ in (5). For arbitrary inputs, these remain exact polynomial-lattice conditions; division by $v$ is not an operation on the body module.

## Complete terminal-kernel theorem

Assume $h\ge k+1=c$. Let

$$
T_{h,c}=\ker(K_z\xrightarrow{p\mapsto p_0}\mathcal B).
$$

Then every member of $T_{h,c}$ is supported in the last $k+1=c$ source slots:

$$
\boxed{p_i=0\quad\text{for }0\le i<h-k.}
\tag{6}
$$

For $0\le r\le k$ and $a\in R_{k-r}$, define the following literal chain, denoted $P^{(r,a)}$. Set $j=h-r$, put $p_i=0$ for $i<j$, and for $0\le\ell\le r$ put

$$
\boxed{
p_{j+\ell}
=v^{r-\ell}a(u,v)
\left(\prod_{i=j}^{j+\ell-1}A_i(u,v)\right)f^n.
}
\tag{7}
$$

The empty product is the identity. Formula (7) is polynomial at every slot: the remaining power of $v$ is nonnegative. Every coefficient has $u,v$ degree $k$ and $e,f$ degree $n$. The chain equation immediately follows from $\partial_e A_i=F_i$ as an operator identity in the sense used above; equivalently it follows from (5) with $C_i=0$ on the propagated part. At its first slot, $zp_j=0$, so the preceding zero slot also satisfies (2).

The parameterization is an isomorphism

$$
\boxed{
\bigoplus_{r=0}^{c-1}R_{c-1-r}\xrightarrow{\sim}T_{h,c},
\qquad(a_r)_r\longmapsto\sum_rP^{(r,a_r)}.
}
\tag{8}
$$

Consequently

$$
\boxed{\dim T_{h,c}=\frac{c(c+1)}2.}
\tag{9}
$$

This is the whole kernel of the first-slot projection, not merely a constructed subspace of it.

## Proof of completeness

Suppose a nonzero chain in (2) has $p_0=0$, and let $j\ge1$ be its earliest nonzero slot. The preceding equation gives $\partial_ep_j=0$, so

$$
p_j=f^n g(u,v),\qquad 0\ne g\in R_k.
\tag{10}
$$

Propagate (5) over the fraction field of $R$, retaining all integration constants. After $\ell\le n$ steps, the coefficient of $e^\ell f^{n-\ell}$ in $p_{j+\ell}$ is

$$
\boxed{
\binom n\ell\,v^{-\ell}g(u,v)
\prod_{i=j}^{j+\ell-1}
\left(u+\frac{t_i v}{2}\right).
}
\tag{11}
$$

Every integration constant introduced later starts at $e$ degree zero and has fewer than $\ell$ subsequent transfers, so it cannot contribute to this coefficient. In the product of the $A_i$, only choosing the $J$ term at every step reaches $e$ degree $\ell$; $J^\ell f^n=\binom n\ell e^\ell f^{n-\ell}$. This proves (11) without deleting the lower coefficients or integration constants.

Each linear factor in (11) is coprime to $v$. Polynomiality therefore forces

$$
v^\ell\mid g\quad\text{whenever }\ell\le\min\{h-j,n\}.
\tag{12}
$$

If $h-j\ge k+1$, choose $\ell=k+1=c\le n$. Then (12) contradicts $\deg g=k$. Hence $j\ge h-k$, proving (6).

Write $r=h-j\le k$. Taking $\ell=r$ in (12) gives $g=v^r a$ for a unique $a\in R_{k-r}$. Subtract the canonical chain (7). This removes the earliest nonzero slot and preserves all equations. Repeating at the next nonzero slot proves spanning in (8). The earliest nonzero slot of (7) is exactly $h-r$, so the same triangular argument proves linear independence.

## Exact terminal coordinate and mixed-rank consequence

The last component of (7) has highest $e$ degree exactly $r$, with coefficient

$$
\boxed{
[e^r f^{n-r}]\,p_h
=\binom nr\,a(u,v)
\prod_{i=h-r}^{h-1}
\left(u+\frac{t_i v}{2}\right).
}
\tag{13}
$$

Its coefficient is nonzero for nonzero $a$, and different $r$ have different highest $e$ degrees. Thus the last-slot map is injective on the complete terminal space, and (13) gives an explicit triangular description of its actual image in the critical body. These source vectors are distinct even when nodes coincide.

For the distinct nonzero-node family, the full first-factor kernel also obeys the accepted dimension bound $\dim K_z\ge b-h$, where $b=c(c+2)$. Combining that bound with (9) gives

$$
\boxed{
\dim K_z\ge
\max\left\{c(c+2)-h,\frac{c(c+1)}2\right\}
\qquad(h\ge c).
}
\tag{14}
$$

The full physical depth-zero range $h\ge2c-1$ satisfies $h\ge c$. The exact [diagonal-factor theorem](star-diagonal-primitive-factor.md) identifies $Y\otimes K_z$ as the literal kernel of the projected middle $YY$ map. Therefore injectivity of the full star Schur operator requires

$$
\boxed{
\operatorname{rank}S_{XY}\ge h\max\left\{c(c+2)-h,\frac{c(c+1)}2\right\}.
}
\tag{15}
$$

In particular a terminal source of dimension $hc(c+1)/2$ must be detected by the actual mixed quotient for every chain length in the physical range. Adding nodes cannot remove this source at the first-factor stage.

The mixed quotient remains essential: (7) only solves $L^{\mathsf T}p=0$. Its cross compound source still has the output (19)–(22) in the diagonal-factor note, and that output may be nonzero after the unique $\Lambda^2Y$ repair. No permanent full-compound kernel or generic RC counterexample is claimed.

## Bundle interpretation and its remaining index

For nonzero nodes, the differential chain also defines a pointwise-surjective map on $\mathbb P^1_{[u:v]}$,

$$
\mathcal O^{(h+1)(n+1)}
\longrightarrow\mathcal O(1)^{hn}.
\tag{16}
$$

At every coefficient point, each diagonal derivation $F_i$ is nonzero, and its map $\operatorname{Sym}^n\langle e,f\rangle\to\operatorname{Sym}^{n-1}\langle e,f\rangle$ is onto. Backward substitution proves the displayed surjectivity. If $\mathcal E$ is its kernel bundle, then

$$
\operatorname{rank}\mathcal E=h+n+1,\qquad
\deg\mathcal E=-hn,\qquad
K_z=H^0(\mathbb P^1,\mathcal E(k)).
\tag{17}
$$

For $h\ge2$, $n\ge2$, and distinct nonzero adjacent nodes, the only degree-zero polynomial kernel is the last-slot vector $f^n$. To see this, the coefficient of $u$ forces $p_i$ for $i<h$ to be proportional to $(e+t_i f/2)^n$. The coefficient of $v$ between consecutive slots then equates two distinct $(n-1)$st powers, forcing both scalar coefficients to vanish. The final equation leaves $p_h$ proportional to $f^n$. Thus $\mathcal E$ has exactly one trivial summand. Its other Kronecker minimal indices are not determined here.

The explicit terminal theorem supplies a complete part of the actual global-section space without assuming a generic splitting type for this correlated pencil. A complete splitting theorem could determine the remaining first-factor source, but it would still leave the mixed quotient obligation above.
