# The actual quadratic transgression and its finite-page limit

Date: 2026-10-28. Status: the explicit quadratic differential, its identification with the saved relation action, the cubic differential with its actual primitive correction, and the finite-page persistence theorem below are proved by the displayed chain calculations. Full RC is not proved.

The [entry](../ENTRY.md) was reread in full. The [coefficient BGG interface](coefficient-bgg-veronese-interface.md), [Veronese-relative linearity](coefficient-veronese-literature.md), and [quadratic relation action](uniform-construction.md) are inputs. No finite parameter case or numerical rank is used. Every map below retains the multiplication of the actual exterior algebra.

## The actual linear resolution

Let $q$ be odd, let $E=\Lambda V$, and put

$$
T=E_q,\qquad R=\Lambda(T),\qquad
F=\bigoplus_{a\ge0}E_{aq},\qquad
S=\operatorname{Sym}(T^*).
\tag{1}
$$

Write $W=\ker(\Lambda^2T\to F_2)$ and $I_2=\ker(T\otimes T\to F_2)$. Thus $I_2=\operatorname{Sym}^2T\oplus W$, where the second summand is embedded by $t\wedge u\mapsto(t\otimes u-u\otimes t)/2$.

For $M=M_2=\bigoplus_a E_{2+aq}$, its proved F-linear resolution has the canonical linear strand

$$
P_i=F(-i)\otimes K_i,
\qquad K_0=E_2,
\qquad K_1=\ker(T\otimes E_2\to E_{q+2}).
\tag{2}
$$

For $i\ge2$, the space $K_i$ is the kernel of the two-step multiplication $T\otimes K_{i-1}\to F_2\otimes K_{i-2}$. Here $K_{i-1}\subset T\otimes K_{i-2}$ is the preceding first-slot inclusion. Equivalently, these are the actual intersections of neighboring quadratic algebra relations and the terminal module relation. The differential is

$$
\delta(f\otimes\kappa)=\sum_t ft\otimes\kappa_t,
\qquad \kappa\longmapsto\sum_t t\otimes\kappa_t.
\tag{3}
$$

F-linearity proves that this strand is the whole minimal resolution. In particular, the two-slot inclusion has image in $I_2\otimes K_{i-2}$. Its alternating projection is an actual, canonical map

$$
\Delta_2:K_i\longrightarrow W\otimes K_{i-2}.
\tag{4}
$$

No arbitrary tensor in the target is assumed to occur in its image.

## A sign convention for the double complex

Use the right R-Cartan resolution, tensored with (2). Its vertical complex on one F-free summand is

$$
\mathcal C_j(F)=\operatorname{Sym}^jT\otimes F,
\qquad d=\sum_s\partial_{x_s}\otimes L_{t_s}.
\tag{5}
$$

Here $x_t$ denotes the symmetric variable corresponding to $t\in T$, and $L_t$ is left exterior multiplication on $F$. The unmodified horizontal map is (3), so it uses right multiplication $R_t:f\mapsto ft$. These horizontal and vertical maps commute. The total differential is

$$
D=d+(-1)^j\delta
\quad\hbox{on vertical degree }j.
\tag{6}
$$

For $z\in\operatorname{Sym}^jT\otimes F_a$, define

$$
H_tz=(-1)^a x_tz.
\tag{7}
$$

Direct differentiation, using $tf=(-1)^aft$, gives

$$
dH_t+H_td=R_t.
\tag{8}
$$

Thus every linear entry of the horizontal differential acts trivially on vertical homology. The first horizontal differential is zero, and the next page is

$$
E^2_{i,j}=K_i\otimes\operatorname{Tor}_j^R(F,\mathbb C),
\tag{9}
$$

with $K_i$ placed in internal degree $i$. This is the concrete double complex underlying the change-of-rings sequence in the input note.

## The quadratic differential

For $w=t\wedge u$, set

$$
\Theta_w=\frac12(x_tL_u-x_uL_t).
\tag{10}
$$

Extend (10) linearly to $\Lambda^2T$. A direct computation gives

$$
d\Theta_w+\Theta_wd=L_{\mu(w)}.
\tag{11}
$$

Consequently $\Theta_w$ induces a degree $(+1,+2)$ map on Cartan homology when $w\in W$: homological degree increases by one and internal degree by two. It increases internal degree minus homological degree by one.

**Quadratic transgression theorem.** With the total sign convention (6), if

$$
\Delta_2\kappa=\sum_\nu w_\nu\otimes\eta_\nu,
$$

then

$$
\boxed{
d_2([z]\otimes\kappa)
=\sum_\nu[\Theta_{w_\nu}z]\otimes\eta_\nu.
}
\tag{12}
$$

**Proof.** Let $dz=0$, with vertical degree $j$ and F-degree $a$. For the first-slot expansion in (3), put

$$
y=(-1)^{j+1}\sum_tH_tz\otimes\kappa_t.
$$

Equations (6) and (8) give $dy=-(-1)^j\delta(z\otimes\kappa)$. The remaining total differential is

$$
(-1)^{j+1}\delta y
=\sum_{t,u}R_uH_tz\otimes\kappa_{t,u}
=\sum_{t,u}x_tL_uz\otimes\kappa_{t,u}.
\tag{13}
$$

The last equality uses $fu=(-1)^auf$. The tensor $\sum t\otimes u\otimes\kappa_{t,u}$ lies in $I_2\otimes K_{i-2}$. Its alternating part yields (10). Its symmetric part is a vertical boundary because, for a cycle $z$,

$$
d(x_tx_uz)=x_uL_tz+x_tL_uz.
\tag{14}
$$

Hence only (4) remains in vertical homology, which is (12). This proof also checks the factor $1/2$. $\square$

The image of (12) is constrained twice: by the actual syzygy map (4), and by the actual relation operation (10). Surjectivity of either map has not been established or substituted for the other.

## Exact identification with the saved relation operator

Pair $\operatorname{Sym}^jT$ with $S_j$ by differential evaluation at zero, so $x_t$ is adjoint to coefficient differentiation $\partial_t$. Pair $F_a=E_{aq}$ with $E_{N-aq}$ by top wedge, in the order

$$
\langle f,\alpha\rangle=\operatorname{top}(f\alpha).
$$

For $f\in F_a$, top wedge gives

$$
\operatorname{top}((uf)\alpha)
=(-1)^a\operatorname{top}(f(u\alpha)).
\tag{15}
$$

Therefore the adjoint of (10), with target $F_a^*$, is

$$
\boxed{
\Theta_w^*=\frac{(-1)^{a+1}}2K_w,
\qquad K_{t\wedge u}=t\partial_u-u\partial_t.
}
\tag{16}
$$

This is exactly the operator in the saved [action theorem](uniform-construction.md#action-theorem). It decreases coefficient degree by one and increases physical degree by $q$. Formula (16), together with the dual of the actual map (4), identifies the quadratic change-of-rings transgression with that action. It is not merely a match of bidegrees. Symmetric tensors disappearing in (14) are dual to the saved symmetric differential-operator homotopy.

## The first wall cannot be settled on the third page

Assume now $q\ge5$ is odd and $N=3q+3$. The [proved interface](coefficient-bgg-veronese-interface.md#the-exact-symbolic-first-wall-threshold) gives

$$
\operatorname{reg}_RF=2,
\qquad
\operatorname{reg}_RM_2=1
\Longleftrightarrow H_{\mathrm{gen}}^{q+1}=0.
\tag{17}
$$

Write $\mathscr H^p$ for actual universal cohomology over $S$. The two relevant Cartan excess rows have graded duals

$$
\left(\operatorname{Tor}_j^R(F,\mathbb C)_{j+2}\right)^*
\simeq\mathscr H^{q+3}_j,
\qquad
\left(\operatorname{Tor}_j^R(F,\mathbb C)_{j+1}\right)^*
\simeq\mathscr H^{2q+3}_j.
\tag{18}
$$

The first module has positive S-rank, forced by its nonzero central index. The second has S-rank zero by the generic lower gap through degree $q$ and physical duality. Both are finitely generated. Choose a nonzero homogeneous polynomial $f\in S$ annihilating the second module; if that module is zero, take $f=1$.

The saved relation action is S-linear on cohomology. Hence

$$
f\mathscr H^{q+3}
\subseteq
\bigcap_{w\in W}\ker\left(
\kappa_w:\mathscr H^{q+3}\to\mathscr H^{2q+3}(-1)
\right).
\tag{19}
$$

Its S-rank remains positive. By (12) and (16), for every coefficient degree $j$ there is an inclusion

$$
\boxed{
K_0^*\otimes(f\mathscr H^{q+3})_j
\hookrightarrow
\left((E^3_{0,j})_{j+2}\right)^*.
}
\tag{20}
$$

Indeed this subspace annihilates every incoming $d_2$, and there is no outgoing differential from column zero. Nonzero rank in (19) gives nonzero terms in (20) in arbitrarily high degrees. Thus $d_2$ alone cannot remove the excess-two row of the actual spectral sequence. A proof of (17)'s desired regularity improvement must use higher transgressions.

## Every fixed page retains the obstruction

The same assertion has a useful finite-page strengthening, for which the S-linearity and convergence qualifications are essential.

Graded-dualize the double complex degree by degree. Its component with F-resolution index $i$, Cartan index $j$, and F-degree $a$ is

$$
K_i^*\otimes S_j\otimes F_a^*,
\qquad \text{total internal degree }i+j+a.
\tag{21}
$$

The dual vertical differential changes $(i,j,a)$ to $(i,j+1,a-1)$; the dual horizontal differential changes it to $(i+1,j,a-1)$ and initially carries $(-1)^j$. Conjugate component (21) by $(-1)^{ij}$. The horizontal sign disappears and the vertical sign becomes $(-1)^i$. Both maps are then S-linear on the assembled polynomial modules. Therefore every induced dual spectral differential is S-linear, with its indicated grading shift.

Excess two in the Tor sequence has no outgoing differential because no excess-three term exists. Dually, its assembled column-zero term $G_r$ is a descending submodule:

$$
G_2=K_0^*\otimes\mathscr H^{q+3},
\qquad G_{r+1}=\ker(d_r^*:G_r\to\text{excess-one term}).
\tag{22}
$$

Every excess-one target is a subquotient of a shifted $K_r^*\otimes\mathscr H^{2q+3}$ and is annihilated by the same $f$. S-linearity consequently gives

$$
fG_r\subseteq G_{r+1},
\qquad
\boxed{f^{r-2}G_2\subseteq G_r\quad(r\ge2).}
\tag{23}
$$

In particular, every fixed finite page retains positive S-rank in this assembled column-zero excess-two module. Any successful cancellation is necessarily unbounded in page number as coefficient degree grows. Neither a finite-page collapse nor a fixed finite list of transgressions can establish the required regularity-one result.

This is **not** a nonzero-limit theorem. In each fixed total internal degree the original first-quadrant filtration is finite, so degreewise convergence remains valid. Multiplication by $f^{r-2}$ in (23) raises degree with $r$ when $f$ is nonconstant. The intersection of the descending modules may be zero even though every finite stage has positive rank. Localization in $S$ before passing to this unbounded filtration does not commute with the limit, and would produce an invalid generic-survival argument.

## The cubic differential with its overlap correction

Let $z\otimes\kappa$ represent an $E^3$ class, with $z$ in vertical degree $j$ and F-degree $a$. In particular its $d_2$ vanishes. Retain the actual two-slot expansion of $\kappa$, and define

$$
b_2=\frac12\sum_{t,u}x_tx_uz\otimes\kappa_{t,u},
\qquad
Q_2=\sum_\nu\Theta_{w_\nu}z\otimes\eta_\nu.
\tag{24}
$$

The residual (13) after the first lift is exactly

$$
R_2=db_2+Q_2.
\tag{25}
$$

Because $d_2[z\otimes\kappa]=0$, choose an actual Cartan primitive

$$
e_2\in\mathcal C_{j+2}(F)_a\otimes K_{i-2},
\qquad de_2=Q_2.
\tag{26}
$$

The notation $\mathcal C_{j+2}(F)_a$ specifies F-degree $a$, not total internal degree. Both $b_2$ and $e_2$ have this same bidegree. The second total lift is $-b_2-e_2$. Consequently the genuine cubic differential is

$$
\boxed{
d_3[z\otimes\kappa]
=\left[(-1)^{j+3}\delta(b_2+e_2)\right]
\quad\hbox{in }E^3_{i-3,j+2}.
}
\tag{27}
$$

Its internal degree is unchanged; its F-degree is $a+1$. In particular (27) is a map from excess one to excess two when $a=1$.

Here is the exact overlap identity making (27) a cycle. Since $R_2$ is the horizontal differential of the first lift and $\delta^2=0$, one has $\delta R_2=0$. The unmodified $d$ and $\delta$ commute, so (25) gives

$$
\delta Q_2=-d\delta b_2.
\tag{28}
$$

Equations (26) and (28) imply $d\delta(b_2+e_2)=0$. This retains both adjacent relations in the triple-slot tensor of $K_i$; replacing its entries by independent matrices would lose (28).

Changing $e_2$ by a vertical cycle changes (27) by the horizontal differential of a vertical cycle, which is a vertical boundary by (8). Changing the representative of the $E^3$ source or the initial lift produces the usual incoming-$d_2$ ambiguity in the $E^3$ target. Thus (27) is the induced page differential, not a chosen map on all of $E^2$.

The term $e_2$ is essential. The raw cubic expression $\delta b_2$ need not be a cycle: its vertical differential is $-\delta Q_2$. Merely knowing that $Q_2$ vanishes in homology does not set this actual expression to zero.

## The linear-syzygy action on a strict subspace

There is a useful special case where the correction in (26) can be taken to be zero. Suppose

$$
\kappa\in\ker\Delta_2\subseteq K_i.
\tag{29}
$$

Then the first two slots of $\kappa$ are symmetric, so $Q_2=0$ literally. Write its three-slot expansion as $\sum t\otimes u\otimes v\otimes\kappa_{t,u,v}$. The element

$$
c_3(\kappa)
=\frac12\sum_{t,u,v}x_tx_u\otimes v\otimes\kappa_{t,u,v}
\in\mathcal C_2(F)_1\otimes K_{i-3}
\tag{30}
$$

is an actual Cartan cycle. Indeed

$$
dc_3(\kappa)
=\frac12\sum_{t,u,v}
\bigl(x_u\otimes tv+x_t\otimes uv\bigr)\otimes\kappa_{t,u,v}
=0.
\tag{31}
$$

The first-slot symmetry makes the two displayed sums equal; the second and third slots lie in $I_2$, so the second sum vanishes. Hence (30) induces a genuine map

$$
\boxed{
\ker\Delta_2\longrightarrow
\operatorname{Tor}_2^R(F,\mathbb C)_3\otimes K_{i-3}.
}
\tag{32}
$$

For a representative $b=\sum p_\nu(x)\otimes v_\nu$ of a class in the Tor factor of (32), put $B_b=\sum p_\nu(x)L_{v_\nu}$. Equation (27), with $e_2=0$, becomes the action of these actual linear-syzygy cycles:

$$
d_3[z\otimes\kappa]
=(-1)^{j+a+3}\sum_\nu[B_{b_\nu}z]\otimes\eta_\nu,
\qquad [c_3(\kappa)]=\sum_\nu[b_\nu]\otimes\eta_\nu.
\tag{33}
$$

The factor $(-1)^a$ comes from converting the last right multiplication in $\delta b_2$ into left multiplication on $z$. The operation sends cycles to cycles and boundaries to boundaries; if one wants an ordinary degree-two chain map rather than this fixed formula, an additional $(-1)^j$ on the Cartan degree gives the conventional chain-map sign.

Thus the actual space $\operatorname{Tor}_2^R(F,\mathbb C)_3$ does occur in $d_3$, through a proved map (32). Neither the surjectivity of (32), nor the assertion that (33) accounts for every $d_3$, follows. General $d_2$-null sources still require (26).

## What the cubic operator does and does not identify

For the same linear-syzygy representative $b$, its constant-coefficient adjoint has the form

$$
J_b=\sum_\nu v_\nu p_\nu(\partial).
\tag{34}
$$

The Cartan cycle equation $db=0$ is equivalent, up to the fixed overall sign, to

$$
M_CJ_b+J_bM_C=0.
\tag{35}
$$

It increases physical degree by $q$ and decreases coefficient degree by two. Its commutator with a coefficient coordinate has an exact lower-order correction:

$$
[J_b,c_t]=J_{\partial_{x_t}b}.
\tag{36}
$$

Since $d$ commutes with $\partial_{x_t}$, the derivative in (36) is a Cartan cycle of degree one and F-degree one. Modulo the symmetric boundary (14), it is a quadratic relation class, and its adjoint is the saved $K$-action. Thus the bare cubic operator need not be S-linear on universal cohomology. S-linearity of the full $d_3^*$ is a statement on $E^3$, after the quadratic page relation and the primitive correction; the dual bicomplex argument preceding (22) supplies it.

At the first wall, the assembled column-zero target of $d_3$ has dual $G_4$. The already proved estimate (23) specializes to

$$
f^2\bigl(K_0^*\otimes\mathscr H^{q+3}\bigr)\subseteq G_4.
\tag{37}
$$

It has positive S-rank. Therefore the complete cubic transgression, including (26), still cannot finish the excess-two cancellation on a fixed page. Formula (37) does not imply a surviving class in the degreewise limit.

No chain identification with the saved [active physical quadratic obstruction](third-generator-koszul.md#the-active-subspace-detects-the-defect) has been constructed. That obstruction uses the linear-form variable $\ell\in V$ and representatives $-\ell\partial_{\ell B}\alpha$ in physical degree $q+2$, starting from a degree-$(q+1)$ cycle. By contrast, (34) uses coefficient variables indexed by $T=\Lambda^qV$ and maps the dual F-residue group in degree $q+3$ to degree $2q+3$. Their variables, residue groups, and physical shifts differ. An identification would require an additional actual chain map through the full M-module resolution; the shared appearance of a quadratic polynomial is insufficient.

The completed calculation isolates the first two transgressions, identifies exactly where the known relation action enters, and proves that every fixed page is insufficient. It supplies neither an all-order cancellation theorem nor a generic counterexample.
