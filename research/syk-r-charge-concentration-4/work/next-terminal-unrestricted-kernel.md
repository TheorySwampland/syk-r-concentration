# The complete two-layer terminal kernel and its deformation

Date: 2026-11-15. Status: the exact unrestricted old kernel, complete support reduction, and generic injection of the full length-zero-plus-one mixed source below have uniform derivations, pending independent review. The theorem uses the actual shifted-product hypothesis stated below. Longer terminal sources and the full star Schur operator remain open.

The [entry](../ENTRY.md) was reread in full. The [head-gluing argument](next-terminal-head-gluing.md), [canonical linear-preimage quotient](null-power-linear-preimage.md), [shifted-row theorem](second-relation-cyclic-rank.md), [square-null kernel classification](next-terminal-tail-residual.md), and [primitive injection](primitive-null-lift-injection.md) are accepted inputs. The present argument retains every leading mixture and unrestricted repair; it does not review the closed component calculations. No finite physical rank or parameter enumeration is used.

## Actual hypothesis and full old equation

Let $M=M_{s,2c}$, $c\ge2$, $m=s+c$, $d=m-1$, and $h\ge c+1$. Set
\[
l=h-1,\qquad b=h-c-1,\qquad
J=\{b,\ldots,l\},\qquad I=J\setminus\{l\},
\]
\[
f_i=x+t_i y,\qquad F=\prod_{i\in I}f_i,\qquad G=f_lF.
\]
All nodes are distinct and nonzero. Assume the actual shifted-product map
\[
\boxed{
F:(N_1)_{m+2}\longrightarrow(N_1)_{s+2c+2}
\text{ is injective},\qquad N_r=\operatorname{Ann}_M(z^r).
}
\tag{1}
\]
A nonempty node open satisfying (1) is proved when
\[
\boxed{
c\ge3,\quad(c-2)s\ge3c+4,\quad
(c,s)\notin\{(4,8),(6,6)\},\quad
\text{not }(s=4,\ c\ge12).
}
\tag{2}
\]
The exceptions in (2) concern the available cyclic witness. No generic failure is asserted there.

Take an old star $a$ with $a_i=0$ for $i<b$ and $a_i\ne0$ for $i\in J$. The full source of terminal lengths zero and one is represented by arbitrary
\[
q_i\in(N_2)_{d-1},\qquad \rho_i\in(N_1)_d,\qquad
\beta_i=zq_i,\qquad u_i=\rho_i-f_lq_i.
\]
The actual source has first-factor coordinates $\beta_i$ at $e_l$ and $u_i$ at $e_h$, and $zu=-f_l\beta$. The usual simultaneous change $q_i\mapsto q_i+\theta_i$, $\rho_i\mapsto\rho_i+f_l\theta_i$ for $\theta_i\in(N_1)_{d-1}$ is retained.

A source lies in the complete mixed kernel exactly when its unrestricted skew repair $W\in\Lambda^2Y\otimes M_d$ satisfies
\[
\boxed{
DWD^{\mathsf T}=ya\wedge Du,\qquad
-z(DW)_{*,l}=ya f_l\beta_l-ya_lD\beta.
}
\tag{3}
\]
The top square compound is invertible, so this repair is unique. No condition $W\in N_2$ is imposed.

## Exact elimination of every external source and repair

Equation (3) has zero top right side for $i,j<b$. Triangular inversion therefore gives $W_{ij}=0$ on that initial square. We now eliminate its external rows successively, rather than discard a homogeneous kernel.

Suppose every earlier external source coefficient and repair row is zero, and put $\mathsf P=DW$. On row $i<b$, the initial entry $\mathsf P_{i,b-1}$ is zero. Applying $z^2$ to the top equation and $z$ to the full root equation gives the homogeneous shifted row of length $c+1$ for $z^2\mathsf P_{ij}$, $j\in J$, with both zero boundaries. Hypothesis (1) kills that entire row. Thus $\mathsf P_{ij}\in(N_2)_m$.

Since the previous repair row vanishes, $f_iW_{ij}=\mathsf P_{ij}$. Applying $z$ to the actual inhomogeneous top equation gives
\[
f_jz\mathsf P_{ij}=a_jy f_if_l\beta_i\qquad(j\in J).
\tag{4}
\]
In the canonical node quotient
\[
\frac{\{w\in M_d:f_iw\in(N_2)_m\}}{(N_2)_d}
\simeq B_{m+1}/f_iB_m,\qquad [w]\mapsto[zf_iw],
\quad B=N_1\cap zM,
\]
multiplication by the distinct form $f_j$ is invertible between the displayed free degrees. Equation (4) therefore forces $W_{ij}\in(N_2)_d$.

Cancel $f_i$ in the actual free $N_2$ window. The row equation becomes
\[
f_jW_{ij}+zW_{i,j-1}=-ya_ju_i.
\tag{5}
\]
Modulo $N_1$, all $c+1$ active node factors divide $u_i$, while its generator coefficients have degree at most $c$. Hence $u_i\in N_1$. Repeating (5) in the free $N_1$ module gives $u_i=0$ and then $\beta_i=0$. The row repair also vanishes. The lift redundancy can set $q_i=\rho_i=0$.

This proves the exact support statement
\[
\boxed{
u_i=\beta_i=0\quad(i<b),\qquad
W_{ij}=0\quad\text{if either }i<b\text{ or }j<b.
}
\tag{6}
\]
If $b=0$, (6) simply imposes no external condition. The proof is the inhomogeneous head argument with no new-edge term; all old sources and repairs were allowed throughout.

Consequently the unrestricted kernel is exactly the kernel of the active $(c+1)$-column corner, with the same body module and the same active node and star parameters. This is a literal source-and-repair isomorphism, not an abstract dimension bound or a replacement of the auxiliary size in the physical problem.

## Every active repair is square-null

Set
\[
Z=z^2W,\qquad A=DZ.
\]
All entries of $Z$ have actual body degree $m+1$, and all entries of $A$ have degree $m+2$. Since the top right side of (3) is killed by $z^2$ and its root right side is killed by $z$,
\[
\boxed{AD^{\mathsf T}=0,\qquad A_{*,l}=0.}
\tag{7}
\]
By (6), every column of $Z$ before $b$ is zero, hence every column of $A$ before $b$ is zero. Therefore, for **every** active row $i$, equation (7) is the same full shifted row
\[
f_jA_{ij}+zA_{i,j-1}=0\quad(j\in J),\qquad
A_{i,b-1}=A_{i,l}=0.
\tag{8}
\]
Its length is exactly $c+1$, independently of $i$. Applying (1) to (8) kills every row:
\[
DZ=0.
\tag{9}
\]

Now use the actual skewness of $Z$. Proceed through entries $Z_{ij}$ with $i<j$ in row order. Earlier rows and earlier entries of the same row are already zero. The $(i,j)$ equation of $DZ=0$ gives $f_iZ_{ij}=0$. The $(j,i)$ equation, using skewness and the previous entry, gives $f_jZ_{ij}=0$. These two forms are independent. Since
\[
\deg Z_{ij}=m+1=s+c+1<s+2c\qquad(c\ge2),
\]
the actual two-plane annihilator theorem forces $Z_{ij}=0$. Thus
\[
\boxed{z^2W=0,\qquad W\in\Lambda^2Y\otimes(N_2)_d.}
\tag{10}
\]

The support reduction is essential in this step. Without (6), a lower row need not have the left zero boundary at $b-1$, and the known homogeneous leakage counterspaces remain possible. The actual source equations were used to establish that support before applying (8).

## The complete old kernel is the explicit residual

By (10), the saved square-null classification now applies to every unrestricted solution. Therefore the complete old kernel has dimension exactly
\[
\boxed{\dim\ker\mathcal M_a^{\le1}=cs.}
\tag{11}
\]
Explicitly, choose arbitrary $Q_i\in Q'$ for $i\in I$, where $\dim Q'=s$, and put $Q_i=0$ elsewhere. Then
\[
q_i=(F/f_i)Q_i\quad(i\in I),\qquad q_i=0\quad(i\notin I),
\]
\[
u=-G D^{-1}Q,\qquad \rho=u+f_lq,\qquad
W=-yG(D^{-1}a)\wedge(D^{-1}Q).
\tag{12}
\]
The rational notation in (12) is the established polynomial expression in the actual square-null free cover; its adjacent repeated denominators cancel by skewness. It retains the complete root equation. These sources are independent, and (10) proves that they exhaust the unrestricted kernel.

In particular, the full two-layer source has dimension $h[2c(s+1)-1]$, so the exact old mixed rank is
\[
\boxed{\operatorname{rank}\mathcal M_a^{\le1}
=h[2c(s+1)-1]-cs.}
\tag{13}
\]
No coefficient-rank or leading-support restriction remains inside this two-layer source.

## One more edge gives generic full two-layer injection

Assume now $h\ge c+2$, so that the preceding edge $e_{b-1}$ exists. The [full head-gluing normal](next-terminal-head-gluing.md), together with [the actual primitive injection](primitive-null-lift-injection.md), proves that the corrected first normal along
\[
a(\epsilon)=a+\epsilon e_{b-1}
\]
is injective on the entire family (12), modulo the full old image and with arbitrary old two-layer source corrections and unrestricted repair.

By (11), that family is now the **whole** old kernel. Therefore the actual linear family has generic full column rank:
\[
\boxed{
\mathcal M_{a(\epsilon)}^{\le1}\text{ is injective for generic }\epsilon,
\qquad
\operatorname{rank}=h[2c(s+1)-1].
}
\tag{14}
\]
The witnessing maximal minor is also nonzero in the unrestricted star coefficient space. Its open meets the locus where every star coefficient is nonzero, so (14) supplies a genuine member of the repaired constant-rank family. For each fixed admissible body channel and nodes satisfying (1), it proves generic injection on all canonical terminal sources of lengths zero and one, including arbitrary mixtures of those two lengths.

In particular, on this same open the [next-layer quotient map](next-terminal-repair.md) (11) is injective and has rank $h[c(s+1)-1]$. If a new-layer class mapped into the complete old shortest-terminal image, subtracting the corresponding old source would give a kernel vector of (14); injectivity makes that class zero. This keeps the full old image and the exact lift redundancy in the quotient conclusion.

The same node-product open is nonempty in the range (2). Tensoring restores every physical symplectic multiplicity. The assertion does not claim that the full first-factor kernel consists of these two terminal lengths, and it does not remove the other star component or any additional Gram radical.

For $h=c+1$, there is no extra edge; (11) remains the exact kernel of the full active star in this coefficient family. Its survival is not a generic full-net counterexample. The all-$q$, all-$N$ RC proposition and the remaining higher-source problem are unchanged.
