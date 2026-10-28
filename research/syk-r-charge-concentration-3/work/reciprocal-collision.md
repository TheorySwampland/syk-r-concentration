# The reciprocal collision family by retained representation

Date: 2026-10-28. Status: the representation count and explicit kernel below are proved; independent review remains pending. This note studies the actual reciprocal C-splitting family from [the mixed collision calculation](mixed-collision.md). It does not assert a full-rank member of that slice, which retains an equal-weight D cluster.

The new results are an exact free polynomial kernel on the highest D type, an explicit rank-capacity bound on every retained D type, and a restriction of all possible new C-splitting gains to the intermediate types. The moving kernel on the top type has no nonzero constant common vector. This gives an exact illustration of the distinction between joint detection and the rank of one actual coefficient.

## Actual reciprocal family

Let $q\ge2$ be the auxiliary Boolean parameter and put

$$
T=T_{3q}=\mathbb C[z_1,\ldots,z_{3q}]/(z_i^2),\qquad
|C|=q,\quad |D|=2q,\quad X=L_C,\quad Y=L_D,\quad L=X+Y.
$$

The $f_i$ are linear deletion operators, $f=\sum_i f_i$, and $P_j=\ker f|_{T_j}$. The normalization and actual coefficient identity are those proved in the linked mixed-collision note. Keep the D weights equal to $d=-2/(q+2)$, put $b_i=a_i-d$ for the C weights, and assume $b_i\ne0$. Then

$$
K=\prod_{i\in C}b_i,\qquad t_i=b_i^{-1},\qquad
G=KG_0,
$$

$$
G_0=g_0\sum_{r=0}^{q}(-1)^r\binom{q+r}{r}X^rY^{q-r},
\qquad g_0=\frac{(-1)^q q!}{(q+2)_q},
$$

$$
H=KG_0\ell_t,\qquad
\ell_t=Z_t+a(t)Y,\quad
Z_t=\sum_{i\in C}t_i z_i,\quad
a(t)=\frac{q+2+\sum_i t_i}{2(q+1)}.
\tag{1}
$$

After dividing all four target rows by $K$, the exact augmented map has fixed $G_0$ and $H_t=G_0\ell_t$:

$$
\mathfrak A_t(\phi,\beta)
=\left(H_t\phi,
-\frac{H_tf\phi+(fH_t)\phi}{2},
\frac{H_tf^2\phi+(fH_t)(f\phi)+(f^2H_t)\phi}{4}-G_0\beta,
H_t\beta\right),
\tag{2}
$$

$$
\phi\in E=\ker f^3|_{T_{q+1}}
=P_{q+1}\oplus LP_q\oplus L^2P_{q-1},\qquad \beta\in P_q.
$$

All coefficients of (2) are affine linear in $t$. The base point $t_i=1$ has $\ell_t=L$ and $H_t=LG_0$. The slice remains $S_D$-equivariant for arbitrary C weights. The generic rank of (2) equals the generic rank of the original normalized family on $\prod_i t_i\ne0$.

## Exact highest D kernel

Fix $\eta\in P_q(T_D)$. Its D raising capacity is zero, so $Y\eta=0$. On the entire isotypic component with this D type, the even and odd sources have the form

$$
\phi=u\eta,\qquad u=\sum_{i\in C}u_i z_i,\qquad
\beta=b\eta.
\tag{3}
$$

There is only one possible target coordinate, in the third row of (2). The first, second, and fourth rows vanish by C/D degree capacity. The third row has the following exact value:

$$
\boxed{
\bigl(\mathfrak A_t(u\eta,b\eta)\bigr)_3
=A_q\left(\frac{(q+2)\sum_i u_i-2\sum_i t_i u_i}{4}-b\right)z_C\eta,
}
\tag{4}
$$

where $z_C=\prod_{i\in C}z_i$ and

$$
A_q=g_0(-1)^q\frac{(2q)!}{q!}\ne0.
$$

To derive (4), the coefficient of $Y^r z_{C\setminus I}$ in $G_0$, for $|I|=r$, is

$$
A_q\frac{(-1)^r}{(2q)^{\underline r}}.
\tag{5}
$$

Write $T_t=\sum_i t_i$. The only needed coefficients of $H_t$ are

$$
[Yz_C]H_t=A_q\left(a(t)-\frac{T_t}{2q}\right),
$$

$$
[Y^2z_{C\setminus\{i\}}]H_t
=A_q\left(-\frac{a(t)}{2q}
+\frac{T_t-t_i}{(2q)(2q-1)}\right).
\tag{6}
$$

Lowering these actual coefficients before multiplying by $\eta$ gives

$$
[(fH_t)]_{D=0}=A_q(2qa(t)-T_t)z_C,
$$

$$
[(f^2H_t)]_{D=0}
=2A_q\sum_i(a(t)-t_i)z_{C\setminus\{i\}}.
\tag{7}
$$

The second identity retains both $f_D^2$ on the $Y^2$ coefficient and $2f_Cf_D$ on the $Y$ coefficient. Since $f(u\eta)=(\sum_i u_i)\eta$ and $f^2(u\eta)=0$, substitution into (2), followed by $2(q+1)a(t)-T_t=q+2$, proves (4).

Let $R=\mathbb C[t_1,\ldots,t_q]$. Equation (4) shows that the complete polynomial kernel on this isotypic component is the free module

$$
\boxed{
\ker\mathfrak A_t\big|_{\text{D type }q}
=\bigoplus_{i\in C}
R\left(z_i,\frac{q+2-2t_i}{4}\right)\otimes P_q(T_D).
}
\tag{8}
$$

Here the two entries indicate the even factor $u$ and the odd scalar $b$. Its rank is $q\mu_{2q}(q)$, where $\mu_m(j)=\binom mj-\binom m{j-1}$ in the primitive range. The target map is surjective for every $t$, because its $b$ coefficient is the nonzero constant $-A_q$.

No nonzero vector in (8) is independent of $t$: a constant solution of (4) would have every $u_i=0$, and then $b=0$. Thus the least total polynomial degree of a nonzero kernel vector is exactly one. This statement concerns the affine polynomial family (2); it does not claim a splitting type after projective homogenization.

## Capacity of an arbitrary retained D type

For $0\le j\le q$, put

$$
h=q-j.
$$

The D isotypic component is $P_j(T_D)$ tensored with a string of capacity $2h$. Its multiplicity space can therefore be written

$$
\mathcal V_h=T_q(C)\otimes\mathbb C[Y]/(Y^{2h+1}),
\qquad f_DY^r=r(2h-r+1)Y^{r-1}.
$$

Let $t_h(r)=\dim(\mathcal V_h)_r$, with zero outside the grading range. The degree in $\mathcal V_h$ of the even source is $h+1$, and that of the odd source is $h$. The source multiplicity is

$$
e_h=t_h(h+1)-t_h(h-2)+t_h(h)-t_h(h-1).
\tag{9}
$$

The lowering powers have the stated ranks because $q\ge2$ puts these source degrees at or below the middle of $\mathcal V_h$. Frobenius symmetry gives target multiplicity

$$
f_h=t_h(h-2)+2t_h(h-1)+t_h(h).
\tag{10}
$$

Thus every member of the reciprocal family has source-minus-target multiplicity

$$
\delta_h=e_h-f_h=t_h(h+1)-3t_h(h-1)-2t_h(h-2).
\tag{11}
$$

For $h=0$, the D string has capacity zero and $\delta_0=q$, recovering (8). For $h\ge1$, the relevant degrees are at most $h+1\le2h$, so

$$
t_h(r)=\sum_{a=0}^{r}\binom qa
\qquad(r\le h+1),
$$

with the ordinary zero convention for $a>q$. The factorization

$$
1-3z^2-2z^3=(1-2z)(1+z)^2
$$

then simplifies (11) to

$$
\boxed{
\delta_h=\binom{q+2}{h+1}-\sum_{a=0}^{h}\binom{q+2}{a}
\qquad(1\le h\le q),\qquad \delta_0=q.
}
\tag{12}
$$

In particular, the full square obeys the uniform representation bound

$$
\boxed{
\operatorname{corank}\mathfrak A_t
\ge\mathcal L_q:={\sum}_{h=0}^{q}
\mu_{2q}(q-h)\max(\delta_h,0).
}
\tag{13}
$$

This counts all source-surplus D types, rather than only the highest type. It is the smallest corank permitted by $S_D$ equivariance and these multiplicities. It is not asserted to be the actual generic corank: simultaneous maximal rank of all the blocks remains an additional requirement.

The positive $\delta_h$ occur in an initial interval. Indeed, for $n=q+2$ the ratio

$$
\frac{\binom n{h+1}}{\sum_{a=0}^{h}\binom na}
$$

strictly decreases with $h$. To see this, compare the reciprocals after shifting every summation index up by one. Log-concavity of the binomial sequence gives

$$
\frac{\binom n{a+1}}{\binom n{h+2}}
\ge\frac{\binom na}{\binom n{h+1}}
\qquad(0\le a\le h),
$$

and the new $a=0$ term is positive. Hence (12) changes sign at most once. No asymptotic threshold or rank conclusion is inferred from that count alone.

## Where C splitting can change rank

At $t_i=1$, the inherited exact three-cluster kernel decomposition gives D-type kernel multiplicities

$$
k_0=q,
$$

$$
k_h=\mu_q(h)\bigl(1+\mathbf1_{2h\le q-1}\bigr)+\mu_q(h+1)
\quad(1\le h\le\lfloor q/2\rfloor),
$$

$$
k_h=0\quad(h>\lfloor q/2\rfloor).
\tag{14}
$$

The three terms are the middle, one-step highest, and bare highest source, respectively. Here every $\mu_q$ outside its primitive range is zero. This is the isotypic refinement of the established $\mathcal K_q=M_q+Y_q+Z_q$ formula; it uses the same source lifts and no new matrix evaluation.

At $h=1$, (14) equals

$$
k_1=\binom q2+q-2=\delta_1
$$

for every $q\ge2$, including the missing boundary summands under the primitive convention. This block is therefore already surjective at the base, and remains surjective on a nonempty open. Equation (8) makes the $h=0$ block surjective everywhere. All $h>\lfloor q/2\rfloor$ blocks are already injective at the base and remain so generically.

Consequently all possible new rank gain from C splitting lies in the explicitly bounded interval

$$
\boxed{2\le h\le\lfloor q/2\rfloor.}
\tag{15}
$$

The gain on each such block is at most $k_h-\max(\delta_h,0)$. Summing with its D multiplicity gives the exact representation-based ceiling $\mathcal K_q-\mathcal L_q$ for a further C-splitting gain from this base. The actual mixed family can escape this ceiling by splitting D as well.

For even $q=2s$, the last intermediate type $h=s$ has base source kernel exactly $P_s(T_C)$. The mixed-collision calculation's corrected C-square term has rank $\mu_{2s}(s)-1$ there, before its separate D restriction. The remaining one-dimensional weighted-lowering kernel is a concrete candidate for further transport analysis; this note does not prove that it lifts to an exact reciprocal-family kernel or that a later normal detects it.

## A constant Casimir test for transport

The affine linearity gives an algebraic test for a possible permutation-connection interpretation. Let $S$ and $T'$ denote any retained source and target multiplicity spaces of (2), and write

$$
A(t)=A_0+\sum_{i=1}^{q}t_iA_i:S\longrightarrow T'.
$$

Let $P_{ij}^S,P_{ij}^{T'}$ be the transpositions of C sites and let $\mathcal C_S=\sum_{i<j}P_{ij}^S$, $\mathcal C_{T'}=\sum_{i<j}P_{ij}^{T'}$. Equivariance of the actual family gives

$$
P_{ij}^{T'}A(t)=A(s_{ij}t)P_{ij}^S.
$$

For each coefficient, it follows exactly that

$$
\boxed{
\sum_{j\ne i}(A_i-A_j)P_{ij}^S
=A_i\mathcal C_S-\mathcal C_{T'}A_i.
}
\tag{16}
$$

Indeed pairs not incident with i commute through $A_i$, while an incident pair gives $P_{ij}^{T'}A_i=A_jP_{ij}^S$.

Consider the same-coupling connections

$$
\nabla_i^S=\partial_{t_i}
+c\sum_{j\ne i}\frac{1-P_{ij}^S}{t_i-t_j},
\qquad
\nabla_i^{T'}=\partial_{t_i}
+c\sum_{j\ne i}\frac{1-P_{ij}^{T'}}{t_i-t_j}.
$$

The actual intertwining defect is therefore the constant operator

$$
\boxed{
\nabla_i^{T'}(Ax)-A\nabla_i^Sx
=\left[A_i+c\bigl(A_i\mathcal C_S-\mathcal C_{T'}A_i\bigr)\right]x.
}
\tag{17}
$$

Thus no differential equation needs to be guessed before checking a proposed connection: it must first satisfy all the constant identities in (17). On the C two-row primitive type $P_k(T_q)$, the transposition Casimir eigenvalue is

$$
\kappa_k=\binom q2-k(q-k+1).
$$

A nonzero coefficient channel $P_k\to P_l$ can be horizontal for (17) only if

$$
1+c(\kappa_k-\kappa_l)=0.
\tag{18}
$$

For example, on the centered part of the exact top graph (4), the coefficient pairing $\sum_i t_i u_i$ is a nonzero channel $P_1(T_C)\to P_0(T_C)$, so it requires $c=1/q$. A different retained channel may impose a different coupling. Equations (16)--(18) are a test and not a proof that the complete reciprocal family is horizontal. A connection with channel-dependent corrections or a rational source change is not excluded.

## Continuation boundary

The reciprocal parameter change supplies an affine linear matrix family with a fixed actual $G_0$. Equations (8), (12), and (15) make its forced moving kernel and remaining rank problem explicit. A prospective mixed-family proof can use the affine kernel generators in (8) when splitting D, and can concentrate any further C-only calculation on the intermediate D types.

The top graph has zero constant common kernel while being singular at every parameter, so joint coefficient detection does not eliminate it. Conversely, the capacity lower bound does not prevent all intermediate blocks from reaching their individual maximal ranks. Those ranks, their transport under D splitting, and the full projected-power determinant remain open.

No finite $(q,N)$ instance, numerical exterior matrix, or numerical rank certificate is used. The argument uses the displayed symbolic coefficient identity, elementary $\mathfrak{sl}_2$ string dimensions, and the inherited exact base kernel decomposition.
