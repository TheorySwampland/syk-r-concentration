# Exact response of a highest three-step spin chain

Date: 2026-11-01. Status: the exact response classification below has a complete uniform derivation and awaits independent review. It keeps the free highest correction in the auxiliary chain. For every interior auxiliary index the response dimension is twelve, independently of that correction. Response at most ten occurs only in the top-index-one family or the bottom adjoint endpoint.

The [entry](../ENTRY.md) was reread in full before this continuation. The calculation concerns the actual six coefficients of one spin net and does not replace them by independent quadratic matrices. No finite $(q,N)$ enumeration or numerical rank certificate is used.

## The full auxiliary chain

Let $n=2h\ge8$, $U=\operatorname{Sym}^n\mathbb C^2$, and use the actual alternating net $\Omega_*=xF-yH-zE$. On the affine chart $u_1=u_2=1$, put

$$
\delta=t_2-t_1,\qquad\tau=t_1+t_2,\qquad p=t_1t_2.
\tag{1}
$$

The auxiliary highest vectors in $\Lambda^2U$ are $w_k=\delta^k$, for odd $k=1,3,\ldots,n-1$. A highest three-step tensor has auxiliary coefficient space

$$
K_{k,a}=\langle C,B,A\rangle,
\qquad
C=\delta^k,\quad B=-\tfrac12\tau\delta^k,
\quad A=(\tfrac18\tau^2+a\delta^2)\delta^k.
\tag{2}
$$

Set

$$
b=a+\tfrac18,\qquad J=n-k,\qquad\kappa=k(k-1).
$$

Then $A=b\delta^{k+2}+\tfrac12p\delta^k$. The three vectors in (2) are always independent. For $k\le n-3$, the parameter $a$ is unrestricted. At $k=n-1$, membership in the actual bidegree-$(n,n)$ auxiliary representation forces

$$
a=-\tfrac18,\qquad b=0,
\qquad A=\tfrac12p\delta^{n-1}.
\tag{3}
$$

Indeed the coefficients of $t_1^{n+1}$ and $t_2^{n+1}$ in $A$ are proportional to $b$. The remaining expression in (3) has individual degrees at most $n$. This retains the endpoint constraint rather than treating its highest correction as free.

The literal affine operators are

$$
E_i=\partial_{t_i},\qquad
F_i=nt_i-t_i^2\partial_{t_i},\qquad
H_i=n-2t_i\partial_{t_i}.
\tag{4}
$$

Define

$$
\mathcal R(K)=FFK+FHK+FEK+HHK+HEK+EEK,
\qquad c(K)=\dim\mathcal R(K),
\tag{5}
$$

where mixed symbols denote symmetric sums on the two tensor factors. These are exactly the six quadratic coefficients of $\Lambda^2\Omega_*$, with signs irrelevant to their joint image.

## Exact classification

**Theorem.** For every even $n\ge8$ and every allowed highest three-step chain (2),

$$
\boxed{
c(K_{k,a})=
\begin{cases}
6,&k=1,\ a=-\tfrac18,\\
7,&k=1,\ a\ne-\tfrac18,\\
12,&3\le k\le n-3,\ k\text{ odd},\text{ every }a,\\
10,&k=n-1,\ a=-\tfrac18.
\end{cases}}
\tag{6}
$$

Consequently response at most ten is equivalent to

$$
\boxed{k=1\quad\text{or}\quad k=n-1.}
\tag{7}
$$

In particular there is no exceptional free parameter at an interior index. The apparent central determinant coincidence is ruled out by the physical parity, as shown below.

## Response by auxiliary weight

The three source coefficients have affine polynomial degrees $k,k+1,k+2$. The six operators in (5) change that degree by $-2,-1,0,0,1,2$, respectively. Therefore the response is the direct sum of the following seven homogeneous blocks:

| Polynomial degree | Complete generating output |
| --- | --- |
| $k-2$ | $EEC$ |
| $k-1$ | $HEC,EEB$ |
| $k$ | $HHC,FEC,HEB,EEA$ |
| $k+1$ | $FHC,HHB,FEB,HEA$ |
| $k+2$ | $FFC,FHB,FEA,HHA$ |
| $k+3$ | $FFB,FHA$ |
| $k+4$ | $FFA$ |

For an interior odd index $3\le k\le n-3$, their respective dimensions are

$$
\boxed{1,1,2,2,3,2,1.}
\tag{8}
$$

The proof supplies exact nonvanishing coefficients or minors for every block, all as symbolic functions of $n,k,a$.

### The first four blocks

The first two are nonzero one-dimensional spaces because

$$
EEC=-\kappa\delta^{k-2},
\qquad HEC=2\kappa\tau\delta^{k-2}.
\tag{9}
$$

At degree $k$, use the basis $\delta^k,p\delta^{k-2}$. Two actual columns are

$$
HHC=\begin{pmatrix}n(n-2k)\\-4\kappa\end{pmatrix},
\qquad
HEB=\begin{pmatrix}-(n+\kappa)\\-4\kappa\end{pmatrix}.
\tag{10}
$$

Their determinant is $-4\kappa J(J+1)\ne0$. Every output in this degree lies in the displayed two-dimensional space, so the block dimension is two.

At degree $k+1$, use $\tau\delta^k,p\tau\delta^{k-2}$. The columns

$$
HHB=\begin{pmatrix}-n(n-2k-2)/2\\2\kappa\end{pmatrix},
\qquad
FHC=\begin{pmatrix}nJ\\-2\kappa\end{pmatrix}
\tag{11}
$$

have determinant $-n\kappa(n+2)\ne0$. This proves the next block dimension two, independently of $a$.

### The central block and its parity obstruction

Use the ordered basis

$$
\delta^{k+2},\quad p\delta^k,\quad p^2\delta^{k-2}
\tag{12}
$$

at degree $k+2$, and put $z=n(J-1)$. The complete four output columns are

$$
\begin{aligned}
FFC&=\begin{pmatrix}0\\nJ\\-\kappa\end{pmatrix},\\
FHB&=\begin{pmatrix}-z/2\\-2z+n+\kappa\\4\kappa\end{pmatrix},\\
FEA&=\begin{pmatrix}
(J-1)(\tfrac12-b(k+2))\\
2b(k+2)(k+1)+\tfrac12[n(2-k)+k^2-3k-2]\\
\kappa
\end{pmatrix},\\
HHA&=\begin{pmatrix}
bn(n-2k-4)\\
-4b(k+2)(k+1)+\tfrac12[n(n-2k-4)+4(k+1)]\\
-2\kappa
\end{pmatrix}.
\end{aligned}
\tag{13}
$$

The first two are always independent in the interior range. The determinant using the third column factors exactly as

$$
\det(FFC,FHB,FEA)
=\frac{k(k-1)(k-2n)(k-n-1)(k-n+1)}4
\bigl(4b(k+2)-n-2\bigr).
\tag{14}
$$

Every prefactor is nonzero in the range. Thus a rank drop could only occur at

$$
b=\frac{n+2}{4(k+2)}.
\tag{15}
$$

At precisely that value, the determinant using the fourth column is

$$
\det(FFC,FHB,HHA)
=-\frac{k n(k-1)(n+2)(k-2n-1)}{4(k+2)}\,
\mathcal P(n,k),
\tag{16}
$$

where

$$
\mathcal P(n,k)=2k^2-4kn+4k+n^2-6n
=2J(J-2)-n(n+2).
\tag{17}
$$

Here $n$ is even and $J=n-k$ is odd. Therefore $n(n+2)\equiv0\pmod8$, whereas $2J(J-2)\equiv6\pmod8$. Consequently

$$
\mathcal P(n,k)\equiv6\pmod8,
\tag{18}
$$

so it cannot vanish. Equations (14)–(18) prove that the central block has dimension three for every complex value of $a$. This is an exact parity argument, not a test of a list of parameter pairs.

### The last two blocks

At degree $k+3$, use

$$
\tau\delta^{k+2},\quad p\tau\delta^k,
\quad p^2\tau\delta^{k-2}.
$$

The two outputs are

$$
FFB=\begin{pmatrix}0\\-n(J-1)/2\\\kappa/2\end{pmatrix},
\qquad
FHA=\begin{pmatrix}
bn(J-2)\\
-2b(k+2)(k+1)+(n-2)(J-1)/2\\
-\kappa
\end{pmatrix}.
\tag{19}
$$

If $b\ne0$, their first coordinates prove independence because $J\ge3$. If $b=0$, their last two coordinates have determinant

$$
\frac{\kappa(J-1)(n+2)}4\ne0.
$$

Thus this block always has dimension two.

Finally,

$$
\begin{aligned}
FFA={}&bn(n-k-2)p\delta^{k+2}\\
&+\left[-b(k+2)(k+1)
+\tfrac12(n-1)(n-k-1)\right]p^2\delta^k\\
&-\tfrac12\kappa p^3\delta^{k-2}.
\end{aligned}
\tag{20}
$$

Its last coefficient is nonzero, so the final block has dimension one. Summing (8) proves $c(K)=12$ at every interior index.

## The top index one family

For $k=1$, the first two blocks vanish. The next three blocks have dimensions $1,1,2$: they are respectively $\mathbb C\delta$, $\mathbb C\tau\delta$, and $\langle\delta^3,p\delta\rangle$. The degree-four block has generators

$$
FFB=-\tfrac12n(n-2)p\tau\delta,
$$

$$
FHA=bn(n-3)\tau\delta^3
+\left[-12b+\tfrac12(n-2)^2\right]p\tau\delta.
\tag{21}
$$

Its dimension is two exactly when $b\ne0$, and is one when $b=0$. The final block is always nonzero:

$$
FFA=bn(n-3)p\delta^3
+\left[-6b+\tfrac12(n-1)(n-2)\right]p^2\delta.
\tag{22}
$$

The two coefficients in (22) cannot vanish together. Therefore the total response dimension is six at $b=0$ and seven otherwise, as claimed.

## The bottom adjoint endpoint

At $k=n-1$, condition (3) holds and $K$ is the complete auxiliary irreducible $V_2$. The operator coefficient space is $V_4\oplus V_0$. Consequently its image can only contain types occurring in

$$
(V_4\oplus V_0)\otimes V_2
=V_6\oplus V_4\oplus V_2\oplus V_2.
$$

The actual auxiliary exterior square contains only highest weights congruent to two modulo four, so $V_4$ is absent and $V_2$ occurs only once. Thus $\mathcal R(K)\subseteq V_6\oplus V_2$.

The nonzero vector $EEC=-(n-1)(n-2)w_{n-3}$ supplies the highest line of $V_6$. The two degree-$k$ columns in (10) are independent even at $J=1$, so the weight-two image has dimension at least two. A single $V_6$ contributes only one such line, hence $V_2$ occurs as well. Therefore

$$
\boxed{\mathcal R(K_{n-1,-1/8})=V_6\oplus V_2,
\qquad c(K)=10.}
\tag{23}
$$

This is the full adjoint three-space inside $\mathfrak{so}(\operatorname{Sym}^n\mathbb C^2)$; it is not a common-factor exterior plane.

## Interface to a remaining rank-three raw source

For an actual rank-three source with auxiliary coefficient space $K$, the exact response inclusion gives

$$
c(K)+\sigma\le18.
\tag{24}
$$

Whenever the already established small-shadow exclusion gives $\sigma\ge8$ for the same fixed witness, (24) forces $c(K)\le10$. The complete classification (6) then leaves only

$$
\begin{array}{c|c|c}
\text{auxiliary space}&c(K)&\text{remaining necessary shadow range}\\\hline
k=1,\ a=-1/8&6&8\le\sigma\le12,\\
k=1,\ a\ne-1/8&7&8\le\sigma\le11,\\
k=n-1,\ a=-1/8&10&\sigma=8.
\end{array}
\tag{25}
$$

The generic full-net shadow theorem is not silently transferred to the fixed spin witness. For the current positive-label argument, the necessary fixed-witness exclusions are available in every higher label and every positive $b=2$ depth. The separate $b=2$ depth-zero generic injection and the scalar projection theorem use their own opens and must still be intersected at the generic-net stage.

The two remaining auxiliary endpoints in (25) retain their actual body equations. In particular the equality $\sigma=8$ at the adjoint endpoint does not itself imply exactness, and response twelve at an interior highest chain does not describe an arbitrary three-space for a general net. No generic rank-three elimination, eta injection, or RC conclusion is asserted here.
