# Weak window fusion and retained endpoint

Date: 2026-10-07. Author: Lacia, `/root/weak_window_induction`, with the explicit symplectic seed calculation supplied by `/root/mixed_compatibility_exchange` and its contributor. Status: bounded analytic handoff; no independent whole-source review is claimed. No numerical coefficient or rank scan, finite-certificate replay, input edit, aggregate edit, or commit was performed. The Markdown style skill was applied.

The exploration entry, input guide, and fixed conjecture were read completely. The target remains full generic RC for every odd order and finite dimension. This pass started with the actual principal cone, then compared the current result and route index with the sources identified below.

There are two conclusions. A concrete quintic fusion satisfies the actual GCW window under weaker hypotheses than the previously tested strong fusion criterion; those weaker hypotheses hold analytically at the two volume-five inputs. However, keeping a nonzero endpoint on **both** inputs prevents their next fusion with fewer than $q$ auxiliaries from satisfying even the fixed RC profile. The latter statement includes every positive auxiliary coefficient and every higher transfer term. Neither conclusion supplies a recursive construction for the full target or enlarges the accepted RC range.

## Exact cone and the weak target

Write an actual form on $V\oplus\mathbb Cz$ as

$$
F=C+zB,\qquad C\in\Lambda^qV,\quad B\in\Lambda^{q-1}V.
$$

The ordinary principal cone gives

$$
0\longrightarrow
\operatorname{coker}\bigl(B:H_C^{p-q}\to H_C^{p-1}\bigr)
\longrightarrow H_F^p
\longrightarrow
\ker\bigl(B:H_C^p\to H_C^{p+q-1}\bigr)
\longrightarrow0.
\tag{1}
$$

These are actual cohomology groups, with all incoming $C$-boundaries removed. Suppose $n=\dim V$ is odd, $m=(n-q)/2$, and $C$ satisfies GCW, so its support is contained in $[m,m+q]$. The next, even-dimensional GCW window is $[m+1,m+q]$. By (1) and exterior duality, it is enough and necessary that the actual multiplication

$$
B:H_C^m\longrightarrow H_C^{m+q-1}
\tag{2}
$$

be injective. Its dual supplies the upper vanishing. Thus strongness of the odd input is unnecessary. A free spectator, however, has $B=0$ and fails whenever $H_C^m\ne0$. An odd weak witness with a retained endpoint cannot be extended to the next even dimension by the spectator argument used for an even witness.

Equation (2) is only a boundary diagnosis, not a claimed new general rank criterion or a proof that the required coefficient exists. The following positive construction instead verifies concrete exterior actions.

## A positive quintic implication

Let $C_i$ be actual strong quintics on disjoint spaces of dimensions $n_i=2m_i+3$. Write their actual cohomology as

$$
(B_i,J_i,D_i,T_i)
=(H_{C_i}^{m_i},H_{C_i}^{m_i+1},H_{C_i}^{m_i+2},H_{C_i}^{m_i+3}),
$$

with profile $(a_i,b_i,b_i,a_i)$. Choose quadratics $L_i\in\Lambda^2V_i$ and a mixed quadratic $\Omega\in V_1\otimes V_2$. Put

$$
K_i=\ker(L_i:J_i\to T_i),\qquad
A_1=\Omega L_2,\quad A_2=L_1L_2,\quad A_3=\Omega L_1.
$$

Assume the following literal cohomology actions:

$$
\begin{aligned}
\Gamma=(\Omega L_1L_2)_*&:B_1\otimes B_2\xrightarrow{\sim}T_1\otimes T_2,\\
(\Omega L_2)_*&:K_1\otimes B_2\hookrightarrow D_1\otimes T_2,\\
(\Omega L_1)_*&:B_1\otimes K_2\hookrightarrow T_1\otimes D_2.
\end{aligned}
\tag{3}
$$

Then every actual quintic

$$
\begin{aligned}
F={}&C_1+C_2+x_1A_1+x_2A_2+x_3A_3\\
&+x_1x_2E_{12}+x_1x_3E_{13}+x_2x_3E_{23}
+x_1x_2x_3Q,
\end{aligned}
\tag{4}
$$

where the $E_{ij}$ are arbitrary old cubics and $Q$ is an arbitrary old quadratic, satisfies GCW on $N=n_1+n_2+3$ variables.

Here is the complete low-degree argument. Put $M=m_1+m_2$ and contract the old principal complex for $C_1+C_2$ onto $H=H_{C_1}\otimes H_{C_2}$. This includes every old incoming boundary. Extend the contraction by the free auxiliary exterior algebra. For a contraction with $d_0h+hd_0=1-ip$, the finite transferred differential is

$$
\mathcal D=p\Delta(1+h\Delta)^{-1}i,
\qquad\Delta=F-(C_1+C_2).
\tag{5}
$$

Every insertion raises auxiliary degree, so the inverse is finite for every coefficient choice. The component $\mathcal D_1$ raising auxiliary degree by one is precisely induced multiplication by $\sum x_jA_j$. All secondary and tertiary terms raise it by at least two.

The desired closed window is $[M+2,M+7]$. It suffices by duality to prove vanishing in the only two lower occupied degrees, $M$ and $M+1$.

In degree $M$, the source is $B=B_1\otimes B_2$. Each map $A_j:B\to H^{M+4}$ is injective: multiplying its output respectively by $L_1$, $\Omega$, or $L_2$ gives $\Gamma$. Thus $\mathcal D_1$ is injective there.

In degree $M+1$, the auxiliary-degree-zero source is

$$
X\oplus Y=(J_1\otimes B_2)\oplus(B_1\otimes J_2).
$$

For $u\in X$, $v\in Y$, the three primary coefficients give, with fixed harmless exterior signs,

$$
x_1(\Omega L_2)u
+x_2\bigl((L_1L_2)u+(L_1L_2)v\bigr)
+x_3(\Omega L_1)v.
\tag{6}
$$

The two terms in the $x_2$ coefficient lie in distinct old bidegrees $(3,2)$ and $(2,3)$. The first line of (3) also implies injectivity of $L_i:B_i\to D_i$, so their vanishing forces $u\in K_1\otimes B_2$ and $v\in B_1\otimes K_2$. The remaining two lines of (3) then force $u=v=0$.

The auxiliary-degree-one source is $B\otimes\langle x_1,x_2,x_3\rangle$. Its primary cycle equations are $A_i z_j=\pm A_j z_i$ for each pair $i\ne j$. The maps $A_1,A_2,A_3$ have respective old bidegrees $(1,3),(2,2),(3,1)$ on $B$. Their images lie in distinct summands. Since each $A_j$ is injective, these equations force every $z_j=0$.

Any nonzero cycle for the full (5) has a lowest auxiliary component. The preceding injections rule out that component in degrees $M$ and $M+1$; terms of higher auxiliary degree cannot cancel its primary image. There is also no incoming transferred source in those degrees, since subtracting five lies below the old bottom $M$. This proves the asserted lower vanishings, with all higher transfer terms retained. Exterior duality proves the upper vanishings and hence GCW. No endpoint injectivity is asserted.

## Actual symplectic seed

The two restricted injections in (3) are substantially weaker than invertibility of the full square maps on $X$ and $Y$. They hold at the volume seed even though those full maps are singular.

Take

$$
V_i=W_i\oplus\mathbb Cv_i,\quad\dim W_i=4,\quad
\omega_i=e_{i1}f_{i1}+e_{i2}f_{i2},\quad
C_i=v_i\omega_i^2/2,\quad L_i=\omega_i.
\tag{7}
$$

Their cohomology is the actual exterior power in degrees one through four, with no incoming boundaries in those degrees. In particular $a_i=5$, $b_i=10$, and

$$
K_i=P^2W_i=\ker(\omega_i:\Lambda^2W_i\to\Lambda^4W_i),
\qquad\dim K_i=5.
$$

Identify the two symplectic four-spaces and set

$$
J=\sum_{r=1}^2(e_{1r}f_{2r}-f_{1r}e_{2r}),
\qquad \Omega=J+a v_1v_2,\quad a\ne0.
\tag{8}
$$

For clarity, the supplied analytic proof of the first line of (3) is recorded here. Put $\nu_i=\omega_i^2/2$, $\beta_i(x)=v_i\omega_i x$, and define $g(u,x)\nu=u\omega x$ on the identified $W$. Under $T_i=\beta_i(W_i)\oplus\mathbb C\nu_i$, the map $\Gamma$ is

$$
\begin{aligned}
\Gamma(X)&=-aX-g(X)\nu_1\nu_2 &&(X\in W_1\otimes W_2),\\
\Gamma(v_1v_2)&=-J &&\text{in }\beta_1(W_1)\otimes\beta_2(W_2),\\
\Gamma(xv_2)&=\nu_1\beta_2(x),\qquad
\Gamma(v_1y)=-\beta_1(y)\nu_2.
\end{aligned}
\tag{9}
$$

The tensor identifications in the first line are the $\beta_i$. The functional $g$ has $g(J)=4$. Consequently $\ker g$ is a fifteen-dimensional block with map $-aI$, the block from $\mathbb CJ\oplus\mathbb Cv_1v_2$ has matrix

$$
\begin{pmatrix}-a&-1\\-4&0\end{pmatrix},
$$

and the remaining eight-dimensional block is invertible by the last line of (9). Thus $\Gamma$ is an actual isomorphism for every $a\ne0$.

The other two lines of (3) have an even shorter proof. On $K_1\otimes W_2$, the $a v_1v_2$ term of $(\Omega\omega_2)_*$ has the component

$$
\alpha\otimes y\longmapsto\pm a(v_1\alpha)\otimes(v_2\omega_2y).
\tag{10}
$$

This injects all twenty dimensions, since $\omega_2:W_2\to\Lambda^3W_2$ is an isomorphism. On $K_1\otimes\mathbb Cv_2$, the remaining component is

$$
\alpha\longmapsto\pm\sum J^{uz}(u\alpha)\otimes(v_2\omega_2z)
\quad\text{in }\Lambda^3W_1\otimes v_2\Lambda^3W_2.
\tag{11}
$$

It is injective even on all of $\Lambda^2W_1$: nondegeneracy of $J$ and the preceding symplectic isomorphism make its vanishing equivalent to $u\alpha=0$ for every $u\in W_1$, which forces $\alpha=0$. The target component in (10) has a $v_1$ factor and the one in (11) does not, so cancellation between these sources is impossible. This proves the twenty-five-dimensional restriction is injective. The other restriction is symmetric.

It follows that (4), with (7)–(8), satisfies GCW on thirteen variables for **every** choice of the three cubic coefficients and the top quadratic. This is a positive actual family statement inside an already accepted RC dimension.

If $E_{12}=E_{13}=E_{23}=0$, it also has at least fifty endpoint classes for every $Q$. They have the literal representatives

$$
x_1(K_1\otimes V_2)\quad\text{and}\quad x_3(V_1\otimes K_2)
\quad\subset\Lambda^4(V_1\oplus V_2\oplus\langle x_1,x_2,x_3\rangle).
\tag{12}
$$

For the first group, the coefficient containing $x_1$ vanishes on the representative and every other auxiliary-linear coefficient contains $\omega_1$, which annihilates $K_1$ literally. The old volume forms and the top auxiliary coefficient also annihilate it. The second group is symmetric. These two twenty-five-dimensional spaces are independent, and degree four has no incoming quintic differential. Hence

$$
h_F^4=h_F^9\ge50.
\tag{13}
$$

These are the allowed zero-index endpoints, so (13) is consistent with the GCW just proved. The literal sector and its general strong-input version were already identified in the fusion reset; the new implication here is that the weaker low-degree conditions really succeed in the same actual family.

## Retaining two endpoints obstructs the next weak fusion

The following multiplicity injection applies to actual principal cohomology, with unrestricted positive auxiliary terms. Let $C_0$ be an actual odd $q$-form on $V_0$, let

$$
M=\min\{p:H_{C_0}^p\ne0\},\qquad E=H_{C_0}^M,
$$

and let $X$ have dimension $s$ with $0\le s<q$. For every

$$
F=C_0+\Delta,\qquad
\Delta\in\bigoplus_{j=1}^s\Lambda^{q-j}V_0\otimes\Lambda^jX,
$$

there is an injection

$$
\boxed{\quad E\otimes\Lambda^sX\hookrightarrow H_F^{M+s}.\quad}
\tag{14}
$$

Choose actual old cocycles for $E$ and let $\tau$ be a nonzero top auxiliary volume. The representatives $\tau\alpha$ are literal $F$-cycles, because $C_0\alpha=0$ and $\Delta\tau=0$. Old boundaries remain boundaries after multiplication by $\tau$, so this gives a map on $E$.

To prove its injectivity against every possible new incoming boundary, contract the old principal complex exactly as in (5). The transferred space has bottom degree $M$. Every transferred term contains a positive auxiliary insertion and therefore vanishes on $E\otimes\Lambda^sX$. The entire possible incoming source has total degree

$$
(M+s)-q<M,
$$

so it is zero. The perturbed inclusion equals the original inclusion on this top auxiliary sector, since its first perturbation insertion already vanishes. Thus the injection is realized by the literal representatives above. This argument retains secondary and all higher operations; none can act on the source, and none has an incoming total-degree space.

Apply (14) to $C_0=C_1+C_2$ on disjoint old spaces, now assuming that both $C_i$ are odd-dimensional **GCW** witnesses with nonzero lower endpoint groups

$$
n_i=2m_i+q,\qquad E_i=H_{C_i}^{m_i},\qquad\varepsilon_i=\dim E_i>0.
$$

The actual Künneth theorem gives bottom $M=m_1+m_2$ and $E=E_1\otimes E_2$. Consequently, for every positive-auxiliary perturbation with $0\le s<q$,

$$
\boxed{\quad
h_F^{M+s}\ge\varepsilon_1\varepsilon_2>0,
\qquad N=2M+2q+s,
\qquad |2(M+s)-N|=2q-s>q.
\quad}
\tag{15}
$$

Moreover this forbidden degree always belongs to a nonzero-index residue. If $s$ is even, $N$ is even and all residue indices are nonzero. If $s$ is odd, its distance below the lower endpoint is $(q-s)/2$, an integer between one and $(q-1)/2$, so it is not congruent to that endpoint modulo $q$. Thus **every member of this specified fusion family violates the fixed RC profile**, as well as GCW. This is not a generic counterexample in the unrestricted coefficient space.

For the standard $s=q-2$ operation, (15) becomes

$$
p=M+q-2=\frac{N-q}{2}-1,
\qquad h_F^p\ge\varepsilon_1\varepsilon_2.
\tag{16}
$$

In particular, two copies of the actual thirteen-variable form (4), (7)–(8) with zero cubic coefficients and arbitrary $Q$ give, after any three-variable positive-auxiliary fusion, a twenty-nine-variable quintic with

$$
h_F^{11}=h_F^{18}\ge2500.
\tag{17}
$$

The required window is $[12,17]$, and the degree-eleven residue has nonzero index. The incoming degree-six space in the full exterior algebra is not being ignored: it has already been eliminated into the old tensor cohomology before the zero-source argument proving (14).

There is a precise limitation to this obstruction. For arbitrary actual bottom degrees $b_i$ and widths $c_i=n_i-2b_i$, the same protected degree is $b_1+b_2+s$, and it is below the target window exactly when $s<c_1+c_2-q$, subject to the $s<q$ premise for (14). One endpoint-bearing weak input has $c_1=q$, while a strong input has $c_2=q-2$. At $s=q-2$, the protected class is then **at** the allowed endpoint. This theorem therefore leaves a fusion with a fixed strong anchor open. It neither proves that such a fusion succeeds nor supplies the even-dimensional extension required for full RC.

## Archive comparison and missing input

The support-only quotient inequality $b(\overline C)\le b(C)\le b(\overline C)+r$ is already accepted in [result 4](../output/RESULT.md) and proved from exact cones in [positive coefficient family](positive-coefficient-family.md). Accordingly the underlying bottom-support mechanism in (14) is not presented as new. The present addition is the actual multiplicity injection at a specified degree, its all-transfer proof, and its consequence that two retained GCW endpoints create a forbidden nonzero-index product under every fusion with $s<q$.

The [degree-band obstruction](degree-raising-join-and-channel-obstruction.md) protects pure-factor exterior spaces when no pure-old differential is present. The [growing cross-quadratic obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/tensor-square-counterexample/growing-cross-quadratic-auxiliary-coefficient-obstruction.md) protects an auxiliary-degree-$s-1$ class after excluding auxiliary degrees zero and one from the perturbation. Those are different hypotheses: (14) retains an arbitrary nonzero old principal differential, its actual incoming quotient, and all positive auxiliary coefficients. A bounded archive check found no identical two-GCW endpoint statement; no exhaustive priority claim is made.

The [fusion reset](higher-order-fusion-reset.md) proves endpoint obstructions to strong fusion and supplies the general literal sector underlying (12). The [mixed cubic repair](mixed-cubic-repair-mechanism.md) studies the stronger endpoint problem, including its full incoming primary cokernel and secondary operation. The positive theorem (3)–(6) deliberately stops one degree earlier, as GCW permits. It needs only restricted injectivity on $K_1\otimes B_2$ and $B_1\otimes K_2$, not the full square maps used as a sufficient simplification in that note. The analytic symplectic calculation (9)–(11) was shared by the concurrent mixed-compatibility branch; its full-map singularity analysis is not duplicated here.

This leaves a concrete boundary for further work. The successful weak thirteen-variable family cannot simply be self-fused again while both endpoint spaces remain nonzero. A possible recursive replacement must remove the endpoints on at least one input, use at least $q$ auxiliaries, or change the auxiliary-degree-zero tensor sum by actual mixed $q$-forms. Alternatively it may retain a strong anchor, but it must prove the required physical low-degree injections after each step and a nontrivial coefficient action such as (2) to reach even dimensions. None of those closure or extension inputs has been established in this handoff. Full generic RC remains unresolved.
