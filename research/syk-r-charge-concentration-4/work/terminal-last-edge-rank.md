# Exact mixed rank for the last star edge

Date: 2026-11-15. Status: the complete kernel and rank of the shortest-terminal mixed map at one uniform star specialization are proved below, pending independent review. This gives an actual generic rank lower bound in the full star family. It does not prove injection of that family or of the full compound.

The [entry](../ENTRY.md) was reread in full. Use the actual [diagonal primitive factor and mixed quotient](star-diagonal-primitive-factor.md), [terminal source](chain-terminal-source.md), and [binary Cartan presentation](body-binary-reduction.md). No finite physical parameter instance or numerical rank is used.

## The shortest actual terminal source

Let $M=M_{s,2c}$, $c\ge1$, set $d=s+c-1$, and put

$$
\mathcal B=M_d,\quad \mathcal Z=M_{d+1},\quad
\mathcal W=M_{d+2},\quad
N=\operatorname{Ann}_M(z),\quad p=s+1.
$$

Take distinct nonzero nodes $t_0,\ldots,t_{h-1}$ and $f_i=x+t_i y$. Let $D$ be the lower-bidiagonal matrix with diagonal $f_i$ and subdiagonal $z$, and let $L$ add its final row $ze_{h-1}^{\mathsf T}$. As before, $r$ denotes the additional top auxiliary coordinate, while $Y$ has dimension $h$.

The length-zero terminal first-factor source is $r\otimes u$ with $u\in N_d$. Consequently its complete cross-source space is

$$
\mathcal U_0=Y\otimes N_d,
\qquad \dim\mathcal U_0=hcp.
\tag{1}
$$

Write its coefficients as $u_0,\ldots,u_{h-1}\in N_d$. The first-factor equation holds literally because $zu_i=0$. The top-star contraction of every such source is zero, so its full mixed response is exactly the repaired quotient in the accepted note, with no omitted first-factor term.

## The free binary window used by the proof

Set $T=\mathbb C[x,y]$. Reducing the complete body relation modulo $z$ gives

$$
(x+2\tau y)^{s+1}(u+\tau v)^{2c}.
$$

Thus $M/zM$ is the actual binary Cartan module $\mathcal C_{s,2c}$ over $\mathbb C[x,2y]$. The binary duality and the actual Frobenius pairing identify

$$
N_{s+j}\simeq(\mathcal C_{2c,s})_j.
\tag{2}
$$

The first relation in $\mathcal C_{2c,s}$ has degree $2c+1$. Hence all three degrees needed here are free, including $c=1$:

$$
\boxed{
N_d\simeq T_{c-1}\otimes P,\qquad
N_{d+1}\simeq T_c\otimes P,\qquad
N_{d+2}\simeq T_{c+1}\otimes P,
\qquad \dim P=p.
}
\tag{3}
$$

Under these identifications $x,y$ act by literal polynomial multiplication. Polynomial divisibility below is applied only inside this proved free window.

## Last-edge specialization and full repair

Specialize the top star to

$$
a=e_{h-1},\qquad \Xi=e_{h-1}r^{\mathsf T}-r e_{h-1}^{\mathsf T}.
\tag{4}
$$

This is a uniform specialization of the actual coefficient family, not an assertion that all its maximal Pfaffians remain basepoint-free. Put $\ell=h-1$. Since $zu_j=0$, we have $(Du)_j=f_j u_j$. The unrepaired top response is

$$
T=y\,e_\ell\wedge Du,
\qquad
T_{i\ell}=-y f_i u_i\ (i<\ell),
\qquad T_{ij}=0\ (j<\ell).
\tag{5}
$$

Its root component is already zero: the possible term $yz e_\ell u_\ell$ vanishes. Let $w=(\Lambda^2D)^{-1}T$ be the unique actual quadratic repair. The triangular inverse implies

$$
w_{ij}=0\quad(j<\ell).
\tag{6}
$$

Indeed every pair with second index below $\ell$ has zero right side and only previously determined such pairs in its triangular equation; its diagonal body map $f_if_j$ is invertible. Write $w_i=w_{i\ell}$ for $i<\ell$ and $w_{-1}=0$. The remaining exact equations are

$$
\boxed{
f_\ell v_i=-y f_i u_i,
\qquad v_i=f_iw_i+zw_{i-1}\in\mathcal Z,
\quad0\le i<\ell.
}
\tag{7}
$$

The complete root response, including the last row, has components

$$
\boxed{
zv_0,\ldots,zv_{\ell-1},\ z^2w_{\ell-1}.
}
\tag{8}
$$

Equations (7)–(8) retain the unrestricted repair: no $z$-annihilation of $w_i$ has been assumed.

## Exact kernel and rank

If the full response (8) vanishes, each $v_i$ belongs to $N_{d+1}$. We can therefore apply (3) to the actual equality (7). Since $f_i,f_\ell$ are distinct linear forms and $y$ is coprime to $f_\ell$, it follows that

$$
\boxed{f_\ell\mid u_i\quad(0\le i<\ell).}
\tag{9}
$$

Conversely, if (9) holds, write $u_i=f_\ell b_i$, with $b_i\in T_{c-2}\otimes P$; at $c=1$ this means $u_i=0$. The explicit repair

$$
\boxed{w_i=-yb_i\in N_d}
\tag{10}
$$

solves (7) and makes every row in (8) vanish, including the last one. By uniqueness of the full quadratic inverse, (10) is the actual repair. The coefficient $u_\ell$ is arbitrary because it produces no response in (5) or in the root row.

Thus the entire restricted mixed kernel at (4) is

$$
\boxed{
\ker(\mathcal M_{e_\ell}|_{\mathcal U_0})
=\left(\bigoplus_{i<\ell}f_\ell T_{c-2}\otimes P\right)
\oplus(T_{c-1}\otimes P).
}
\tag{11}
$$

Its dimension is $(h-1)(c-1)p+cp$, and therefore

$$
\boxed{
\operatorname{rank}(\mathcal M_{e_{h-1}}|_{\mathcal U_0})
=(h-1)(s+1).
}
\tag{12}
$$

For $h=1$, the pair-repair spaces are zero and the formula says rank zero, with all of $N_d$ retained. No empty final-row expression is needed in that case.

This is an exact rank of the actual full mixed quotient, not the rank of a diagonal body block or a response before repair. The output rank can equivalently be viewed as one binary evaluation quotient $T_{c-1}/f_\ell T_{c-2}$, tensored with $P$, for each of the $h-1$ nonlast source slots. No independent choice of body matrix entries is used.

## Generic consequence and retained limitation

For fixed distinct nonzero nodes, the full $r=0$ mixed operator depends linearly on the actual star vector $a$; the even inverse is independent of $a$. The nonzero minor supplied by (12) therefore gives a nonempty open set of star coefficients on which

$$
\boxed{\operatorname{rank}(\mathcal M_a|_{\mathcal U_0})\ge(h-1)(s+1).}
\tag{13}
$$

This open intersects the locus where every star coefficient is nonzero, so the rank bound applies to the repaired constant-rank family. Tensoring restores the full physical symplectic multiplicity.

The proof forces the repair into $N_d$ only after using the particular last-edge shape and the complete root equations. It does not justify doing so for a general star. Other edges can couple to the unrestricted repair, and source vectors may move with $a$. Consequently (13) is a lower bound, not an interpolation proof of full $hcp$ rank or of compound injection.
