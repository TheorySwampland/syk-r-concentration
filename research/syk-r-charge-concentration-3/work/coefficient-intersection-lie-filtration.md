# The coefficient intersection and the commutator filtration

Date: 2026-10-28. Status: the actual filtration obstruction, failure of B-finite generation, and the separate bar-degree separation statement below are proved. No upper containment for the page modules $G_r$ is obtained. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full. Throughout, $q\ge5$ is odd and $N=3q+3$. The [quadratic-dual module and free retract](coefficient-quadratic-dual-cancellation.md), the [finite-page persistence theorem](coefficient-change-of-rings-differential.md#every-fixed-page-retains-the-obstruction), and the [actual augmentation map](coefficient-physical-edge-map.md) are inputs. Their proved reformulations are not rederived here.

The distinction is precise: high internal degree in the actual commutator Lie algebra does not imply high augmentation-ideal order, even after acting on the actual module $Q_2$. Thus augmentation-adic separation cannot establish separation of the descending page modules without another actual filtration map. No identification of internal commutator degree with spectral-sequence page number is assumed.

## The two filtrations under consideration

Retain

$$
T=\Lambda^qV,\qquad
A=F^!=U(\mathfrak g),\qquad
\mathfrak h=[\mathfrak g,\mathfrak g],\qquad
B=U(\mathfrak h),\qquad I=B_+,
\tag{1}
$$

and the right A-module

$$
Q_2=
\frac{\Lambda^2V^*\otimes A}
{\operatorname{im}[\Lambda^{q+2}V^*\longrightarrow\Lambda^2V^*\otimes T^*]A}.
\tag{2}
$$

The degree-one generators of A are the actual coefficient generators $T^*$. Elements of $\mathfrak h$ have internal degree at least two. Write

$$
J_A=\ker[A\longrightarrow S],\qquad S=\operatorname{Sym}(T^*).
$$

Since $\mathfrak h$ is a Lie ideal, $J_A=AI=IA$, and $J_A^n=AI^n=I^nA$.

The known page modules satisfy

$$
G_2=\Lambda^2V^*\otimes\mathscr H^{q+3},\qquad
G_{r+1}\subseteq G_r,\qquad
f^{r-2}G_2\subseteq G_r
\tag{3}
$$

for a fixed nonzero annihilator f of the relevant excess-one universal module. Every finite $G_r$ has positive S-rank. The actual edge theorem identifies

$$
\bigcap_rG_r\cong\mathscr H^{q+1}.
\tag{4}
$$

Equation (4) is the full universal module, and its vanishing remains the target. The separate I-adic filtration of $Q_2$ is

$$
Q_2\supseteq Q_2I\supseteq Q_2I^2\supseteq\cdots.
\tag{5}
$$

The two filtrations act on different modules. No map carrying the higher compatibility conditions in (3) to increasing depth in (5) is currently known.

## What positive grading really separates

Because $Q_2$ is generated in internal degree zero and I has no component below degree two,

$$
(Q_2I^n)_d=0\quad\text{for }d<2n.
\tag{6}
$$

It follows directly, degree by degree, that

$$
\boxed{\bigcap_{n\ge0}Q_2I^n=0.}
\tag{7}
$$

This uses positive grading, not a noetherian intersection theorem. It says nothing by itself about (4). In particular, neither (3) nor the quadratic-dual identification of the stable defect supplies the missing containment into the modules in (5).

## Arbitrarily high Lie degree remains at first augmentation order

Fix a physical basis coordinate e. Let $W_e\subset T^*$ be spanned by q-subset generators whose support contains e. The saved actual relation calculation gives split maps

$$
A\twoheadrightarrow A_e:=\mathrm T(W_e)\hookrightarrow A,
\qquad
\mathfrak g\twoheadrightarrow L_e:=\operatorname{Lie}(W_e)\hookrightarrow\mathfrak g.
\tag{8}
$$

Every relation in $A=\mathrm T(T^*)/(\operatorname{im}\Lambda^{2q}V^*)$ has squarefree physical multidegree. Therefore setting coefficient generators outside $W_e$ to zero kills every relation. This explains why (8) is a retraction of the actual relation algebra.

Choose two independent generators x,y in $W_e$, and retract further onto $L=\operatorname{Lie}(x,y)$. Put $\mathfrak h_e=[L,L]$ and $B_e=U(\mathfrak h_e)$, with augmentation ideal $I_e$. For every $d\ge2$, set

$$
b_d=\operatorname{ad}_x^{d-1}(y).
\tag{9}
$$

It is nonzero, has internal degree d, and belongs to $\mathfrak h_e$. Its x,y multidegree contains exactly one y. Every nonzero element of $[L,L]$ contains at least one x and at least one y, so a bracket of two such elements has at least two y's. Hence

$$
b_d\notin[\mathfrak h_e,\mathfrak h_e].
\tag{10}
$$

For any Lie algebra $\mathfrak l$, its canonical map to the augmentation quotient of its enveloping algebra identifies

$$
\mathfrak l/[\mathfrak l,\mathfrak l]
\cong U(\mathfrak l)_+/U(\mathfrak l)_+^2.
\tag{11}
$$

Indeed the quotient on the right retains exactly the linear generators and kills products of two of them; the defining enveloping relation then kills exactly the brackets. Thus $b_d\notin I_e^2$.

PBW, with a basis of $\mathfrak h_e$ extended to a basis of L, makes $U(L)$ free as a right $B_e$-module, with the basis element 1 among its PBW representatives. Consequently

$$
U(L)I_e^2\cap B_e=I_e^2.
\tag{12}
$$

The retraction (8), followed by the projection onto x,y, maps $J_A^2$ into $U(L)I_e^2$. Equations (10)–(12) therefore prove the actual obstruction

$$
\boxed{b_d\in\mathfrak h_d\setminus J_A^2\qquad(d\ge2).}
\tag{13}
$$

This is stronger than the mere existence of high-degree generators: no high-degree tail of $\mathfrak h$ is contained even in the second augmentation power of A's commutator ideal.

## The obstruction survives on the actual module

Let $U_e\subset\Lambda^2V^*$ be spanned by the two-subset generators containing e. The saved module retraction is

$$
Q_2\twoheadrightarrow U_e\otimes A_e,
\tag{14}
$$

along (8), split by the evident inclusion. It is well-defined because a term of the relation in (2) consists of two disjoint exterior supports. Such a term cannot have both its module generator and its coefficient generator containing e.

Choose a nonzero generator $u\in U_e$, and project the free coefficient algebra further onto $U(L)=\mathrm T(x,y)$. The image of $Q_2I^2$ under (14) lies in

$$
U_e\otimes U(L)I_e^2.
$$

But the image of $ub_d$ is the literal tensor $u\otimes b_d$, which does not lie in this subspace by (12). Therefore

$$
\boxed{ub_d\notin Q_2I^2\qquad(d\ge2).}
\tag{15}
$$

In particular, for every internal-degree cutoff r,

$$
Q_2\mathfrak h_{\ge r}\not\subseteq Q_2I^2.
\tag{16}
$$

There cannot be a function $n(r)\to\infty$ satisfying the proposed conversion

$$
Q_2\mathfrak h_{\ge r}\subseteq Q_2I^{n(r)}
\quad\text{for all sufficiently large r}.
\tag{17}
$$

It already fails when the requested augmentation order reaches two. This is a restriction on the actual module and its actual action, without introducing an auxiliary model.

Equations (13)–(17) concern internal commutator degree. They do not identify the $r$-th transgression with $\mathfrak h_r$ and do not claim that any particular $G_r$ violates an upper containment. They show that one proposed algebraic route from high internal degree to the separated filtration (5) is unavailable. A page-to-filtration bridge would need more than internal degree.

## Actual failure of finite generation over B

The same structure prevents a direct B-noetherian or finite-generator argument. By (9)–(11), $\mathfrak h/[\mathfrak h,\mathfrak h]$ has nonzero components in every degree $d\ge2$. The algebra B surjects onto

$$
\operatorname{Sym}\bigl(\mathfrak h/[\mathfrak h,\mathfrak h]\bigr),
\tag{18}
$$

a polynomial algebra on infinitely many independent generators. The ideals generated by successively more of these generators form a strictly ascending chain. Thus B is neither right nor left noetherian.

There is also a direct module statement, not merely a missing ring hypothesis. Passing (14) to coinvariants gives a surjection

$$
\boxed{
Q_2/Q_2I\twoheadrightarrow U_e\otimes\operatorname{Sym}(W_e).
}
\tag{19}
$$

The right side is infinite-dimensional over $\mathbb C$. Therefore

$$
\boxed{Q_2\text{ is not finitely generated as a right B-module}.}
\tag{20}
$$

A finite set of B-generators would span $Q_2/Q_2I$ over the field, contradicting (19). The presentation (2) still makes $Q_2$ finitely generated over A. Those are different base algebras.

For comparison, its full coinvariant module is the explicit finitely generated S-module

$$
Q_2/Q_2I
\cong\operatorname{coker}\left[
S(-1)\otimes\Lambda^{q+2}V^*
\longrightarrow S\otimes\Lambda^2V^*
\right].
\tag{21}
$$

Thus S-finite generation is retained, while B-finite generation fails. The latter failure does not remove S-finite generation of $G_2$, and the former does not impose an ascending-chain condition on its descending submodules $G_r$.

## A legitimate separated target still needs a map

There is a quantitative homological filtration for which separation is valid. Define

$$
\mathcal T_n=
\operatorname{im}\left[
\operatorname{Tor}_2^B(Q_2I^n,\mathbb C)
\longrightarrow\operatorname{Tor}_2^B(Q_2,\mathbb C)
\right].
\tag{22}
$$

These images descend as n grows. In the normalized bar complex, the term computing homological degree two from the first module is

$$
Q_2I^n\otimes I\otimes I.
$$

By (6), its internal degree is at least $2n+4$. The bar differential preserves internal degree, so

$$
(\mathcal T_n)_d=0\quad(d<2n+4),
\qquad
\boxed{\bigcap_n\mathcal T_n=0.}
\tag{23}
$$

Through the saved quadratic-dual identification, $\operatorname{Tor}_2^B(Q_2,\mathbb C)$ is the stable first-wall defect, up to the stated grading and determinant conventions. If actual higher compatibility forced every stable defect class into all the images (22), equation (23) would prove the desired vanishing.

No such implication is established. In particular (3) is a lower containment in a different module, while (13)–(17) rule out obtaining the required map simply by replacing high internal commutator degree with high I-adic order. The actual higher compatibility and an upper degree bound on $G_r$ remain unresolved.
