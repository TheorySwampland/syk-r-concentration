# A direct-summand obstruction to the central-component family

Date: 2026-11-15. Status: the unconditional family obstruction, exact index recurrence, and explicit sufficient dimension threshold below have complete derivations, pending independent review. They rule out the proposed central-component construction as an all-dimensional witness for every odd $q\ge11$. They do not refute generic RC.

The [entry](../ENTRY.md) was reread in full. The proposed family comes from the simplification of [the interior relation model](odd-volume-interior-relation.md) obtained by retaining only its central mixed component. The obstruction below uses a literal direct summand of the original exterior complex, and so does not require predecessor concentration, a chosen contraction, or an assumption about higher transfer terms.

## Family and invariant summand

Fix

$$
q=2h+1,\qquad
V=L\oplus W,\qquad
\dim L=q,\qquad
\dim W=2p+1,
$$

and choose a volume $\nu\in\Lambda^qL$. Consider every coefficient of the form

$$
\boxed{
C=c+A+f\nu,\qquad
c\in\Lambda^qW,\quad
A\in\Lambda^hL\otimes\Lambda^{h+1}W,\quad
f\in\mathbb C.
}
\tag{1}
$$

No genericity or concentration assumption is imposed on $c$.

For every $2\le r\le h-1$, the subspace

$$
\mathcal K_r=
\left(\Lambda^rL\oplus\Lambda^{r+h}L\right)\otimes\Lambda W
\tag{2}
$$

is a direct summand of the full graded complex $(\Lambda V,C\wedge-)$. Indeed $c$ preserves $L$-degree, $A$ increases it by $h$, and $f\nu$ only acts from $L$-degree zero to $q$. The two degrees in (2) form the entire $L$-degree residue $r\bmod h$; no other degree can map to or from them. This remains true for $f=0$.

The corresponding summand differential is the two-row complex

$$
\begin{pmatrix}
(-1)^r c&0\\
A&(-1)^{r+h}c
\end{pmatrix}.
\tag{3}
$$

All incoming boundaries of this summand are already part of (3). Its cohomology embeds as a direct summand of $H_C$.

## Exact residue index

For $0\le j\le h-1$, define the explicit integer

$$
b_j(p)=\sum_{k\in\mathbb Z}(-1)^k
\binom{2p+1}{p-j+kq},
\tag{4}
$$

with out-of-range binomial coefficients zero. This definition uses only dimensions of exterior powers, not any cohomology hypothesis.

Orient the residue-$p$ Euler index so that physical degree $p$ has positive sign. Binomial symmetry gives

$$
\sum_k(-1)^k\binom{2p+1}{p-r-h+kq}
=-b_{h-r}(p).
$$

For example, complementary degree changes its summation variable from $k$ to $1-k$, which supplies the minus sign. Hence the actual summand (2) has signed index

$$
\boxed{
\chi_r(p)=
\binom qr\,b_r(p)
-\binom q{h+r}\,b_{h-r}(p).
}
\tag{5}
$$

The ambient dimension is $N=2p+q+1$, which is even. In residue $p\bmod q$, the unique allowed central degree in RC is $p+q$: its distance from $N/2=p+h+1$ is $h$, whereas that of $p$ is $h+1$. Every residue index is nonzero in even dimension.

Consequently a positive value of (5) is an unconditional obstruction to displayed RC for every coefficient (1). If RC held, the direct summand could have cohomology in this residue only at degree $p+q$, and its signed Euler index would be nonpositive. Therefore

$$
\boxed{\chi_r(p)>0\quad\Longrightarrow\quad
\text{every coefficient in (1) fails RC}.}
\tag{6}
$$

Without a body concentration hypothesis, (6) does not specify which off-center degree carries the forced cohomology.

## Uniform index recurrence

The vector $b(p)=(b_0(p),\ldots,b_{h-1}(p))^{\mathsf T}$ satisfies

$$
b(0)=e_0,\qquad b(p+1)=T_hb(p),
\tag{7}
$$

where $T_h$ is the symmetric tridiagonal matrix with offdiagonal entries one and diagonal entries $(3,2,\ldots,2)$.

One direct derivation starts with

$$
g_p(j)=\sum_k(-1)^k\binom{2p}{p+j+kq}.
$$

Pascal's identity gives $b_j=g_p(j)+g_p(j+1)$, while symmetry and the antiperiod $q$ give $g_p(-j)=g_p(j)$ and $g_p(j+q)=-g_p(j)$. Applying Pascal twice yields (7), with the first row $b_0'=3b_0+b_1$ and last row $b_{h-1}'=b_{h-2}+2b_{h-1}$.

The complete eigenbasis is

$$
\theta_k=\frac{(2k+1)\pi}{q},\qquad
\lambda_k=2+2\cos\theta_k,\qquad
u_k(j)=\frac2{\sqrt q}\cos\bigl((j+\tfrac12)\theta_k\bigr),
\quad0\le k,j<h.
\tag{8}
$$

The interior equation is the cosine addition formula. The last boundary is $\cos((h+\tfrac12)\theta_k)=0$, and the first diagonal entry supplies the reflected boundary. The normalization follows by summing the cosine squares. Thus

$$
b_j(p)=\frac4q\sum_{k=0}^{h-1}
\cos(\theta_k/2)\cos\bigl((j+\tfrac12)\theta_k\bigr)\lambda_k^p.
\tag{9}
$$

All eigenvalues are positive and $\lambda_0>\lambda_1>\cdots>\lambda_{h-1}$. In particular, with $\theta=\pi/q$,

$$
\boxed{
\frac{b_1(p)}{b_{h-1}(p)}
\longrightarrow
\frac{\cos(3\theta/2)}{\sin\theta}
\quad(p\to\infty).
}
\tag{10}
$$

This is a symbolic recurrence and spectral evaluation for the entire dimension family, not an enumeration of physical ranks.

## Positivity for every odd $q\ge11$

Take $r=h-1$ and abbreviate

$$
\alpha=\binom{2h+1}{h-1},\qquad \beta=h(2h+1)=hq.
$$

Equation (5) becomes

$$
\chi_{h-1}(p)=\alpha b_{h-1}(p)-\beta b_1(p).
\tag{11}
$$

For every $h\ge5$,

$$
\frac{2\alpha}{hq^2}\ge\frac{12}{11}>1.
\tag{12}
$$

Indeed at $h=5$ the ratio is $12/11$, and its ratio under $h\mapsto h+1$ is

$$
\frac{2(2h+1)^2}{(h+3)(2h+3)}>1,
$$

because the numerator minus denominator is $6h^2-h-7>0$ for $h\ge2$. This is one symbolic induction, not a physical-parameter certificate.

Also $\sin(\pi/q)\ge2/q$. Therefore

$$
\frac{\cos(3\pi/(2q))}{\sin(\pi/q)}
<\frac q2<\frac\alpha\beta.
$$

Combining with (10) proves $\chi_{h-1}(p)>0$ for every fixed odd $q\ge11$ and all sufficiently large $p$.

An explicit sufficient bound is available:

$$
\boxed{
q\ge11\text{ odd},\qquad
p\ge q+1,\qquad
p>\frac{q^2}{8}\log(7q^2)
\quad\Longrightarrow\quad
\chi_{h-1}(p)>0.
}
\tag{13}
$$

Here $\log$ is the natural logarithm. To verify it, the leading coefficient in (9) for (11) is

$$
\frac4qG,\qquad
G=\cos(\theta/2)
\bigl(\alpha\sin\theta-\beta\cos(3\theta/2)\bigr).
$$

Equation (12) gives $\beta/\alpha\le11/(6q)\le1/6$. Together with $\sin\theta\ge2/q$ and $\cos(\theta/2)\ge1/2$, this yields $G\ge\alpha/(12q)$. The absolute remainder in (9) is bounded by
$4(h-1)(\alpha+\beta)\lambda_1^p/q$, and

$$
\frac{G}{(h-1)(\alpha+\beta)}\ge\frac1{7q^2}.
$$

Finally

$$
\lambda_0-\lambda_1=4\sin(2\theta)\sin\theta
\ge\frac{32}{q^2},
\qquad
\frac{\lambda_1}{\lambda_0}
\le1-\frac8{q^2}\le e^{-8/q^2}.
$$

These inequalities make the leading term strictly larger than the entire remainder under (13).

Equations (6) and (13) prove that the central-component family (1) cannot be an all-$q$, all-$N$ witness construction. The conclusion includes every choice of its body coefficient, central tensor, and scalar volume.

## The explicit bottom class under predecessor concentration

If the body additionally has the first-failure concentration

$$
\operatorname{supp}H_c\subseteq[p-h,p+h+1],
$$

then its nonzero-index dimensions are exactly the $b_j(p)$ in (4). Contracting only the body in the direct summand (2) with $r=h-1$ leaves, in the residue under discussion, the two-term map

$$
\Lambda^{h-1}L\otimes H_c^{p-h+1}
\xrightarrow{\ A\ }
\Lambda^{2h-1}L\otimes H_c^{p+2}.
\tag{14}
$$

It goes from total degree $p$ to $p+q$. There is no incoming or outgoing cohomology in that residue, and no two-step mixed transfer can remain inside these two $L$-degrees. The map is literal induced multiplication by the same $A$.

Thus the stronger located lower bound is

$$
\boxed{
h_C^p\ge
\max\{0,\alpha b_{h-1}(p)-\beta b_1(p)\}.
}
\tag{15}
$$

This source layer has $r=h-1\ge4$. In the interior/resolvent description its $R$ block is zero: the only possible higher mixed transfer has $L$-degree $2h=q-1$ and reaches the top volume from source degree one. Hence the volume correction cannot repair the kernel in (14), in agreement with the literal direct-summand proof.

## Scope

The obstruction settles this proposed family in an unbounded range, while preserving the distinction from the full complex coefficient space. It does not exclude all coefficients with other mixed $L$-degrees, and makes no claim that the same index obstruction holds for $q=5,7,9$ or for dimensions below (13). A viable uniform volume witness must include enough additional mixed components to couple the direct summands (2), or use a different construction.
