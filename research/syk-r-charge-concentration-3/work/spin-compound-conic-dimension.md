# The retained conic constraint count

Date: 2026-10-28. Status: the symbolic dimension formulas and the resulting capacity comparison are proved. They force no additional large primitive-channel kernel and establish no full upper bound. Independent review pending.

This is a distinct continuation of the frozen [conic comparison](spin-compound-conic.md). It retains the actual higher-factor quotient and connecting map in that note's (12)–(13). No finite parameter instance is used.

## The complete large-channel count

Keep $h\ge2$, $q=2h+1$, and write

$$
b=2j+\epsilon,\qquad \epsilon\in\{0,1\},\qquad
k=a+j,\qquad
s=h+1-a-2j-\epsilon\ge0.
\tag{1}
$$

The value $\epsilon=0$ is the even body sector and $\epsilon=1$ is its exterior-spectator sector at total physical degree $q+3$. Put

$$
t=s+j+1,\qquad u=t-1=s+j=h+1-k-\epsilon,
\qquad w=b+1,\qquad \ell=2s+b+3.
\tag{2}
$$

The fixed symplectic multiplicity has highest weight $(2^a,1^b)$ and partition size $2k+\epsilon$. Throughout this note assume $k\ge2$. This includes every even partition of size at least four and every odd partition of size at least five in the actual body decomposition.

Let $M=M_{a,b}$ denote the relative-S body multiplicity module. Its degree-u dimension is

$$
\boxed{m_u=w\binom{s+j+2}{2}-\ell\binom{j+1}{2}.}
\tag{3}
$$

The first relation term has coefficient degree $j-1$, and every later term is absent, proving (3) directly from the full body resolution.

The actual saturated module $N_g$ has resolution

$$
0\longrightarrow S(-1)\xrightarrow{P_g}
S(h-1)\otimes U\longrightarrow N_g\longrightarrow0.
\tag{4}
$$

Consequently

$$
\operatorname{Tor}_1^S(N_g,M)_t
=\ker[P_g:M_u\longrightarrow M_{u+h}\otimes U].
$$

The source degree plus h exceeds the body top degree by exactly $k-1$:

$$
(u+h)-(2s+b)=k-1>0.
$$

Thus this entire actual multiplication map is zero, uniformly in g, and

$$
\boxed{\operatorname{Tor}_1^S(N_g,M)_t=M_u.}
\tag{5}
$$

This is a degree statement about the actual Pfaffian action, not a rank assumption.

Let

$$
\mathcal F_{g;s,b}=\widetilde N_g\otimes\mathcal K_{s,b}(t),\qquad
D_{g;s,b}=h^0(\mathbb P^2,\mathcal F_{g;s,b}).
$$

Unlike a bound obtained only from conic restrictions, its dimension is now exact:

$$
\boxed{
D_{g;s,b}
=m_u+q\left[
\ell\binom{h-j-\epsilon}{2}
-w\binom{k-2}{2}
\right].}
\tag{6}
$$

To prove (6), compute the first body-relation kernel after tensoring with N. It is the global-section space defining D. The second and third body-resolution terms have coefficient degrees $-j-\epsilon-1$ and $-s-j-\epsilon-2$. From (4), their dimensions are respectively

$$
q\ell\binom{h-j-\epsilon}{2},\qquad
qw\binom{k-2}{2}.
$$

The higher Tor groups with N vanish because N has projective dimension one. Hence the third term injects, its image is the complete second-term kernel, and the first homology is (5). The resulting kernel dimension is (6). Binomial coefficients associated with a negative polynomial degree are zero; in the present range the displayed upper arguments are nonnegative.

## The actual higher-factor and torsion targets

The first condition in the conic comparison is the actual quotient

$$
H^0(\mathbb P^2,\mathcal F_{g;s,b})
\longrightarrow (C_g)_j\otimes W_1,
\qquad C_g=M_{1,g}(h-1),\quad \dim W_1=\ell.
\tag{7}
$$

The higher factor has minimal S shifts $(0,h-1,h+1,2h)$ and ranks $(q,qh,qh,q)$. Since $j<h$ for every channel in (1), its pure Hilbert data gives

$$
\boxed{
c_j:=\dim(C_g)_j
=q\left[\binom{h+j+1}{2}-h(2j+1)\right].}
\tag{8}
$$

This retains the actual higher factor. It does not replace it by the scalar quotient or infer a rank for (7).

On the kernel of (7), the second condition is the actual connecting map

$$
\delta_{g;s,b}:\mathcal Z_{g;s,b}
\longrightarrow(A_g(-1)\otimes_S M)_t.
\tag{9}
$$

Here $u=h+1-k-\epsilon<h$. Since the scalar ideal has no elements below degree h, the target in (9) is precisely $M_u$. Its dimension is the known $m_u$ in (3). The same degree comparison also makes the left scalar-Tor term in the conic exact sequence zero for these channels. Thus the complete actual compound Tor in each such multiplicity space is exactly $\ker\delta_{g;s,b}$ on the actual kernel of (7).

## The symbolic capacity balance

The dimension lower bound obtained by subtracting the full two constraint-target capacities from the ambient domain is

$$
\begin{aligned}
D_{g;s,b}-\ell c_j-m_u
&=q\ell\left[
\binom{h-j-\epsilon}{2}
-\binom{h+j+1}{2}+h(2j+1)
\right]
-qw\binom{k-2}{2}\\
&=\boxed{-q\left[
\epsilon\ell(h-j-1)+w\binom{k-2}{2}
\right]\le0.}
\tag{10}
\end{aligned}
$$

The equality follows from
$\binom{h-j}{2}-\binom{h+j+1}{2}=-h(2j+1)$
and
$\binom{h-j-1}{2}-\binom{h-j}{2}=-(h-j-1)$.

For even channels with $k=2$ or 3, these full capacities are exactly balanced. For larger even channels they have a surplus $qw\binom{k-2}{2}$. Every odd channel in the present range has the additional target surplus $q\ell(h-j-1)$.

Therefore this complete scalar Hilbert count does not force a positive additional kernel in any of the channels under consideration. It allows a zero residual kernel at the level of these capacities. This does not prove that the two actual constraints attain their capacities or are independent: the first map lands in a constrained relation space, and the second is defined only on its actual kernel. Dependencies could still force a kernel, but such a conclusion would require information about the actual $M_1$ quotient and connecting map beyond the dimensions in (3), (6), and (8).

The needed remaining statement is an upper bound for

$$
\ker\!\left[\delta_{g;s,b}:\ker(7)\to M_u\right]
\tag{11}
$$

uniformly over the actual relative family and all $(a,b)$, with the full $V_{\operatorname{Sp}(E)}(2^a,1^b)$ multiplicity retained. The balanced count is compatible with eliminating large channels, but does not perform that elimination. In particular, no quartic full-kernel bound follows from this note.

The conic proof and earlier relative obstruction remain frozen. No numerical rank, finite parameter enumeration, new incidence calculation, RESULT edit, or commit was used.
