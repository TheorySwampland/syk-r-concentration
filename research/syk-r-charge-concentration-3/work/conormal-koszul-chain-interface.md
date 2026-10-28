# Chain interface between the conormal residual and ordinary jet squares

Date: 2026-10-28. Status: the exact residual complex and the incompatibility of the direct Pfaffian-coordinate bridge below have complete arguments; independent review remains pending. No alternative chain identification with the ordinary jet-square model is established.

The unit [entry](../ENTRY.md) was read in full. This note uses the actual maps of [relative-quadric-conormal-comparison.md](relative-quadric-conormal-comparison.md) and the frozen ordinary-chain theorem in [koszul-bessel-termination.md](koszul-bessel-termination.md). It does not revisit the completed pure spectator-Tor proof. No finite rank calculation, parameter enumeration, RESULT edit, or commit is used.

## An exact complex for the residual

Use the common open specified in the conormal comparison. Set

$$
q=2h+1,\qquad d=2h,\qquad n=2h+2,
\qquad\mathcal B=\Lambda W,
$$

and retain the actual $\Omega_g,P_g$ and fixed body action. Suppress g in the formulas. Define

$$
\Theta(Y)=\frac{Y^{\mathsf T}-\operatorname{tr}(Y)I_U}{2},
$$

$$
\mathcal Q_n=
\frac{\operatorname{End}U\otimes\mathcal B_n}
{\{X\Omega:X\in\Lambda^2U\otimes\mathcal B_d\}},
\qquad
\mathcal A_n=
\frac{\mathcal B_n}{P^{\mathsf T}(U\otimes\mathcal B_2)}.
\tag{1}
$$

The first quotient is the full matrix quotient, before imposing conormal cycle equations. Put

$$
\begin{aligned}
\mathcal D_2&=U\otimes\mathcal B_2,\\
\mathcal D_1&=(\operatorname{End}U\otimes\mathcal B_n)\oplus\mathcal B_n,\\
\mathcal D_0&=(\operatorname{End}U\otimes\mathcal B_{n+2})
\oplus(U\otimes\mathcal B_{n+2h})
\oplus\mathcal Q_n\oplus\mathcal A_n.
\end{aligned}
\tag{2}
$$

These are actual finite-dimensional body spaces and quotients. Define

$$
\partial_2(v)=(vP^{\mathsf T},0),
$$

$$
\partial_1(Y,\chi)=
\bigl(Y\Omega,\ P\chi,\ [\Theta(Y)-\chi I_U],\
[\operatorname{tr}Y+2\chi]\bigr).
\tag{3}
$$

**Proposition.** Equations (2)–(3) form a three-term complex and

$$
\boxed{H_1(\mathcal D_\bullet)\cong\mathcal T_{\mathrm{alt}}.}
\tag{4}
$$

**Proof.** The identities $P^{\mathsf T}\Omega=0$ and

$$
\alpha_v\Omega=Pv^{\mathsf T}-(P^{\mathsf T}v)I_U
$$

give

$$
\Theta(vP^{\mathsf T})=\alpha_v\Omega/2.
$$

The trace of $vP^{\mathsf T}$ is $P^{\mathsf T}v$. Thus every component of $\partial_1\partial_2$ is zero in its specified target.

A first cycle satisfies $Y\Omega=0$ and $P\chi=0$. Its third condition says exactly that $\theta[Y]=[\chi I_U]$ in the conormal quotient, because equality is modulo an actual alternating first image $X\Omega$. Its fourth condition is exactly the retained trace correction in $\mathcal A_n$. Quotienting by $\partial_2$ makes precisely the scalar canonical identification $Y\sim Y+vP^{\mathsf T}$. The exact intersection formula (24) of the conormal comparison therefore proves (4). $\square$

Every physical degree in (2) follows from $\deg P=2h$, $\deg\Omega=2$, and $\deg\alpha_v=2h$ when $v$ has body degree two. In particular, the two quotient targets in (1) carry genuine relations; they are not free coefficient spaces that can be omitted from a Koszul comparison.

## The ordinary model and its natural coordinate map

The frozen Bessel theorem concerns the ordinary Koszul complex on

$$
R=\mathbb C[a_0,\ldots,a_m],\qquad
b_r=\sum_{i+j=r}a_i a_j\quad(0\le r\le m),
\tag{5}
$$

where $a_i$ has internal degree one and a Koszul generator for $b_r$ has internal degree two. Its termination operator acts on the preceding complex over $R^- =\mathbb C[a_0,\ldots,a_{m-1}]$.

The direct spin-coordinate candidate sets $m=2h$, so $m+1=q$, and sends

$$
\varphi:R\longrightarrow S,\qquad a_i\longmapsto P_{i+1}.
\tag{6}
$$

This multiplies the polynomial grading by $h$. It is an actual algebra map; it does not yet identify either complex.

The proved scalar product theorem is

$$
\operatorname{Sym}^2\operatorname{span}(P)
\xrightarrow{\sim}S_{2h},
\qquad I^2=\mathfrak m_S^{2h}.
\tag{7}
$$

Consequently the $q$ images $\varphi(b_r)$ are linearly independent, but span only a $q$-dimensional subspace of the $q(h+1)$-dimensional minimal generator space of $I^2$. Their ideal is strictly smaller than $I^2$ in that first degree. The direct ordinary jet-square model therefore omits $qh$ independent product relations required by the actual conormal module $I/I^2$.

After passing to the common truncation $T=S/\mathfrak m_S^{2h}$, every differential $\varphi(b_r)$ in that pulled-back ordinary Koszul complex is zero. Its Koszul differential is consequently zero. This does not match (3), whose actual $\Omega$ action, canonical Pfaffian boundaries, conormal quotient, and trace correction are still present.

## The frozen Bessel operator fails on the missing relations

The scalar part of the frozen old-chain operator is

$$
N_0=\sum_{\substack{0\le i,j<m\\i+j\ge m}}
a_{i+j-m}\partial_i\partial_j.
\tag{8}
$$

It satisfies $N_0(b_r)=0$ for $r<m$, a property used in the actual chain commutator proof. It does not preserve all quadratic product relations:

$$
\boxed{N_0(a_{m-1}^2)=2a_{m-2}\ne0.}
\tag{9}
$$

This is a uniform identity in the coefficient algebra, not a finite parameter computation.

Consider adding a Koszul generator $e_{m-1,m-1}$ with differential $a_{m-1}^2$, as required by a full-product presentation. A homological-degree-zero, internal-degree-minus-one operator must send this constant internal-degree-two generator to zero: there is no homological-degree-one element of internal degree one in an ordinary quadratic Koszul complex. Therefore any extension retaining the scalar action (8) has

$$
[d,N](e_{m-1,m-1})=-2a_{m-2}\ne0.
\tag{10}
$$

No modification on that constant generator with the required degree can cancel (10). This proves that the frozen chain operator cannot simply be extended to the missing full-product relations.

There is an even simpler obstruction on the common truncation. Under (6), $a_{m-1}^2$ maps to zero in T, but the right side of (9) maps to $2P_{m-1}$, which is nonzero because it has degree $h<2h$. Hence $N_0$ does not induce an operator on T through the direct Pfaffian-coordinate map. The conormal correction is therefore precisely information that this imported operator fails to respect.

These statements exclude the evident pullback and the unchanged frozen operator. They do not rule out a different derived comparison or a newly constructed chain operator on (2).

## Base change is an additional obligation

Even before adding the missing generators, ordinary homology need not commute with (6). For $h\ge2$, the $q>3$ Pfaffian coordinates are algebraically dependent, so (6) has nonzero kernel. Since S is nonzero and is annihilated by that kernel as an R-module, it is not flat over the domain R.

The correct comparison for the free ordinary Koszul complex has the base-change spectral sequence

$$
\operatorname{Tor}_i^R\bigl(S,H_j(K_\bullet)\bigr)
\Longrightarrow H_{i+j}(S\otimes_RK_\bullet).
\tag{11}
$$

Its low-degree edge sequence retains

$$
\operatorname{Tor}_2^R(S,H_0(K))
\longrightarrow S\otimes_RH_1(K)
\longrightarrow H_1(S\otimes_RK)
\longrightarrow\operatorname{Tor}_1^R(S,H_0(K))
\longrightarrow0.
\tag{12}
$$

No vanishing of these correction terms is proved by the Bessel termination statement. Further body substitution introduces its own derived corrections. Replacing the pulled-back homology by $S\otimes_RH_1(K)$ would discard them.

## Necessary bridge

To apply the frozen termination result to the remaining conormal intersection, a new argument must specify an actual graded coefficient map and chain maps into or out of (2), prove their compatibility with all four components of (3), and control their effect on first homology. It must also identify the surviving class with the relevant last-variable or origin-torsion submodule and verify the Bessel internal-degree threshold after every grading shift.

The coefficient $2$ in the trace correction is not such an identification. In the ordinary theorem, $c+2a_0a_m$ is multiplication by a particular quadratic coefficient of a truncated square. In (3), $\operatorname{tr}Y+2\chi$ is a linear map on pairs of actual matrix and body classes, valued in a quotient by Pfaffian multiples. Their domains, boundaries, and grading actions are different.

The current concrete output is (2)–(4), together with the direct-bridge obstructions (7), (10), and (12). No Bessel vanishing is transferred to $\mathcal T_{\mathrm{alt}}$, and no rank bound for the remaining intersection is claimed.
