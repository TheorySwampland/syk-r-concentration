# Higher-order fusion reset

Date: 2026-10-07. Author: Lacia, `/root/higher_order_fusion_reset`. Status: bounded analytic contributor pass; no independent review is claimed. No numerical scan, certificate replay, aggregate edit, input edit, or commit was performed.

The exploration entry and input guide were read completely, followed by the fixed `conj:RC`. The task remains full generic RC for all finite dimensions and odd orders. This pass tests literal fusion of two strong principal forms with several auxiliary variables. It produces an obstruction to a broad, natural candidate for recursive **strong** fusion, including all higher transfer terms. It does not supply a sufficient iterative mechanism or a generic RC counterexample.

## Candidate and outcome

Take actual strong quintics on disjoint spaces, adjoin three variables, and allow arbitrary coefficients of auxiliary degree two and three. The candidate was to use the available quadratic actions of both inputs to supply the auxiliary-linear quartics, then repair with the unrestricted higher auxiliary coefficients.

This candidate cannot return a strong output when both inputs have at least nine variables if its auxiliary-linear quartics are even in each old block. The exclusion allows arbitrarily many independent quartics in the entire even/even bidegree space; it is stronger than an exclusion of a single quadratic on each block. Explicitly, if the input profiles are $(a_i,b_i,b_i,a_i)$, then

$$
h_F^{(N-5)/2}=h_F^{(N+5)/2}
\ \ge\ 3a_1a_2-b_1b_2
\ \ge\ \frac{2}{9}a_1a_2>0.
\tag{1}
$$

The equality between the two endpoint dimensions is exterior duality; the inequalities are the new candidate obstruction. These are allowed zero-index endpoints. Consequently (1) prevents strong recursion but does **not** disprove GCW or RC even for this restricted family. A replacement strong-fusion candidate must include bidegree $(1,3)$ or $(3,1)$ in an auxiliary-linear quartic. Arbitrary higher auxiliary coefficients cannot substitute for that missing channel.

There is also an all-order version for the proposed one-quadratic-per-input construction: for $q=2h+3$ and $q-2$ auxiliaries, it always retains at least $(h+1)a_1a_2$ endpoint classes, even if every coefficient of auxiliary degree at least two is unrestricted. Thus merely multiplying the two inherited quadratic actions does not start a strong fusion tower at any odd order.

A subsequent concrete mixed test also fails, by a different mechanism. Even if $\Omega L_1L_2$ is invertible on the tensor bottom, the actual candidate

$$
F=C_1+C_2+x_1\Omega L_2+x_2L_1L_2+x_3\Omega L_1+x_1x_2x_3Q,
\qquad Q\in\Lambda^2(V_1\oplus V_2),
\tag{12}
$$

retains at least $(b_1-a_1)a_2+a_1(b_2-a_2)>0$ endpoint classes when the $L_i$ have the supplied bottom injections. Section “Concrete mixed test” gives literal cycles and proves that the secondary transfer cancels on them. Thus supplying the missing odd/odd primary bidegrees by this correlated formula is still insufficient. Genuine auxiliary-degree-two cubic coefficients are needed to escape this second obstruction.

## Exact protected sector

Let $q\ge3$ be odd, put $s=q-2$, and let $C_i\in\Lambda^q V_i$ be actual strong forms. Write

$$
\dim V_i=2m_i+q-2,
\qquad
H_i^p=0\quad\text{outside }[m_i,m_i+q-2],
\qquad
B_i=H_i^{m_i},\quad a_i=\dim B_i.
$$

Set $M=m_1+m_2$, let $X=\langle x_1,\ldots,x_s\rangle$, and consider the actual exterior form

$$
F=C_1+C_2+\sum_{j=1}^{s}x_j A_j+P_{\ge2},
\qquad
A_j\in\Lambda^{q-1}(V_1\oplus V_2),
\qquad
P_{\ge2}\in\bigoplus_{a=2}^{s}\Lambda^{q-a}(V_1\oplus V_2)\otimes\Lambda^a X.
\tag{2}
$$

No coefficient restriction is imposed on $P_{\ge2}$. The auxiliary-degree-zero part in (2) is the specified tensor sum; adding arbitrary old mixed $q$-forms would be a different candidate.

Choose any homogeneous contraction of the old complex $(\Lambda(V_1\oplus V_2),C_1+C_2)$ onto its actual cohomology $H_1\otimes H_2$. Extend it by the identity on $\Lambda X$. The contraction preserves auxiliary degree. For the perturbation $\Delta=F-(C_1+C_2)$, its exact finite transferred differential is

$$
D=p\Delta(1+h\Delta)^{-1}i
=\sum_{k\ge0}(-1)^k p\Delta(h\Delta)^k i.
\tag{3}
$$

Every insertion increases auxiliary degree by at least one. Each term still has total degree $q$, because $h$ has degree $-q$. In particular, the auxiliary-degree-one component of (3) is exactly ordinary induced multiplication by $\sum_jx_jA_j$; all terms involving at least two insertions have auxiliary degree at least two.

Consider the actual subspace of the transferred complex

$$
Z=(B_1\otimes B_2)\otimes\Lambda^{s-1}X
\subset(H_1\otimes H_2\otimes\Lambda X)^{M+s-1}.
\tag{4}
$$

Every component of $D$ of auxiliary degree at least two vanishes identically on $Z$, because $(s-1)+2>s$. After choosing a volume-dual basis of $\Lambda^{s-1}X$, the only remaining map is, up to harmless fixed signs,

$$
T:(B_1\otimes B_2)^{\oplus s}
\longrightarrow (H_1\otimes H_2)^{M+q-1},
\qquad
(z_1,\ldots,z_s)\longmapsto\sum_j(A_j)_*z_j.
\tag{5}
$$

There is no incoming differential into total degree $M+s-1$: its source would have degree $M+s-1-q=M-3$, below the least degree $M$ of the transferred complex. Consequently $\ker T$ injects into its cohomology. The finite transfer is a quasi-isomorphism with the full exterior complex, so

$$
h_F^{M+q-3}\ge\dim\ker T.
\tag{6}
$$

This conclusion retains actual incoming boundaries: their absence is proved **after** contracting the old complex, which has already quotiented all old boundaries. It does not identify old cocycles with old cohomology or truncate the transfer without justification. Nor can a cycle in $Z$ become a boundary from a different auxiliary degree: the entire possible incoming total-degree space is zero.

The total dimension is $N=2M+3q-6$, so

$$
M+q-3=\frac{N-q}{2},
\qquad
\text{the desired strong bottom is }\frac{N-q+2}{2}=M+q-2.
\tag{7}
$$

Thus this sector detects failure of strongness at precisely the permitted GCW endpoint. Its dual partner is at $(N+q)/2$.

## Two inherited quadratic actions at every odd order

Let $q=2h+3$, and choose one actual quadratic $L_i\in\Lambda^2V_i$ on each input. Allow each auxiliary-linear coefficient $A_j$ to be any homogeneous polynomial of exterior degree $q-1=2h+2$ in $L_1,L_2$. Retain arbitrary $P_{\ge2}$ as in (2).

Since each strong input has width $q-2=2h+1$, $L_i^{h+1}$ acts as zero on its entire cohomology. Therefore the induced $A_j$ belong to the span of the at most $h$ operators

$$
(L_1^a)_*\otimes(L_2^{h+1-a})_*\,,
\qquad 1\le a\le h.
\tag{8}
$$

There are $s=2h+1$ input copies in (5). The scalar coefficient map from $\mathbb C^s$ to the span in (8) has kernel dimension at least $s-h=h+1$. Tensoring that scalar kernel with $B_1\otimes B_2$ gives an actual subspace of $\ker T$. Thus

$$
h_F^{(N-q)/2}\ge(h+1)a_1a_2.
\tag{9}
$$

For quintics, only $L_1L_2$ can act in the relevant degree, and the bound is $2a_1a_2$. This remains true even if the higher auxiliary coefficients have arbitrary old mixed bidegrees and arbitrary homotopy corrections. The accepted depth injections of the $L_i$ do not change this deficiency in the number of independent linear-auxiliary actions.

## A broader quintic exclusion

Now take $q=5$, $s=3$, and let the actual strong input profiles be

$$
P_{C_i}(t)=t^{m_i}(a_i+b_it+b_it^2+a_it^3).
$$

Suppose each $A_j$ is even in each old block. Its bidegree can be $(0,4),(2,2)$, or $(4,0)$. Degree-four multiplication is zero on either strong input's cohomology, so only $(2,2)$ can act on $B_1\otimes B_2$. Hence (5) has source dimension $3a_1a_2$ and its entire image is contained in

$$
H_1^{m_1+2}\otimes H_2^{m_2+2},
\qquad\dim=b_1b_2.
$$

Equations (6) and (7) prove

$$
h_F^{(N-5)/2}\ge\max(0,3a_1a_2-b_1b_2).
\tag{10}
$$

This includes the full space of $(2,2)$ coefficients; no factorization into quadratic products, simultaneous diagonalization, common quadratic, or symmetry is assumed. The three quartics can be chosen independently.

For completeness, the required bound on the actual principal-form profile follows solely from the residue indices. Let $(a_n,b_n)$ denote the two positive strong-profile numbers forced at odd dimension $n\ge5$. In the ring $\mathbb Z[t]/(1+t^5)$, multiplication by $(1+t)^2$ carries

$$
a+bt+bt^2+at^3
\quad\text{to}\quad
t\bigl((2a+b)+(a+3b)t+(a+3b)t^2+(2a+b)t^3\bigr).
$$

The constant and degree-five terms cancel. Since the bottom shifts by one under $n\mapsto n+2$, this is exactly the index recurrence

$$
(a_{n+2},b_{n+2})=(2a_n+b_n,a_n+3b_n),
\qquad (a_5,b_5)=(5,10).
\tag{11}
$$

It is an identity of index numbers, not an assertion that strong forms exist at every odd dimension. It applies whenever such a form is supplied. In particular $(a_7,b_7)=(20,35)$ and $(a_9,b_9)=(75,125)$.

Put $r_n=b_n/a_n$ and $\varphi=(1+\sqrt5)/2$. The recurrence gives

$$
r_{n+2}=\frac{1+3r_n}{2+r_n},
\qquad
r_{n+2}-\varphi=\frac{(3-\varphi)(r_n-\varphi)}{2+r_n},
\qquad
r_{n+2}-r_n=\frac{1+r_n-r_n^2}{2+r_n}.
$$

Starting from $r_5=2>\varphi$, the sequence remains above $\varphi$ and decreases. Hence $n_i\ge9$ implies $r_{n_i}\le5/3$, so

$$
3a_1a_2-b_1b_2
=a_1a_2(3-r_{n_1}r_{n_2})
\ge\frac29a_1a_2>0.
$$

This proves (1). For two supplied strong25 inputs, $(a,b)=(2{,}250{,}000,3{,}640{,}625)$; it is preferable to retain the formula $3a^2-b^2$ rather than interpret these endpoint classes as forbidden RC states.

## Concrete mixed test

Take actual strong quintic inputs and quadratics $L_i\in\Lambda^2V_i$ such that

$$
(L_i)_*:H_i^{m_i}\hookrightarrow H_i^{m_i+2}.
$$

Exterior duality makes the paired maps $L_i:H_i^{m_i+1}\to H_i^{m_i+3}$ surjective. Their kernels therefore have dimensions $b_i-a_i$. Let $\Omega\in V_1\otimes V_2$ be any actual mixed quadratic and let $F$ be (12), with **arbitrary** old quadratic $Q$ in its top auxiliary coefficient.

First, the natural compatibility hypothesis

$$
\Gamma=(\Omega L_1L_2)_*:
B_1\otimes B_2\longrightarrow H_1^{m_1+3}\otimes H_2^{m_2+3}
\quad\text{is invertible}
\tag{13}
$$

would indeed make the protected map (5) injective. The maps induced by $A_1=\Omega L_2$, $A_2=L_1L_2$, and $A_3=\Omega L_1$ have distinct target bidegrees $(1,3),(2,2),(3,1)$. Each is injective if (13) holds: multiply its output respectively by $L_1$, $\Omega$, or $L_2$ to obtain $\Gamma$. This verifies the proposed primary improvement without asserting existence of (13).

Nevertheless, set

$$
U=\ker\bigl(L_1:H_1^{m_1+1}\to H_1^{m_1+3}\bigr)\otimes B_2,
\qquad
V=B_1\otimes\ker\bigl(L_2:H_2^{m_2+1}\to H_2^{m_2+3}\bigr).
\tag{14}
$$

Both are subspaces of old cohomology in degree $M+1$. For any class in $U$, choose an old cocycle $u$ and an old form $v$ with

$$
d_0u=0,\qquad d_0v=L_1u,\qquad d_0=C_1+C_2.
$$

This uses the actual boundary condition in the definition of $U$. The primitive $v$ has degree $M-2$. Write

$$
Y=x_2L_2+x_3\Omega.
$$

This is an odd exterior form of degree three, so $Y^2=0$. On the exterior ideal generated by $x_1$, all terms of $F$ containing $x_1$ disappear, and the surviving differential is $d_0+L_1Y$. Since $d_0Y=-Yd_0$ and the even form $L_1$ commutes with $Y$, literal multiplication gives

$$
(d_0+L_1Y)(u+Yv)
=-Yd_0v+L_1Yu+L_1Y^2v=0.
$$

Consequently

$$
\alpha(u)=x_1(u+Yv)
\tag{15}
$$

is an actual $F$-cycle of degree $M+2$, with leading auxiliary-degree-one class $x_1[u]$. No top coefficient $x_1x_2x_3Q$ acts on it. This is not a first-page cycle awaiting a higher-transfer decision: (15) is already a closed physical representative. In transferred language, the possible secondary map cancels because the two relevant coefficients have the common factor $L_1$ and satisfy the literal identity $(L_1L_2)\Omega=(\Omega L_1)L_2$.

For a class in $V$, the same construction inside the ideal $(x_3)$ uses the odd form $Y'=x_1\Omega+x_2L_1$ and a primitive for $L_2u$. It gives an actual cycle with leading class $x_3[u]$.

The leading classes $x_1U$ and $x_3V$ are independent. The exact transfer has no incoming group at total degree $(M+2)-5=M-3$. Hence a nonzero linear combination of these cycles cannot be a boundary. Choosing cocycle representatives and primitives linearly proves

$$
h_F^{M+2}\ge\dim U+\dim V
=(b_1-a_1)a_2+a_1(b_2-a_2)>0.
\tag{16}
$$

Here $M+2=(N-5)/2$ for $N=n_1+n_2+3$, again the allowed zero-index endpoint. The bound holds for every $\Omega,Q$, and therefore also under the strongest possible hypothesis (13). It disproves (12) as a strong-fusion operation; it does not show that (12) fails GCW.

There is an exact scope statement for the omitted coefficients. Add arbitrary terms $x_1x_2E_{12}+x_1x_3E_{13}+x_2x_3E_{23}$, with actual old cubics $E_{ij}$. On (15), only $x_2x_3E_{23}$ can contribute. Its action on the correction $x_1Yv$ has excessive auxiliary degree, so the sole residual is, up to a fixed sign,

$$
x_1x_2x_3E_{23}u.
$$

If $E_{23}u$ is old-exact, a top-auxiliary correction cancels this residual. Thus the classes in the kernel of $(E_{23})_*:U\to(H_1\otimes H_2)^{M+4}$ still survive. Correspondingly, $(E_{12})_*$ must repair $V$. More generally the combined residual is the actual map from $U\oplus V$ into old degree $M+4$ with these two components and the exterior signs; a vector in its kernel yields a surviving endpoint cycle. The coefficient $E_{13}$ and the top quadratic $Q$ do not enter this restriction.

For example, $E_{23}=v_1L_2$ acts on $U$ as vector multiplication by $v_1$ on the first kernel in (14), tensored with the injective bottom action of $L_2$. It repairs this entire particular sector exactly if that restricted vector multiplication is injective. No such same-coefficient, recursively preserved vector property has been established here. This observation is retained only as the precise missing operation, not promoted to an arbitrary incidence problem or a sufficient fusion theorem.

## Archive comparison and next candidate

The [accepted cubic construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) has a fixed three-label outgoing bottom, which is the structural feature used by its four-edge closure. For higher order, the [exact primary bottom-kernel transformation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-primary-fusion-bottom-kernel.md) and its [later generation addendum](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-q-primary-fusion-generation-status-addendum.md) already identify the moving kernel and prove generation in the specified full primary family. This pass does not present either point as new.

The [archived quintic multicone source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-multicone-framework.md), with [its theory review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-multicone-theory-review.md), already states the endpoint map $T$, retains secondary and tertiary transfer, and gives a sufficient but non-iterated $K,T,\Omega$ criterion. Its displayed cross-square obstruction assumes absence of the top auxiliary term and addresses the volume-five base. The obstruction (10) instead applies to **all** higher auxiliary coefficients, including auxiliary-degree-two coefficients absent from that displayed family, and uses the actual principal Euler profile to exclude the entire even/even quartic space once both inputs have dimension at least nine.

The [abstract level-module obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-level-pd-self-fusion-independent-audit.md) excludes some full physical primary fusions on modules not realized by principal quintics. Here the inputs are actual principal forms and the excluded family is narrower in its linear-auxiliary coefficients; the two statements have different quantifiers. The [protected four-edge sector](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-four-edge-protected-endpoint-sector.md) already keeps all three bidegrees $(1,3),(2,2),(3,1)$ in a different outer-output kernel calculation. It gives no dimension bound (10), but correctly warns that the odd/odd terms cannot be discarded. The [growing cross-quadratic obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/growing-cross-quadratic-auxiliary-coefficient-obstruction.md) uses a related high-auxiliary-degree protected class when symmetry removes every linear-auxiliary coefficient; the present result allows all such coefficients in the stated even/even space and obtains a principal-profile dimension deficit.

The remaining candidate must genuinely use odd/odd old bidegrees in the auxiliary-linear coefficient and control their action after fusion. Merely adding more pure or cross quadratic squares, or more auxiliary-degree-two and auxiliary-degree-three coefficients, cannot repair (10). General quartics with $(1,3)$ and $(3,1)$ pieces escape that first obstruction, but the concrete correlated choice (12) has the independent literal-cycle obstruction (16), which arbitrary top coefficients cannot repair. Its next escape specifically requires cubic coefficients of auxiliary degree two with nontrivial action on (14). An auxiliary-degree-zero mixed deformation also escapes the tensor-sum hypothesis. None of these remaining escapes has a sufficient unbounded closure theorem here.

The bounded pass therefore stops with a precise rejection of the quadratic-based recursive strong-fusion candidate. Full mixed higher-order fusion and full generic RC remain open.
