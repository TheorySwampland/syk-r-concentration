# A direct Jacobian degeneration of two principal complexes

Date: 2026-10-28. Status: the actual deformation, total-degree inequality, involution refinement, and critical Jacobian-Koszul row below are proved. These are necessary conditions on a first failure, not a vanishing theorem for that row. Independent review is pending.

The unit [entry](../ENTRY.md) and the exact input proposition were read in full. This note works directly with the original exterior multiplication and its physical contractions. It uses neither coefficient regularity nor the descending coefficient-page filtration. No finite parameter case, numerical rank, or independently assigned gradient matrix is used.

The new deduction is a degeneration from the difference of two identical principal forms to their correlated Jacobian potential. Its generic nonzero fibers have cohomology $H_C\otimes H_C$, while its special fiber is the complete Koszul complex of $(\iota_\xi C)$. At a first failure with bottom degree p, this forces a precise row of that Koszul homology to have dimension at least $(h_C^p)^2$. The exchange involution separates this into two sharper inequalities.

## The actual deformation

Let $q\ge3$ be odd, $V=\mathbb C^N$, $E=\Lambda V$, and $C\in E_q$. Use two copies $V_x,V_y$ of V. For a fixed basis, $C(x+t y)$ means the image of C under the linear substitution

$$
e_i\longmapsto x_i+t y_i.
$$

Define the polynomial family of q-forms on $V_x\oplus V_y$ by

$$
P_t(x,y)=\frac{C(x+t y)-C(x-t y)}{2t}.
\tag{1}
$$

The apparent denominator cancels. If

$$
C(x+t y)=\sum_{r=0}^q t^r C^{[r]}(x,y),
$$

where $C^{[r]}$ has y-degree r, then

$$
P_t=\sum_{\substack{1\le r\le q\\r\text{ odd}}}
 t^{r-1}C^{[r]},
\qquad
P_0=\sum_i y_iJ_i(x),
\qquad J_i=\iota_{e_i^*}C.
\tag{2}
$$

For ordered subsets $I=\{i_1<\cdots<i_r\}$ one may write

$$
C^{[r]}=\sum_{|I|=r}
 y_{i_1}\cdots y_{i_r}\,
 \iota_{e_{i_r}^*}\cdots\iota_{e_{i_1}^*}C.
\tag{3}
$$

The first-order sign in (2) follows by moving the substituted y-generator to the front of an exterior monomial. Formula (3) records the same sign for every order.

Each $P_t$ has odd total physical degree q, so multiplication by it squares to zero. For $t\ne0$, the linear change

$$
u=x+t y,\qquad v=x-t y
\tag{4}
$$

is invertible and gives

$$
P_t=\frac{C(u)-C(v)}{2t}.
\tag{5}
$$

The scalar in (5) does not affect kernels or images. Under the ordered identification $\Lambda(V_u\oplus V_v)=E_u\otimes E_v$, its differential is

$$
d_C\otimes1-(-1)^{\deg(\cdot)}\otimes d_C.
\tag{6}
$$

Thus finite-dimensional Künneth gives, in every total physical degree d,

$$
\boxed{
H_{P_t}^d\cong\bigoplus_{a+b=d}H_C^a\otimes H_C^b
\qquad(t\ne0).
}
\tag{7}
$$

The two copies use the same full coefficient C. They are not two independently chosen forms, and $P_t$ is not claimed to be a full generic q-form on $2N$ variables.

## The special fiber is the complete Jacobian Koszul complex

The generators $J_i$ have even degree $q-1$ and are central in E. Let

$$
\mathcal J_C=(J_1,\ldots,J_N),
\qquad
K_i(\mathcal J_C;E)=E(-(q-1)i)\otimes\Lambda^iV^*.
\tag{8}
$$

This is the ordinary homological Koszul complex of the actual correlated generators. Its differential removes one formal Koszul generator and multiplies its coefficient by the corresponding $J_i$. Denote its homology in internal degree w by $H_i(\mathcal J_C;E)_w$. In $K_i$, an exterior coefficient of physical degree k has internal degree

$$
w=k+(q-1)i.
\tag{9}
$$

Multiplication by $P_0$ increases x-degree by $q-1$ and y-degree by one. The Hodge complement on $V_y$ replaces y-degree r by Koszul homological degree

$$
i=N-r.
\tag{10}
$$

If the total physical degree is d, the coefficient degree is $k=d-r=d-N+i$. Hence

$$
\boxed{w=d-N+qi.}
\tag{11}
$$

Here is the differential sign explicitly. Choose the Hodge map by the pairing $\gamma\mapsto\gamma\wedge\beta$ for $\beta\in\Lambda^rV_y$. It sends wedge by $y_j$ to $(-1)^{i-1}$ times contraction in Koszul homological degree i. Moving $y_j$ past an x-coefficient of degree k gives an additional $(-1)^k$. Thus the transported differential is $(-1)^{k+i-1}$ times the ordinary Koszul differential. Since $q-1$ is even, k has constant parity along each Koszul chain. Multiplying its degree-i term by $(-1)^{wi+i(i-1)/2}$ removes this sign.

Consequently, up to the harmless determinant line of $V_y$,

$$
\boxed{
H_{P_0}^d\cong
\bigoplus_{i=0}^N H_i(\mathcal J_C;E)_{d-N+qi}.
}
\tag{12}
$$

Terms with impossible coefficient degrees are zero. Equation (12) retains every Koszul homology group. Replacing the special fiber by $E/\mathcal J_C$ alone would discard all but its homological-degree-zero component.

## The uniform dimension inequality

For each d, multiplication by $P_t$ gives finite matrices polynomial in t. The identity $P_t^2=0$ implies

$$
h_{P_t}^d
=\dim\Lambda^d(V_x\oplus V_y)
-\operatorname{rank}(P_t\wedge-)|_{d}
-\operatorname{rank}(P_t\wedge-)|_{d-q}.
$$

Matrix rank cannot increase upon specialization to $t=0$. Combining (7) and (12) yields, for every C and d,

$$
\boxed{
\sum_{i=0}^N
\dim H_i(\mathcal J_C;E)_{d-N+qi}
\ \ge\quad
\sum_{a+b=d}h_C^a h_C^b.
}
\tag{13}
$$

This compares homology of the actual fiber complexes. It does not assume that specializing a homology module commutes with taking homology. Equivalently, filtering $C(x+y)-C(x-y)$ by y-degree gives a bounded degeneration whose first nonzero differential is the Jacobian Koszul differential; its higher terms are the shared contractions in (3). They are not discarded when determining the nonzero-fiber cohomology.

## The exchange involution gives two inequalities

Let $\sigma$ fix x and send y to $-y$. Formula (2) gives

$$
\sigma(P_t)=-P_t.
\tag{14}
$$

Thus $\sigma$ anticommutes with the differential and acts on its cohomology. On the special fiber its eigenvalue on y-degree r is $(-1)^r=(-1)^{N-i}$. On the nonzero fibers, (4) shows that $\sigma$ exchanges u and v. Its action in (7) is the graded exchange

$$
[\alpha]\otimes[\beta]
\longmapsto(-1)^{ab}[\beta]\otimes[\alpha],
\qquad\alpha\in E_a,\ \beta\in E_b.
\tag{15}
$$

In total degree d, its trace on (7) is zero when d is odd, and is $(-1)^{d/2}h_C^{d/2}$ when d is even. For $\varepsilon\in\{+1,-1\}$ the corresponding eigenspace dimension is therefore

$$
\frac12\left(
\sum_{a+b=d}h_C^a h_C^b
+\varepsilon\mathbf1_{2\mid d}(-1)^{d/2}h_C^{d/2}
\right).
\tag{16}
$$

The rank-specialization argument also works on each eigenspace. The differential maps its $\varepsilon$ eigenspace to its $-\varepsilon$ eigenspace, so the dimension of cohomology of sign $\varepsilon$ is the dimension of its chain term minus its outgoing rank and the incoming rank from the opposite sign. Both ranks can only drop at zero. Hence the refinement of (13) is

$$
\boxed{
\sum_{\substack{0\le i\le N\\(-1)^{N-i}=\varepsilon}}
\dim H_i(\mathcal J_C;E)_{d-N+qi}
\ \ge\quad
\frac12\left(
\sum_{a+b=d}h_C^a h_C^b
+\varepsilon\mathbf1_{2\mid d}(-1)^{d/2}h_C^{d/2}
\right).
}
\tag{17}
$$

The signs in (17) arise from an actual involution of the deformation. No abstract parity model of the principal homology is substituted.

## A first failure forces one critical Jacobian row

Now use the stated first-failure setting for odd $q\ge5$:

$$
N=2p+q+1,\qquad H_C^a=0\ (a<p),\qquad h=h_C^p>0,
\tag{18}
$$

with C in the full generic coefficient open. N is even. Take

$$
d=2p=N-q-1.
$$

Only $H_C^p\otimes H_C^p$ contributes to (7). Equation (11) becomes

$$
w=qi-q-1,
\qquad k=w-(q-1)i=i-q-1.
\tag{19}
$$

Thus only indices $q+1\le i\le N$ can occur. The necessary inequality is

$$
\boxed{
\sum_{i=q+1}^N
\dim H_i(\mathcal J_C;E)_{qi-q-1}
\ge h^2.
}
\tag{20}
$$

Since N is even, the two involution signs correspond simply to the parity of i. More precisely,

$$
\boxed{
\begin{aligned}
\sum_{\substack{q+1\le i\le N\\i\text{ even}}}
\dim H_i(\mathcal J_C;E)_{qi-q-1}
&\ge\frac{h\bigl(h+(-1)^p\bigr)}2,\\
\sum_{\substack{q+1\le i\le N\\i\text{ odd}}}
\dim H_i(\mathcal J_C;E)_{qi-q-1}
&\ge\frac{h\bigl(h-(-1)^p\bigr)}2.
\end{aligned}}
\tag{21}
$$

These assertions retain the correlated Jacobian of the same C whose principal cohomology is under investigation. They do not follow from a theorem about independently generic even generators.

## The dual row and its positive-homological part

Top wedge in E and in the Koszul generator space gives a perfect pairing of Koszul complexes with total internal degree

$$
N+N(q-1)=Nq.
$$

The evenness of the $J_i$ makes the two differentials adjoint up to the usual homological sign. It follows that

$$
\dim H_i(\mathcal J_C;E)_w
=\dim H_{N-i}(\mathcal J_C;E)_{Nq-w}.
\tag{22}
$$

Writing $j=N-i$ in (19) gives the equivalent critical row

$$
Nq-w=qj+q+1,\qquad 0\le j\le2p.
\tag{23}
$$

Its coefficient degree is $q+j+1$. Because N is even, i and j have the same parity. Therefore (20)–(21) remain valid after replacing their summands by

$$
\dim H_j(\mathcal J_C;E)_{qj+q+1},\qquad 0\le j\le2p,
\tag{24}
$$

with the same even/odd separation.

The $j=0$ summand is $(E/\mathcal J_C)_{q+1}$. All remaining summands are actual higher Koszul homology. In particular, the odd part of (24) has no Jacobian-quotient contribution. It must have dimension at least $h(h+1)/2$ when p is odd, and at least $h(h-1)/2$ when p is even. Thus a first failure with odd bottom degree forces nonzero positive odd Koszul homology on this exact row. The same is true for an even bottom degree if its multiplicity is at least two.

This gives a concrete possible exclusion criterion: vanishing of the odd row in (24) would exclude every odd-p first failure and would restrict an even-p first failure to multiplicity at most one. No such Jacobian-row vanishing is proved here. In particular, the entire row is not replaced by the degree-$(q+1)$ Jacobian quotient.

## Research boundary

The completed result is the actual all-N degeneration and its necessary inequalities (13), (17), and (20)–(24). It identifies a correlated Jacobian-Koszul obstruction that any generic first failure must possess, including its exact internal degree and exchange parity.

The special potential $P_0$ can have additional cohomology that disappears in the deformation. Its nonvanishing alone is not a generic counterexample for C or for a q-form on $2N$ variables. A continuation would require a theorem about the displayed higher homology of the actual gradient ideal, or control of the fixed higher-contraction differentials in the degeneration. Neither is supplied by the elementary annihilation $\mathcal J_C H_C=0$ or by the Hilbert function of $E/\mathcal J_C$ alone.

The full RC proposition remains unresolved.
