# The next terminal source has an exact repaired star difference

Date: 2026-11-15. Status: the complete two-layer source parameterization, canonical exterior-square repair, exact quotient identity, and shifted linear-multiplier defect below have uniform derivations, pending independent review. They do not establish injection of the length-one layer or the full mixed map.

The [entry](../ENTRY.md) was read in full. The actual [terminal source](chain-terminal-source.md), [full mixed quotient](star-diagonal-primitive-factor.md), and [shortest-terminal closure](terminal-corrected-normal.md) are accepted inputs. The complete null-annihilator module is retained from [the null-annihilator calculation](null-annihilator-mixed-repair.md). The Markdown style skill is applied. No finite physical parameter instance or numerical rank is computed.

## The whole source of terminal length at most one

Put $M=M_{s,2c}$, $c\ge1$, $m=s+c$, $d=m-1$, and $N=\operatorname{Ann}_M(z)$. Retain the actual rectangular chain with $h$ columns, set $l=h-1$, and write

$$
L_j=D_j+z\delta_{jl}r,\qquad r=e_h,
\qquad f_i=x+t_i y.
$$

Here $D$ is lower bidiagonal, with diagonal $f_i$ and subdiagonal $z$. For every auxiliary column index $j$, choose

$$
r_j\in N_d,\qquad q_j\in M_{d-1},\qquad z^2q_j=0,
\qquad b_j=zq_j.
\tag{1}
$$

The corresponding complete first-factor vector has only its last two coordinates nonzero:

$$
\boxed{
p_l^{(j)}=b_j,\qquad
p_h^{(j)}=r_j-f_lq_j.
}
\tag{2}
$$

The two possible nontrivial chain equations are $zp_l^{(j)}=z^2q_j=0$ and $f_lp_l^{(j)}+zp_h^{(j)}=0$. Thus (2) is a literal first-factor source. It contains every canonical terminal source of lengths zero and one.

The parameterization has the exact redundancy

$$
\boxed{q_j\mapsto q_j+\theta_j,\qquad
r_j\mapsto r_j+f_l\theta_j,\qquad \theta_j\in N_{d-1}.}
\tag{3}
$$

The quotient parameter of the new layer is therefore

$$
\boxed{B_1=N_d\cap zM_{d-1},\qquad q_j\bmod N_{d-1}\longmapsto b_j.}
\tag{4}
$$

The actual CI branching shows $\dim B_1=c(s+1)-1$: among the $c(s+1)$ critical null-annihilator lines, only the component indexed by $(\mu,j)=(c,c)$ has no lower $z$ preimage. The [null-square module](null-square-terminal-module.md) identifies the resulting binary evaluation condition and the complete initial free window of $\operatorname{Ann}(z^2)$. Therefore the full source (2) has dimension $h[2c(s+1)-1]$, while its quotient by the old shortest-terminal source has dimension $h[c(s+1)-1]$. When $c=1,s=0$, that new quotient is zero, as required.

## Subtract one literal exterior-square repair

Write $q=(q_0,\ldots,q_l)^{\mathsf T}$, $b=zq$, and $\rho=(r_0,\ldots,r_l)^{\mathsf T}$ for the vector of old coefficients. Let $a=(a_0,\ldots,a_l)^{\mathsf T}$ be the actual top-star coefficients, so $\Xi=ar^{\mathsf T}-ra^{\mathsf T}$.

For the pure length-one part $\rho=0$, the last-coordinate and star-contraction columns are

$$
u=-f_lq,\qquad v=a_l b.
$$

The complete top and root output from the mixed source is consequently

$$
\boxed{
H_{q,0}=-y f_l\,a\wedge Dq,
\qquad
H_{q,r}=y\,a f_l b_l-y a_l Db.
}
\tag{5}
$$

These formulas include the root component; its second term is the actual star contraction and is not optional.

Define the literal skew repair

$$
\boxed{W_{\mathrm{can}}=y(qa^{\mathsf T}-aq^{\mathsf T})
\in\Lambda^2Y\otimes M_d.}
\tag{6}
$$

Its top output is

$$
\Lambda^2D(W_{\mathrm{can}})
=y(Dq)\wedge(Da)=-y(Da)\wedge Dq.
$$

For the root output, the last column of $W_{\mathrm{can}}$ is $y(a_lq-aq_l)$, so the actual root map gives

$$
E_z(W_{\mathrm{can}})
=-zD\,[y(a_lq-aq_l)]
=-y a_lDb+y(Da)b_l.
\tag{7}
$$

Now put

$$
\boxed{\delta_a=Da-f_la,
\qquad
(\delta_a)_i=(t_i-t_l)y a_i+z a_{i-1},
\qquad a_{-1}=0.}
\tag{8}
$$

The $t_i$ in (8) are the original scalar nodes. Subtracting (6)--(7) from (5) proves the exact full-output identity

$$
\boxed{
H_q-\Lambda^2L(W_{\mathrm{can}})
=\left(y\,\delta_a\wedge Dq,\ -y\,\delta_a b_l\right).
}
\tag{9}
$$

Both entries have the required body degree $d+2$. No quadratic inverse has been changed or omitted: (6) is an actual source vector, and (9) is an equality before taking the quotient by $\operatorname{im}\Lambda^2L$.

## The exact quotient after the old shortest layer

Let

$$
\mathscr C=
\operatorname{coker}\left(\Lambda^2L:
\Lambda^2Y\otimes M_d\to\Lambda^2X\otimes M_{d+2}\right).
$$

The contribution of the arbitrary old coefficient vector $\rho$ is its full shortest-terminal response, represented by $(y a\wedge D\rho,0)$. Consequently the complete length-zero-plus-one equation is exactly

$$
\boxed{
\mathcal M_a(\rho)+
\left[\left(y\,\delta_a\wedge Dq,-y\,\delta_a b_l\right)\right]=0
\quad\text{in }\mathscr C.
}
\tag{10}
$$

Thus the next-layer map modulo the entire old image is a well-defined actual map

$$
\boxed{
Y\otimes B_1\longrightarrow
\mathscr C/\operatorname{im}(\mathcal M_a|_{Y\otimes N_d}),
\quad
b\longmapsto
\left[\left(y\,\delta_a\wedge Dq,-y\,\delta_a b_l\right)\right].
}
\tag{11}
$$

Independence of the lift $q$ follows from (3): changing it changes the original source only by an old shortest-terminal source and changes (6) by a literal exterior-square repair. Thus (11) includes both required quotients. Injection of the old layer alone does not establish injection of (11).

The coefficient $a_l$ cancels from $\delta_a$ entirely. In particular, if $a=e_l$, then $\delta_a=0$ and every pure length-one source is repaired exactly by (6). This is an actual kernel statement for that sparse star specialization, not for a generic full star. More generally the next-layer response is controlled by the actual difference $(D-f_lI)a$; its two terms in (8) retain the scalar-node difference and the neighboring auxiliary shift together.

## The first shifted linear multiplier has a specific defect

Multiplying a longer source by $z$ does not permit a direct reuse of the shortest-layer linear-preimage lemma. Its first shifted obstruction is the space

$$
\mathcal D_f=
\ker(f:M_{m+1}\to M_{m+2})\cap z^2M_{m-1},
\qquad f=x+ty,\quad t\ne0.
\tag{12}
$$

Choose the other null form $x'$ in $\langle f,z\rangle$ and normalize $f=x'+\beta z$, $\beta\ne0$. In the actual secant CI branching, write a component as

$$
R_{\mu+j,\mu-j}
=\mathbb C[x',z]/(x'^{\mu+j+1},z^{\mu-j+1}),
\quad c\le\mu\le s+c,\quad -c\le j\le c.
$$

The global middle degree corresponds to local degree $\mu$. The kernel of $f$ at local degree $\mu+1$ is its Lefschetz spin-one primitive; it occurs exactly for $j=-1,0,1$. Its smallest $z$ exponent is respectively $2,1,0$, with a nonzero coefficient. Thus its intersection with $z^2R_{\mu+j,\mu-j}$ consists exactly of the $j=-1$ primitive line.

An explicit representative in that component is

$$
\boxed{
\psi_\mu(f)=z^2\sum_{i=0}^{\mu-1}
(-\beta^{-1})^i x'^i z^{\mu-1-i}.
}
\tag{13}
$$

It is a literal $z^2$ multiple of a critical-degree vector. Multiplying (13) by $x'+\beta z$ cancels all interior terms; the remaining two monomials vanish at the two CI boundaries. Distinct components remain independent. Hence

$$
\boxed{\dim\mathcal D_f=s+1.}
\tag{14}
$$

For $c\ge2$ and two independent forms $f,g$, the two-plane annihilator theorem at degree $m+1<s+2c$ also gives $\mathcal D_f\cap\mathcal D_g=0$. This intersection statement applies to one common vector. It does not identify the different node-dependent vectors propagated through (10), and no such replacement is made here. At $c=1$ that degree reaches the Tor boundary, so this intersection conclusion is not asserted.

## Remaining rank obligation

Equation (11) is the next actual rank problem after the proved shortest-terminal injection. Its domain has the exact one-condition subspace $B_1$, the old image is fully retained, and the canonical repair (6) removes the last star coefficient from the pure length-one response. The explicit shifted defect (13) shows why an uncorrected induction of the shortest linear lemma fails at the next body degree.

A further proof must control the actual difference operator in (8) and the node-dependent defect lines through the full quotient (11). No length-one generic injection, complete terminal injection, full Schur theorem, or RC conclusion is inferred from these identities.
