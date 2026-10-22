# One cubic annihilator: Schur reduction and Gram barrier

Date: 2026-10-22. Status: exact theoretical reduction and a certificate that the stated independent scalar-Gram inequalities do not prove the desired dimension bound; awaiting review. The unit entry was reread in full. No finite exterior instance, rank computation, or enumeration was performed.

The [one quadratic annihilator theorem](zero-product-one-quadratic-annihilator.md) proves a uniform fixed-coefficient incidence deficit. This note gives the corresponding three-variable Schur reduction, including both occurrences of the shared quadratic correction and the affine final correction. It then exhibits an exact positive relaxation direction for every allowed interaction order. This is a limitation of these inequalities, not an actual zero-product counterexample.

## Nonzero degeneration and expansion

Let $q\ge5$ be odd, $p=q-1$, $n=3q+1$, $V=\mathbb C^n$, and $M=\binom nq$. For a nonzero cubic $B$, consider pairs of nonzero $q$-forms satisfying $Bd=hd=0$.

As in the quadratic note, projectivize both nonzero outputs. The incidence is closed over $\mathbb P(\Lambda^3V)$ and its projection is proper. Scaling the complement of a coordinate three-plane on which $B$ has a nonzero coefficient degenerates $B$ to $x_1x_2x_3$. Upper semicontinuity of proper fibers therefore reduces an upper dimension estimate to this decomposable cubic. Allowing the zero output during an affine limit would introduce an $M$-dimensional component and is not a valid substitute.

Write $V=X\oplus W$, $X=\langle x_1,x_2,x_3\rangle$, and $m=\dim W=3p+1$. The equation $x_1x_2x_3d=0$ is equivalent to the unique expansion

$$
\begin{aligned}
d&=\sum_i x_iP_i+\sum_{i<j}x_ix_jQ_{ij}+x_1x_2x_3R,\\
h&=h_0+\sum_i x_iH_i+\sum_{i<j}x_ix_jL_{ij}+x_1x_2x_3S,
\end{aligned}
\tag{1}
$$

where $P_i,H_i$ have degree $p$, $Q_{ij},L_{ij}$ have degree $p-1$, $R,S$ have degree $p-2$, and $h_0$ has degree $p+1$ in $W$. In particular $p$ is even.

Put

$$
a=\binom m{p+1},\quad b=\binom mp,\quad
c=\binom m{p-1},\quad e=\binom m{p+2},\quad
f=\binom m{p-2},
\qquad M=a+3b+3c+f.
\tag{2}
$$

For the convention $h\wedge d=0$, multiplying the degree-one and degree-three equations by $-1$ gives the following exact system:

$$
\begin{aligned}
h_0P_i&=0,\\
h_0Q_{ij}+H_iP_j-H_jP_i&=0\qquad(i<j),\\
h_0R-H_1Q_{23}+H_2Q_{13}-H_3Q_{12}
+L_{12}P_3-L_{13}P_2+L_{23}P_1&=0.
\end{aligned}
\tag{3}
$$

The coefficient $S$ is free. Thus on the active inputs $(h_0,H,L)$ the multiplication matrix has the block form

$$
\begin{pmatrix}
L_0&0&0\\
\mu_Q&L_1&0\\
\mu_R&\nu_Q&L_2
\end{pmatrix},
\tag{4}
$$

with the entries defined by (3). In particular,

$$
\nu_Q(H)=-H_1Q_{23}+H_2Q_{13}-H_3Q_{12},
\qquad
L_2(L)=L_{12}P_3-L_{13}P_2+L_{23}P_1.
$$

The source and target dimensions of $L_0,L_1,L_2$ are respectively

$$
a\longrightarrow3b,\qquad
3b\longrightarrow3a,\qquad
3c\longrightarrow e.
$$

## Exact correction rank

Fix the leading triple $P=(P_1,P_2,P_3)$ and write $r_i=\operatorname{rank}L_i$. Define

$$
K_0=\ker L_0,\qquad C_1=\operatorname{coker}L_1,
\qquad
A_Q=\pi_1\mu_Q|_{K_0},\qquad u=\operatorname{rank}A_Q,
$$

and $K_0'=\ker A_Q$. Separately put

$$
K_1=\ker L_1,\qquad C_2=\operatorname{coker}L_2,
\qquad
B_Q=\pi_2\nu_Q|_{K_1},\qquad v=\operatorname{rank}B_Q.
$$

Choose a linear lift $H_0:K_0'\to(\Lambda^pW)^3$ satisfying $L_1H_0=-\mu_Q$. The final Schur map is

$$
S_R:K_0'\longrightarrow C_2/\operatorname{im}B_Q,
\qquad
z\longmapsto[zR+\nu_QH_0z],
\qquad w=\operatorname{rank}S_R.
\tag{5}
$$

Changing $H_0$ changes its value by $\nu_Q(K_1)$, so the displayed map is independent of the chosen lift. Block elimination in (4) proves

$$
\boxed{\quad
\rho_d=r_0+r_1+r_2+u+v+w.
\quad}
\tag{6}
$$

This is the rank on the complete degree-$q$ input, since its remaining $S$-space is in the kernel. The two appearances of $Q$ are retained. The final map (5) is affine, rather than linear, in $R$ when $P,Q$ are fixed.

## Individual scalar-Gram bound

Use the constant-rank projection inequality from the quadratic note. It applies to the full exterior tensors because their one-slot Gram operators are scalar, including the direct-sum indices in (4).

For a simultaneous leading rank stratum of dimension $t$,

$$
\begin{aligned}
t&\le a_0r_0,&a_0&=1+\frac{3b}{a}=\frac{5p+4}{2p+1},\\
t&\le a_1r_1,&a_1&=1+\frac ba=\frac{3p+2}{2p+1},\\
t&\le a_2r_2,&a_2&=\frac bc+\frac{3b}{e}
=\frac{(p+1)(11p+10)}{2p(2p+1)}.
\end{aligned}
\tag{7}
$$

The three relevant tensor slot dimensions are $(3b,a,3b)$, $(3b,3b,3a)$, and $(3b,3c,e)$.

For fixed $P$, a simultaneous rank-$(u,v)$ stratum of $Q$ satisfies both inequalities

$$
\begin{aligned}
\dim Y_Q
&\le3c\left(\frac{r_0+u}{a}+\frac{r_1+u}{3a}\right),\\
\dim Y_Q
&\le3c\left(\frac{r_1+v}{3b}+\frac{r_2+v}{e}\right).
\end{aligned}
\tag{8}
$$

For the first use the full tensor of degrees $(p-1,p+1,p+1)$, including its three-component index. For the second use degrees $(p-1,p,p+2)$. The actual kernels and left kernels are subspaces of these full slots, exactly as in the projected correction argument of the quadratic note.

For fixed $P,Q$, a rank-$w$ stratum of $R$ satisfies

$$
\boxed{\quad
\dim Y_R
\le f\left(\frac{r_0+u+w}{a}
+\frac{r_2+v+w}{e}\right).
\quad}
\tag{9}
$$

Indeed, the domain in (5) has dimension $a-r_0-u$ and its target has dimension $e-r_2-v$. Their kernel and left-kernel dimensions are obtained by subtracting $w$. Differentiating (5) along a constant-rank stratum differentiates only $zR$; the translation $\nu_QH_0z$ is fixed. The full tensor of degrees $(p-2,p+1,p+2)$ therefore gives (9). Omitting this affine translation in the rank itself would not be valid.

For each such combined stratum, the incidence dimension is at most

$$
M+t+\dim Y_Q+\dim Y_R
-(r_0+r_1+r_2+u+v+w).
\tag{10}
$$

## Exact positive relaxation certificate

The inequalities (7)–(9), by themselves, cannot make (10) smaller than $M$. This failure holds in their real linear relaxation for every $p\ge4$, not only in an asymptotic approximation.

Set $u=v=w=0$ and choose

$$
\frac{r_0}{t}=\frac{2p+1}{5p+4},\qquad
\frac{r_1}{t}=\frac{2p+1}{3p+2},\qquad
\frac{r_2}{t}=\frac{2p(2p+1)}{(p+1)(11p+10)}.
\tag{11}
$$

All three leading bounds are equalities. The two available upper allowances for $\dim Y_Q/t$ become

$$
\begin{aligned}
Q_1&=\frac{p(7p+5)}{(5p+4)(3p+2)},\\
Q_2&=\frac{p}{2(p+1)}
\left(\frac{2p+1}{3p+2}
+\frac{3(p+2)}{11p+10}\right),
\end{aligned}
\tag{12}
$$

while the allowance for $\dim Y_R/t$ is

$$
R_0=\frac{p(p-1)}{2(2p+3)}
\left(\frac1{5p+4}
+\frac{p+2}{(p+1)(11p+10)}\right).
\tag{13}
$$

These choices also respect all ambient rank and parameter-dimension upper bounds after taking $t>0$ sufficiently small; for instance $t=b$ respects those real upper bounds throughout $p\ge4$.

Define the two possible normalized excesses

$$
D_i=1+Q_i+R_0-\frac{r_0+r_1+r_2}{t}.
$$

Exact simplification gives

$$
\begin{aligned}
D_1&=
\frac{(p+2)(3p+2)(8p^2+25p+15)}
{2(p+1)(2p+3)(5p+4)(11p+10)},\\
D_2&=
\frac{(p+2)(37p^4+155p^3+217p^2+131p+30)}
{(p+1)(2p+3)(3p+2)(5p+4)(11p+10)}.
\end{aligned}
\tag{14}
$$

Both are positive. In fact both exceed $1/10$: the numerators after subtracting $1/10$ and using their respective positive denominators are

$$
\begin{aligned}
D_1-\frac1{10}
&=\frac{5p^4+116p^3+335p^2+309p+90}
{5(p+1)(2p+3)(5p+4)(11p+10)},\\
D_2-\frac1{10}
&=\frac{40p^5+681p^4+2199p^3+2774p^2+1596p+360}
{10(p+1)(2p+3)(3p+2)(5p+4)(11p+10)}.
\end{aligned}
\tag{15}
$$

Taking the smaller allowance in (12) therefore still permits the upper count (10) to be greater than $M+t/10$. Since this is a feasible direction of the complete stated linear inequalities, no convex reweighting of those inequalities can yield a deficit. Their asymptotic direction is

$$
(r_0,r_1,r_2)/t\longrightarrow(2/5,2/3,4/11),
\quad \dim Y_Q/t\longrightarrow7/15,
\quad \dim Y_R/t\longrightarrow4/55,
$$

with excess $6t/55$.

This does **not** assert the existence of actual coefficient strata attaining the allowances. Integrality and further geometric relations were not discarded from the original problem; they are simply absent from this particular scalar-Gram relaxation. A successful proof must add such a joint relation or use a different estimate.

## Quadratic reduction and remaining correction problem

The leading triple has coefficient rank at most two exactly when its linear-in-$X$ part is supported on a two-plane $X'\subset X$. Every degree-two or degree-three element of $\Lambda X$ already belongs to the ideal generated by $X'$. Hence this condition is equivalent to $d\in(X')$ for some two-plane inside the chosen carrier $X$. The volume of $X'$ then annihilates $d$, and the existing one-quadratic-annihilator theorem applies. The genuinely new branch has three independent leading coefficients $P_i$.

Oddness supplies no additional equation among the correction coefficients: each summand of $d$ has odd total degree, so the mixed terms in $d^2$ cancel for arbitrary $P,Q,R$. In particular, one cannot impose $\sum_i P_iQ_{jk}=0$ by extracting a mixed term from $d^2=0$.

What remains is a joint restriction on the leading triple and the two projected actions of the same $Q$, or an upper bound on the final affine Schur family stronger than (9). The rank identity (6), bounds (7)–(9), and positive certificate (14)–(15) preserve this remaining problem explicitly. They neither prove a fixed-cubic incidence deficit nor refute one.
