# Exact mixed rank for a terminal star of size at most the body label

Date: 2026-11-15. Status: the complete shortest-terminal mixed kernel for a consecutive terminal star of size $k\le c$ is proved below, pending independent review. In particular the generic shortest-terminal mixed nullity is at most $c(s+1)$. The final residual source and the longer terminal source are not eliminated.

The [entry](../ENTRY.md) was reread in full. The [mixed quotient](star-diagonal-primitive-factor.md), [last-edge theorem](terminal-last-edge-rank.md), [actual null-annihilator window](null-annihilator-mixed-repair.md), and [complete CI branching](body-cross-kernel.md) are the starting points. All source repairs are retained. No finite physical rank or parameter enumeration is used.

## Setting and statement

Write $M=M_{s,2c}$, $c\ge1$, $m=s+c$, $d=m-1$, $N=\operatorname{Ann}_M(z)$, and $p=s+1$. Use distinct nonzero nodes $t_i$, the forms $f_i=x+t_i y$, and the lower-bidiagonal $h\times h$ matrix $D$ with subdiagonal $z$.

The actual null-annihilator model identifies

$$
N_{s+j}=T_j\otimes P\quad(0\le j\le2c),
\qquad T=\mathbb C[x,y],\quad\dim P=p.
\tag{1}
$$

These are the free pieces of $\mathcal C_{2c,s}$, with the literal $x,y$ action. The first relation occurs in degree $2c+1$.

Let $1\le k\le\min(c,h)$, set $b=h-k$, and choose the actual top-star coefficients so that

$$
a_i=0\ (i<b),\qquad a_i\ne0\ (b\le i<h).
$$

Put $F=\prod_{j=b}^{h-1}f_j$. On the length-zero terminal source

$$
\mathcal U_0=Y\otimes N_d,
\qquad u=(u_0,\ldots,u_{h-1}),
$$

the complete mixed response has the exact kernel

$$
\boxed{
u_i\in F T_{c-k-1}\otimes P\quad(i<b),
\qquad
u_i\in (F/f_i)T_{c-k}\otimes P\quad(i\ge b).
}
\tag{2}
$$

A negative polynomial degree means the zero space. Therefore

$$
\boxed{
\dim\ker(\mathcal M_a|_{\mathcal U_0})
=[h(c-k)+k](s+1),\qquad
\operatorname{rank}(\mathcal M_a|_{\mathcal U_0})
=k(h-1)(s+1).
}
\tag{3}
$$

The proof uses the whole root equation to show that the unique unrestricted repair actually lies in $N_d$ at this star specialization. That fact is a conclusion, not an imposed restriction.

## A linear multiplier detects the first leakage

For every $f=x+ty$ with $t\ne0$,

$$
\boxed{
w\in M_d,\quad fw\in N_m
\quad\Longrightarrow\quad w\in N_d.
}
\tag{4}
$$

To prove it, write $f=x'+\beta z$, where $x'$ is the second null form in the secant plane $\langle f,z\rangle$ and $\beta\ne0$. The actual CI branching for the two independent null forms $x',z$ decomposes $M$ into $R_{A,B}=\mathbb C[x',z]/(x'^{A+1},z^{B+1})$, with all midpoints aligned with $M_m$.

Multiplication by $x'+\beta z$ has a middle-to-next kernel only on balanced components $A=B$. Indeed, the diagonal Lefschetz representation in $\operatorname{Sym}^A\otimes\operatorname{Sym}^B$ contains spin zero exactly when $A=B$, once. On $R_{A,A}$ its middle primitive is

$$
\sum_{j=0}^{A}(-\beta^{-1})^j x'^jz^{A-j},
$$

up to a nonzero scalar. Its $x'^A$ coefficient is nonzero, so it does not lie in $zR_{A,A}$. Distinct CI summands cannot cancel that component. Consequently

$$
\ker(f:M_m\to M_{m+1})\cap zM_{m-1}=0.
$$

If $fw\in N_m$, then $fzw=zfw=0$, so $zw$ belongs to that zero intersection. This proves (4). The argument applies to the actual secant position and every complete multiplicity; it is not a claim about arbitrary independently normalized quadratic inverses.

## A bounded middle chain has no remaining leakage

We need the following elementary consequence of (1). Suppose $L\le c$ and vectors $R_q,\ldots,R_{h-1}\in M_{m+1}$, with $L=h-q$, satisfy

$$
f_jR_j+zR_{j-1}=0\quad(q\le j<h),
\qquad R_{q-1}=0,
\qquad R_{h-1}=0.
\tag{5}
$$

Then all $R_j$ vanish. From the left boundary,

$$
\left(\prod_{\ell=q}^{j}f_\ell\right)R_j=0.
$$

From the right boundary, $z^{h-1-j}R_j=0$ for $j<h-1$. Thus $z^{h-2-j}R_j$ lies in $N$, at binary degree $c+h-1-j$. Multiplying by the left product reaches degree $c+h-q=c+L\le2c$. Both pieces are inside the free window (1), where a nonzero polynomial acts injectively. Hence $z^{h-2-j}R_j=0$. Repeating with one fewer $z$ at a time gives $R_j=0$. The last vector was zero by hypothesis.

This argument retains each actual $f_j$ and only uses the stated bound $L\le c$.

## The unrestricted repair becomes null-annihilated

Regard the unique repair as a skew auxiliary matrix $W=(W_{ij})$ with entries in $M_d$. Set

$$
P=DW,\qquad
P_{ij}=f_iW_{ij}+zW_{i-1,j},
$$

where an index $-1$ means zero. The full top and root equations for vanishing of the mixed response are

$$
\boxed{
f_jP_{ij}+zP_{i,j-1}
=y(a_if_ju_j-a_jf_iu_i),
\qquad zP_{i,h-1}=0.
}
\tag{6}
$$

These are exactly $DWD^{\mathsf T}=y(a(Du)^{\mathsf T}-(Du)a^{\mathsf T})$ and the complete root equation. Here $Du$ has entries $f_iu_i$ because $zu_i=0$. The last root row is included in (6) at $i=h-1$.

The top right side is in $N_{m+1}$. Triangular invertibility of the top compound first gives $W_{ij}=0$ when $i,j<b$.

Proceed through the rows $i=0,\ldots,h-2$. Suppose every earlier row of $W$ is in $N_d$, including its entries recovered by skewness. If $i<b$, set $q=b$; if $i\ge b$, set $q=i+1$. In either case $zP_{i,q-1}=0$, and all earlier entries have the same property. Apply $z$ to (6), putting $R_j=zP_{ij}$. Its right side vanishes, while the full root row gives $R_{h-1}=0$. Thus (5) applies, with length $h-q\le k\le c$. We conclude

$$
P_{ij}\in N_m\quad\text{for all }j.
$$

For $j>i$, the earlier row has $zW_{i-1,j}=0$, so $f_iW_{ij}=P_{ij}\in N_m$. The single-multiplier lemma (4) forces $W_{ij}\in N_d$. This completes the row induction. The diagonal entries of $W$ are zero, so every repair entry lies in $N_d$.

## Divisibility and converse

With $W\in N_d$, every term containing $zW$ disappears. The actual full equations reduce, inside the free range, to

$$
f_if_jW_{ij}=y(a_if_ju_j-a_jf_iu_i).
\tag{7}
$$

Since the nodes are distinct and nonzero, the forms $f_i,f_j,y$ are pairwise coprime for $i\ne j$. Reducing (7) modulo $f_j$ shows that $f_j\mid u_i$ whenever $a_j\ne0$ and $j\ne i$. This is exactly (2).

Conversely, under (2) the literal repair

$$
\boxed{W_{ij}=y\left(a_i\frac{u_j}{f_i}-a_j\frac{u_i}{f_j}\right)\in N_d}
\tag{8}
$$

is well-defined, omitting a term whose coefficient $a_i$ or $a_j$ is zero. It is skew, solves (7), and makes every root equation vanish. Its uniqueness follows from the accepted full quadratic inverse. This proves (2)–(3) for the unrestricted repaired map.

## Generic rank and the final residual source

For $h\ge c$, take $k=c$. The actual mixed rank at this specialization is $c(h-1)(s+1)$, so nonvanishing of a witnessing minor gives, for a generic full star at the same fixed distinct nonzero nodes,

$$
\boxed{
\operatorname{rank}(\mathcal M_a|_{\mathcal U_0})\ge c(h-1)(s+1),
\qquad
\dim\ker(\mathcal M_a|_{\mathcal U_0})\le c(s+1).
}
\tag{9}
$$

The nonempty rank open intersects the locus where every star coefficient is nonzero. At the $k=c$ specialization, the residual source is explicit: all external coefficients vanish, while

$$
u_i=(F/f_i)R_i\quad(i\ge h-c),\qquad R_i\in P.
\tag{10}
$$

Adding one more star edge exceeds the length bound in (5). The corresponding highest binary degree is $2c+1$, exactly the first actual relation of $\mathcal C_{2c,s}$. Thus the argument deliberately stops before that relation. Nonzero first normals on the residual space (10), modulo the full old image and with moving source repair, are not asserted.

The rank growth in (3) is an exact statement for each nonzero tail specialization. It is not by itself a statement that every growth step occurs in first order. The longer terminal source, the rest of $Y\otimes K_z$, and the full compound remain separate obligations.
