# Mixed fusion vector repair

Date: 2026-10-07. Author: Lacia, `/root/higher_order_fusion_reset`, with bounded source and algebra contributions from `quadratic_middle_source`; the root independently developed the parity lead. Status: analytic contributor result, not independently reviewed. The exploration entry and input guide were reread. The earlier [fusion reset](higher-order-fusion-reset.md) remains frozen. No rank trial, certificate replay, aggregate edit, input edit, or commit was performed.

The proposed repair uses actual cubics $E_{23}=v_1L_2$ and $E_{12}=L_1v_2$ on two strong quintic inputs. There is a positive five-variable example in which these coefficients independently repair the entire previously exhibited kernel sector. However, when both inputs have the required one-vector property, no three-auxiliary strong fusion can return that **same** property: a parity obstruction excludes it in every possible output dimension. This rules out a tower preserving this one property throughout. It does not exclude alternating two different input properties, unrestricted cubic repair, or generic RC.

## Exact quotient and incoming boundary

Let $C\in\Lambda^5V$ be strong on an odd-dimensional space

$$
n=2m+3\ge5,
\qquad H_C^p=0\quad\text{outside }[m,m+3].
$$

Write

$$
A=H_C^m,\quad B=H_C^{m+1},\quad B^*=H_C^{m+2},\quad A^*=H_C^{m+3},
\qquad \dim A=a,\quad\dim B=b,
$$

where the stars denote exterior Poincare identifications. Fix $v\ne0$, choose $V=W\oplus\mathbb Cv$, and write

$$
C=D+vT,\qquad D\in\Lambda^5W,\quad T\in\Lambda^4W,\quad N=\dim W=2m+2.
$$

The actual cone sequence is

$$
0\longrightarrow\operatorname{coker}\bigl(T:H_D^{p-5}\to H_D^{p-1}\bigr)
\longrightarrow H_C^p
\longrightarrow\ker\bigl(T:H_D^p\to H_D^{p+4}\bigr)
\longrightarrow0.
\tag{1}
$$

It uses the true $D$-cohomology, including incoming $D\Lambda^{p-5}$ boundaries. If $r$ is its least occupied degree, the bottom cokernel gives $H_C^{r+1}\ne0$, so $r\ge m-1$. If $s$ is its greatest occupied degree, the top kernel gives $H_C^s\ne0$, so $s\le m+3$. Thus **every** quotient by a nonzero vector has GCW support

$$
H_D^p=0\quad\text{outside }[m-1,m+3],
\qquad T:H_D^{m-1}\xrightarrow{\sim}H_D^{m+3}.
\tag{2}
$$

The isomorphism follows from the vanishings of $H_C^{m-1}$ and $H_C^{m+4}$ in (1). No generic-hyperplane assertion is needed. At $n=5$, the quotient has dimension four and $D=0$; the same argument remains valid.

Put

$$
D_0=H_D^{m-1},\quad D_1=H_D^m,\quad D_2=H_D^{m+1},
\qquad \dim(D_0,D_1,D_2)=(d_0,d_1,d_2).
$$

The full quotient profile is $(d_0,d_1,d_2,d_1,d_0)$. In the four interior cone groups, the maps involving $T$ have no remaining kernel or image correction. Consequently there are exact sequences

$$
\begin{aligned}
0&\to vD_0\to A\to D_1\to0,\\
0&\to vD_1\to B\xrightarrow{\pi}D_2\to0,\\
0&\to vD_2\to B^*\to D_1^*\to0,\\
0&\to vD_1^*\to A^*\to D_0^*\to0.
\end{aligned}
\tag{3}
$$

Here $vD_j$ means the indicated **injected** image of quotient cohomology, not a freely chosen representative subspace. In particular

$$
a=d_0+d_1,\qquad b=d_1+d_2,\qquad
\ker(v:B\to B^*)=vD_1=vA.
\tag{4}
$$

Let $L\in\Lambda^2V$, let $\ell=L\bmod v$, and put $K=\ker(L:B\to A^*)$. Multiplication commutes with the injection maps in (3): $L(v\gamma)=v\ell\gamma$. Since $D_1^*\to A^*$ is injective, (3) gives the exact identity

$$
\boxed{\quad
\ker(v|_K)=v\ker\bigl(\ell:D_1\to D_1^*\bigr).
\quad}
\tag{5}
$$

Thus $v|_K$ is injective exactly when the actual quotient quadratic is an isomorphism on these middle-adjacent groups. Equation (5) holds without assuming bottom injectivity of $L$.

## The stronger complement property

The simultaneous repair of the two inputs requires more than two separate injections. A useful sufficient property on one input is

$$
L:A\hookrightarrow B^*,
\qquad
B^*=LA\oplus vK.
\tag{6}
$$

The exact meaning of (6) is

$$
\boxed{\quad
(6)\ \Longleftrightarrow\
\ell:D_1\xrightarrow{\sim}D_1^*,
\quad
\ell^2:D_0\xrightarrow{\sim}D_0^*.
\quad}
\tag{7}
$$

This is the full centered quadratic Lefschetz property on the even quotient's five-degree support. It is not supplied by ordinary ambient symplectic Lefschetz.

To prove (7), first assume bottom injectivity. Duality identifies $K=(LA)^\perp\subset B$ and gives $\dim K=b-a=d_2-d_0$. The complement condition is equivalent to nondegeneracy on $K$ of

$$
g_v(u,u')=\operatorname{top}_V(u\,v\,u').
\tag{8}
$$

It forces $v|_K$ injective and hence the first isomorphism in (7). Under that isomorphism, the projection $\pi$ identifies $K$ with

$$
\ker(\ell:D_2\to D_0^*).
\tag{9}
$$

Indeed a lift of $\beta\in D_2$ can lie in $K$ only if $\ell\beta=0$ in $D_0^*$. When that condition holds, its $L$-image lies in $vD_1^*$ and can be cancelled uniquely by adding a class of $vD_1$, using the first isomorphism in (7). The pairing (8) on this projected space is, up to one fixed orientation sign, the Poincare pairing on $D_2$.

Bottom injectivity of $L$, restricted to $vD_0\subset A$, implies injectivity of $\ell:D_0\to D_2$. The orthogonal complement of (9) is exactly $\ell D_0$. Hence the restriction in (9) is nondegenerate exactly when the pairing on $\ell D_0$ is nondegenerate. That pairing is the actual map $\ell^2:D_0\to D_0^*$, proving necessity and sufficiency with bottom injectivity supplied.

Conversely, the two isomorphisms in (7) already imply bottom injectivity. If $La=0$, the image of $a$ in $D_1$ vanishes by the first isomorphism, so $a=v\alpha$ for $\alpha\in D_0$. Then $v\ell\alpha=0$ implies $\ell\alpha=0$, and the second isomorphism gives $\alpha=0$. This completes (7). In particular the component of $L$ containing $v$ does not affect whether (6) holds.

## Positive actual repair at the volume seed

Let $W$ be four-dimensional, let $\omega\in\Lambda^2W$ be symplectic, and take

$$
V=W\oplus\mathbb Cv,\qquad C=v\,\omega^2/2,\qquad L=\omega.
\tag{10}
$$

This is a nonzero volume quintic, with actual cohomology $H_C^p=\Lambda^pV$ for $1\le p\le4$ and zero elsewhere. Its quotient is $D=0$, so both maps in (7) are ordinary exterior isomorphisms $\omega:\Lambda^1W\to\Lambda^3W$ and $\omega^2:\Lambda^0W\to\Lambda^4W$. Thus (6) holds for the same actual triple $(C,L,v)$.

Explicitly, with $P^2W=\ker(\omega:\Lambda^2W\to\Lambda^4W)$,

$$
K=P^2W,\qquad
LA=\omega W\oplus\mathbb C(v\omega),\qquad
vK=vP^2W,
\qquad
\Lambda^3V=LA\oplus vK.
\tag{11}
$$

The dimensions are respectively $5,5,5,10$ as appropriate: $\dim K=5$, $\dim LA=5$, and $\dim vK=5$.

For any two actual inputs satisfying (6), the obstructed sectors from the frozen source are

$$
U=K_1\otimes A_2,\qquad V'=A_1\otimes K_2.
$$

The chosen actual cubics act by

$$
E_{23}=v_1L_2: U\hookrightarrow(v_1K_1)\otimes(L_2A_2),
\qquad
E_{12}=L_1v_2: V'\hookrightarrow(L_1A_1)\otimes(v_2K_2).
\tag{12}
$$

Their images occupy distinct direct summands in the tensor product of the decompositions (6), so their combined residual map is injective. For the primary coefficients $\Omega L_2,L_1L_2,\Omega L_1$ of the frozen candidate, the middle-bidegree part of $\operatorname{im}T$ is exactly $(L_1A_1)\otimes(L_2A_2)$, while its other components have bidegrees $(1,3)$ and $(3,1)$; thus the sum of the two repair images has zero intersection with $\operatorname{im}T$. Consequently the actual combined map $U\oplus V'\to\operatorname{coker}T$ is injective, independently of whether $\Gamma$ is invertible. This proves actual simultaneous repair of that entire sector, with positive same-coefficient evidence from two copies of (10). It does not assert that all other critical sectors have become exact, that a compatible $\Omega$ is available for these triples, or that the resulting form is strong.

## Exact index recurrence and parity

The quotient profile in (2) is determined by the residue Euler indices, since its five-degree support has one degree in each residue. Its Hilbert polynomial satisfies

$$
P_D(t)\equiv(1+t)^N\pmod{1+t^5}.
$$

As $N\mapsto N+2$, the lower support degree shifts by one. Multiplying the palindromic five-term profile by $(1+t)^2$ and reducing $t^5=-1$ gives the exact recurrence

$$
\begin{pmatrix}d_0'\\d_1'\\d_2'\end{pmatrix}
=
\begin{pmatrix}1&1&0\\1&2&1\\0&2&2\end{pmatrix}
\begin{pmatrix}d_0\\d_1\\d_2\end{pmatrix},
\qquad
(d_0,d_1,d_2)\big|_{N=4}=(1,4,6).
\tag{13}
$$

This is an identity of integer index numbers, not an assertion of existence at every dimension. Reducing only these integers modulo two gives $d_2=0$ and the period-three cycle

$$
(d_0,d_1)=(1,0),\ (1,1),\ (0,1)
\quad\text{as }N=4,6,8\pmod6.
$$

Equivalently,

$$
d_1\text{ is even}\Longleftrightarrow N\equiv4\pmod6,
\qquad
d_0\text{ is even}\Longleftrightarrow N\equiv2\pmod6.
\tag{14}
$$

All exterior algebras and maps remain in characteristic zero.

For reference, the two proposed large inputs have

$$
\begin{aligned}
d_1(20)&=\binom{20}{9}-\binom{20}{4}-\binom{20}{14}+\binom{20}{19}=124375,\\
d_1(24)&=\binom{24}{11}-\binom{24}{6}+\binom{24}{1}-\binom{24}{16}+\binom{24}{21}=1628125.
\end{aligned}
\tag{15}
$$

Both are odd. The larger tentative counts $163115$ and $2361572$ subtract only incoming ranks; they omit the outgoing contribution to actual cohomology. The sums (15) were also checked with exact integer binomial arithmetic, without constructing any multiplication matrix.

## Obstruction to preserving the same property

Assume $C$ is strong and that $v|_K$ is injective for some $L$ and $v\ne0$. This is weaker than (6). Two parity cases give a necessary dimensional restriction.

* If $m$ is odd, the quotient middle map $\ell:H_D^m\to H_D^{m+2}$ is an alternating pairing on a $d_1$-dimensional space. Its isomorphism from (5) requires $d_1$ even. Combining (14), $N=n-1$, and $n\equiv1\pmod4$ yields $n\equiv5\pmod{12}$.
* If $m$ is even, strongness alone already requires $n\equiv3\pmod{12}$. Indeed the cone isomorphism $T:H_D^{m-1}\to H_D^{m+3}$ in (2) is alternating, because $m-1$ is odd and $T$ has even degree. Hence $d_0$ is even; combining (14) with $n\equiv3\pmod4$ gives precisely that congruence.

Therefore

$$
\boxed{\quad
C\text{ strong and }v|_K\text{ injective}
\quad\Longrightarrow\quad n\equiv3\text{ or }5\pmod{12}.
\quad}
\tag{16}
$$

These are only necessary congruences. No existence is asserted in every permitted dimension.

Two such input dimensions, followed by three new variables, give

$$
\begin{array}{c|c}
(n_1,n_2)\pmod{12}&n_1+n_2+3\pmod{12}\\\hline
(3,3)&9\\
(3,5)\text{ or }(5,3)&11\\
(5,5)&1
\end{array}
$$

None of these output classes satisfies (16). Consequently **no three-auxiliary fusion rule can preserve strongness together with this same one-vector injectivity property**, irrespective of its coefficient formula or higher transferred operations. In the mixed $(3,5)$ case, the output congruence $11$ even forbids strongness itself by the second parity case. The stronger complement property (6) therefore cannot be a closed invariant for a minimal three-auxiliary fusion tower.

This is not an obstruction to exchanging two different properties. For example, the arithmetic of successive self-fusions $5\to13\to29\to61$ alternates the classes $5,1,5,1\pmod{12}$. It is consistent with the one-vector complement at dimensions $5,29$ and a different cubic-isomorphism property at dimensions $13,61$. The present proof establishes neither existence nor preservation of that exchange; it specifically leaves the possibility open.

At dimensions 21 and 25, (15) gives a concrete stronger conclusion: every strong form, every nonzero vector, and every quadratic have a nonzero kernel in (5). Thus the accepted strong25 plus bottom-injective quadratic cannot supply the proposed one-vector repair. For two such obstructed inputs, the residual maps in (12) have a kernel of at least $a_2$ and $a_1$, respectively; their leading $x_1$ and $x_3$ sectors are independent. The frozen literal-cycle construction therefore retains at least $a_1+a_2$ endpoint classes after this prescribed repair, regardless of the remaining $E_{13}$ and top quadratic. Those endpoints remain allowed by RC and GCW.

## Source boundary and stopping point

The every-hyperplane profile and the exact identity (5) at strong21 are already in the accepted [four-quadratic reduction](strong-quintic25-four-quadratic-reduction.md), with its [whole-package review](strong-quintic25-review.md). That source correctly uses $124375$ and already excludes the one-vector restriction there. The present note supplies the general quotient equivalence (7), the exact positive repair (10)–(12), the corrected strong25 count, and the unbounded preservation obstruction (16).

The accepted [strong25 proof](strong-quintic25-sl2-degree-ten.md) and result 57 supply one same-coefficient bottom injection for a quadratic; neither supplies the vector property, which (15) now excludes for every coefficient. The bounded contributor check also examined the accepted strong17 construction and the archived [middle vector transform](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-middle-vector-transform.md), [Gram analysis](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-gram-inheritance.md), and [projected Gram analysis](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-projected-gram-inheritance.md). None supplies the full even-quotient Lefschetz pair in (7). At strong17, the relevant dimensions $d_1=9500$ and $d_0=3625$ pass the elementary parity tests, but that is not positive evidence of the two isomorphisms. No additional search or numerical test was launched to fill that separate gap, since (16) already rules out recursive closure of this invariant.

The bounded test ends here. Unrestricted actual cubics, which need not factor as a vector times the partner quadratic, are outside this obstruction. Neither this non-closure theorem nor its endpoint defects prove or refute the fixed generic nonzero-index conjecture.
