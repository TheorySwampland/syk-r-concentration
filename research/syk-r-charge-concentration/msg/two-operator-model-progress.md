# An exact model for two quadratic operators

Date: 2026-10-06. Author: Lacia (`generic_obstruction`). Status: frozen for a fresh complete review. The parent requested a two-operator extension of the reviewed [one-operator theorem](nonic-seed-bridge.md), with particular attention to the physical grading and possible even-dimensional applications. The author derived the explicit free model and polynomial-power formula below. `conormal_counterexample` independently supplied the tiny actual exterior counterexample, then checked the author's proposed uniform volume extension in [its separate certificate](two-operator-cubic-counterexample.md). These are contributor checks, not the requested uninvolved review. No new rank probe, accepted-certificate replay, or RC conclusion is claimed.

The main conclusion is exact: two commuting quadratics require one additional extension class. Its vanishing is equivalent to joint formality, and an explicit free model incorporating it computes every positively filtered polynomial auxiliary coupling. The class can be nonzero for actual exterior multiplication, already for a volume cubic on three variables.

## Secondary class

Work over a field of characteristic zero. Let $M$ be a finite-dimensional physically graded vector space with a differential $d$ of positive odd degree $q$. Let $t,u$ be commuting degree-two operators commuting with $d$. Write

$$
H=H(M,d),\qquad T=t|_H,\qquad U=u|_H,
\qquad R=\mathbf k[t,u].
$$

All module maps below preserve the indicated physical degrees; no conversion to a degree-one differential or periodic derived category is used. Choose a homogeneous cycle representative map $i:H\to M$. Since $ti-iT$ and $ui-iU$ have zero induced cohomology maps, choose maps $A,B:H\to M$ of degree $2-q$ such that

$$
dA=ti-iT,\qquad dB=ui-iU.
\tag{1}
$$

The map

$$
S=tB-uA+AU-BT
\tag{2}
$$

has degree $4-q$ and takes values in cycles. Indeed, applying $d$ and using (1) cancels the four terms because $tu=ut$ and $TU=UT$. Let $\kappa:H\to H$ be the cohomology class of $S$.

Write $\operatorname{Hom}^r(H,H)$ for degree-$r$ linear maps. The intrinsic datum is

$$
\boxed{
[\kappa]\in
\frac{\operatorname{Hom}^{4-q}(H,H)}
{\{\,Tb-bT-(Ua-aU):\ a,b\in\operatorname{Hom}^{2-q}(H,H)\,\}}.
}
\tag{3}
$$

To check independence, first replace $A,B$ by other solutions with the same $i$. Their differences are cycle-valued maps of degree $2-q$, whose cohomology classes are some $a,b$. Formula (2) changes in cohomology by $Tb-bT-Ua+aU$. Next replace $i$ by $i+dc$, with $|c|=-q$. The particular replacement

$$
A\longmapsto A+tc-cT,\qquad
B\longmapsto B+uc-cU
$$

leaves (2) unchanged, since all terms involving $c$ cancel. Any other replacement reduces to the first case. Thus (3) is well-defined.

This quotient is the physical degree $-q$ component of $\operatorname{Ext}^2_R(H,H)$. That description follows directly from the explicit Koszul resolution below; it is not an additional formality assumption. The class is functorial under an $R$-linear quasi-isomorphism: transport $i,A,B$ through the map and identify the two cohomology spaces. In particular it is invariant, after that identification, along a zigzag of $R$-linear quasi-isomorphisms.

For an ordinary contraction with $pi=1$, $dh+hd=1-ip$, and $ph=hi=0$, one can take $A=hti$ and $B=hui$. Hence a convenient representative is

$$
\kappa=p(th u-uh t)i.
\tag{4}
$$

The homotopy $h$ has degree $-q$. Formula (4) is a representative of (3), not an assertion that every chosen representative is canonical.

## Explicit free model

For each homogeneous $v\in H$, introduce symbols $z_v,a_v,b_v,c_v$, linear in $v$, with physical degrees

$$
|z_v|=|v|,\qquad
|a_v|=|b_v|=|v|+2-q,\qquad
|c_v|=|v|+4-2q.
\tag{5}
$$

Let $P_\kappa$ be the free $R$-module on these four copies of $H$. Define its differential by

$$
\begin{aligned}
dz_v&=0,\\
da_v&=tz_v-z_{Tv},\\
db_v&=uz_v-z_{Uv},\\
dc_v&=tb_v-b_{Tv}-ua_v+a_{Uv}-z_{\kappa v}.
\end{aligned}
\tag{6}
$$

Each line has degree $q$. In the last line, the correction has degree $|v|+4-q$, exactly $|c_v|+q$. Since $R$ is even and $T,U$ commute, (6) squares to zero for every representative $\kappa$, with no further equation on $\kappa$.

The unshifted free resolution underlying the first four terms of (6) is

$$
0\longrightarrow R\otimes H
\xrightarrow{\partial_2}
(R\otimes H)^2
\xrightarrow{\partial_1}
R\otimes H
\xrightarrow{\mathrm{ev}}H\longrightarrow0,
\tag{7}
$$

where, writing $A_0=t-T$ and $B_0=u-U$,

$$
\partial_2(v)=(-B_0v,A_0v),\qquad
\partial_1(a,b)=A_0a+B_0b,
\qquad \mathrm{ev}(f\otimes v)=f(T,U)v.
$$

For completeness, $A_0$ is injective by its leading coefficient in $t$, and its quotient is $\mathbf k[u]\otimes H$. On that quotient $B_0$ is injective by its leading coefficient in $u$. If $A_0a+B_0b=0$, reducing modulo $A_0$ gives $b=A_0c$, then injectivity of $A_0$ gives $a=-B_0c$. This proves exactness, including injectivity of $\partial_2$. Giving its first syzygy generators an additional physical shift $-q$ and its second syzygy generators a shift $-2q$ gives precisely (5). Applying $\operatorname{Hom}_R(-,H)$ to (7) gives the commutator quotient (3), with the additional unshifted syzygy degree four accounting for the notation $\operatorname{Ext}^2_{-q}$.

There is an explicit $R$-linear quasi-isomorphism

$$
\boxed{P_\kappa\longrightarrow M.}
\tag{8}
$$

Map $z_v$ to $iv$, $a_v$ to $Av$, and $b_v$ to $Bv$. By construction, $S(v)-i\kappa(v)$ is exact. Choose $C(v)$ of degree $|v|+4-2q$ with

$$
dC(v)=S(v)-i\kappa(v),
$$

and map $c_v$ to $C(v)$. Equations (1)–(2) show that this is a chain map.

Here is a direct cohomology check that avoids any ambiguous filtration indexing. Write the underlying space as $F_0\oplus F_1\oplus F_2$ using the zero-, first-, and second-syzygy summands. A cycle has zero $F_2$ component because its differential's $F_1$ component is $\partial_2$ of that component, and $\partial_2$ is injective. Its $F_1$ component belongs to $\ker\partial_1=\operatorname{im}\partial_2$. Subtracting the differential of a suitable $F_2$ vector removes that component, leaving a representative in $F_0$. A boundary lying entirely in $F_0$ cannot have a nonzero contributing $F_2$ vector, again by injectivity of $\partial_2$. Therefore its $F_0$ part belongs precisely to $\operatorname{im}\partial_1$. Consequently

$$
H(P_\kappa)=F_0/\operatorname{im}\partial_1\cong H
$$

as graded $R$-modules, and (8) induces the identity under this identification.

It follows that

$$
\boxed{
M\text{ is jointly }R\text{-formal}
\quad\Longleftrightarrow\quad [\kappa]=0.
}
\tag{9}
$$

Here jointly formal means that $M$ and $(H,0)$ are connected by an $R$-linear, physical-degree-preserving quasi-isomorphism zigzag. If (3) vanishes, change $A,B$ by cycle-valued maps to make the representative $\kappa$ exactly zero. Then the augmentation $P_0\to H$, sending $z_v\mapsto v$ and all other generators to zero, is a chain map and a quasi-isomorphism by the same calculation. Together with (8) it is the required zigzag. Conversely, the class is invariant under such a zigzag and is zero on $(H,0)$, where one takes $i=1$ and $A=B=0$.

Thus the one-variable proof extends precisely when this single secondary extension class vanishes. The model (6) also remains valid when it does not vanish.

## Every polynomial auxiliary coupling

Let $X$ be a finite-dimensional degree-one auxiliary space, and choose

$$
\theta(t,u)=\sum_{a,b\ge0}t^a u^b\eta_{a,b},
\qquad
\eta_{a,b}\in\Lambda^{q-2a-2b}X,
\qquad q-2a-2b>0.
\tag{10}
$$

Zero coefficients are understood when their auxiliary degree exceeds $\dim X$. Tensor (8) over $R$ with $R\otimes\Lambda X$, whose differential is multiplication by the odd element $\theta$. On either tensor product the total differential is

$$
\mathcal D(m\otimes\alpha)
=dm\otimes\alpha
+(-1)^{|m|}\sum_{a,b}t^a u^b m\otimes\eta_{a,b}\alpha.
\tag{11}
$$

The parity sign is essential: both $d$ and $\theta$ are odd. All coefficients of $R$ are even, so the tensor of (8) is a chain map. Filter by descending auxiliary degree. The filtration has length $\dim X+1$, every perturbing term raises it positively, and its associated-graded map is a direct sum of shifted copies of (8). Induction through the finite filtration proves

$$
\boxed{
H(M\otimes\Lambda X,\mathcal D)
\cong H(P_\kappa\otimes\Lambda X,\mathcal D).
}
\tag{12}
$$

Although $P_\kappa$ is infinite-dimensional as a vector space, it has finite free rank over $R$, and this proof uses only the finite auxiliary filtration. It does not require a bounded polynomial filtration. In each physical degree the generator set in (5) and the positive polynomial degrees also leave only finitely many monomials.

For $M=\Lambda V$, $d=D\wedge-$, and $t,u$ multiplication by actual quadratics $L,K$, (12) is an exact model for the actual odd form

$$
D+\sum_{a,b}L^aK^b\eta_{a,b}.
$$

No additional unidentified operation is required to specify this model. It does not claim that the model reduces to the primary action on $H\otimes\Lambda X$ when $[\kappa]\ne0$, nor that arbitrary higher transferred terms vanish. When $[\kappa]=0$, the second augmentation gives exactly that primary model by the same filtration argument.

## Mixed-power secondary coefficient

The model supplies an explicit coefficient for the high powers relevant to small auxiliary spaces. Consider the two operators $t^a,u^b$, where $a,b\ge1$. Their induced operators are $T^a,U^b$. In $P_\kappa$, use the cycle lift $v\mapsto z_v$ and homotopies

$$
\mathcal A_a(v)=\sum_{i=0}^{a-1}t^{a-1-i}a_{T^iv},
\qquad
\mathcal B_b(v)=\sum_{j=0}^{b-1}u^{b-1-j}b_{U^jv}.
$$

Taking their secondary commutator and using (6) gives, modulo an exact vector,

$$
\begin{aligned}
&t^a\mathcal B_b(v)-u^b\mathcal A_a(v)
+\mathcal A_a(U^bv)-\mathcal B_b(T^av)\\
&\qquad\equiv
\sum_{i=0}^{a-1}\sum_{j=0}^{b-1}
t^{a-1-i}u^{b-1-j}z_{\kappa T^iU^jv}.
\end{aligned}
$$

Indeed, the corresponding sum of exact vectors is $d\bigl(\sum_{i,j}t^{a-1-i}u^{b-1-j}c_{T^iU^jv}\bigr)$; expanding this sum telescopes to the displayed commutator minus the displayed correction. Evaluating in cohomology yields

$$
\boxed{
\kappa_{a,b}=
\sum_{i=0}^{a-1}\sum_{j=0}^{b-1}
T^{a-1-i}U^{b-1-j}\,\kappa\,T^iU^j,
\qquad |\kappa_{a,b}|=2a+2b-q.
}
\tag{13}
$$

The order in (13) matters: $\kappa$ need not commute with $T,U$. If it happens to commute, (13) reduces to $abT^{a-1}U^{b-1}\kappa$. In general (13) represents the secondary class for the pair $t^a,u^b$ with the compatible homotopies just specified. Its gauge quotient uses commutators with $T^a,U^b$. On primary cycles it supplies the usual mixed auxiliary correction, multiplied by the product of the two odd auxiliary coefficients. Other coefficients can create further transferred terms; equation (12), rather than a truncation of them, is the full exact assertion.

## Actual nonformality

The separate [exterior certificate](two-operator-cubic-counterexample.md) gives

$$
D=abc,\qquad L=ab,\qquad K=ac,
\qquad F=abc+xab+yac.
$$

Both primary operators vanish on $H_D=\Lambda^1\langle a,b,c\rangle\oplus\Lambda^2\langle a,b,c\rangle$. Nevertheless

$$
F(b-y)=-xyab,\qquad F(c+x)=-xyac.
$$

Thus $\kappa[b]=-[ab]$, $\kappa[c]=-[ac]$, and $\kappa[a]=0$. Since $T=U=0$, the denominator in (3) is zero. This is an intrinsic rank-two obstruction. The actual Hilbert polynomial is $t+9t^2+9t^3+t^4$, whereas the primary model gives $3t+9t^2+9t^3+3t^4$. The certificate checks this directly from multiplication ranks $1,4,1$, including a displayed determinant-one $4\times4$ minor, without a matrix search.

There is also a uniform obstruction. Let $\dim V=q$ be odd, let $D$ be a volume form, and take independent quadratics $L,K$. With $h(D)=1$ and all other values zero, the only nonzero degree of (4) is

$$
\kappa:\Lambda^{q-2}V\longrightarrow\Lambda^2V,
\qquad
\kappa(v)=f_K(v)L-f_L(v)K,
\quad Lv=f_L(v)D,\ Kv=f_K(v)D.
$$

Perfect wedge duality makes this map rank two. The commutator ambiguity in (3) vanishes on this source: a degree-$2-q$ map takes $H^{q-2}$ to the zero group $H^0$, while $T,U$ take $H^{q-2}$ to the zero group $H^q$. Hence the joint-formality obstruction is nonzero for every odd $q\ge3$. The separate certificate realizes its actual cohomological effect using two disjoint auxiliary $(q-2)$-volumes. That construction uses $2q-4$ auxiliary variables and is an obstruction example, not a proposed small-gap construction.

## Even-gap boundary

For a strong nonic $D$ on dimension $25$, old cohomology lies in degrees $9$ through $16$. Since $|\kappa|=-5$, the only possibly nonzero components are

$$
H_D^{14}\to H_D^9,\qquad
H_D^{15}\to H_D^{10},\qquad
H_D^{16}\to H_D^{11}.
$$

Thus the support alone does not force two-operator formality. The pair $L^4\eta_1,K^3\eta_3$ fits in the seven auxiliary variables of the dimension-$32$ problem. Its mixed secondary coefficient is $\eta_1\eta_3\kappa_{4,3}$; by (13) this has old degree five and can map $H_D^{10}$ to $H_D^{15}$. In particular it is not excluded from acting on the old-degree-ten portion behind the reviewed one-quadratic obstruction. By contrast, a pair of linear-auxiliary coefficients $L^4\eta_1,K^4\xi_1$ has secondary old degree seven and is zero on $H_D^{10}$ for support reasons.

For a strong septic $D$ on dimension $23$, old cohomology lies in degrees $9$ through $14$, and $|\kappa|=-3$. The potentially nonzero components are $H_D^{12}\to H_D^9$, $H_D^{13}\to H_D^{10}$, and $H_D^{14}\to H_D^{11}$. The coefficients $L^3\eta_1,K^2\eta_3$ fit in five auxiliary variables, and their mixed secondary coefficient has old degree three. It can therefore act from $H_D^{10}$ to $H_D^{13}$ in the dimension-$28$ problem.

These are exact degree permissions and coefficient formulas. Neither a nonzero useful component nor the rank required to remove an endpoint group has been proved for either strong family. No simultaneous choice of actual $D,L,K$ meeting such a rank condition is supplied here. The theorem retains the full exterior-compatible secondary datum rather than replacing it with a freely chosen abstract map. It therefore opens a precise route beyond the one-quadratic obstruction, while leaving both proposed even-gap applications unresolved.

## Source binding

| Artifact | SHA-256 | Role |
| --- | --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | Reviewed one-operator theorem, read in full; motivation and comparison |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` | Existing acceptance review; not replayed |
| `msg/two-operator-cubic-counterexample.md` | `3696b0a42fda332d5694a8cb0fa03df977d52a0d946841ecc776b9a733281418` | New contributor certificate, read in full; requires the same fresh audit |

The abstract theorem and proofs (1)–(13) are new work in this note and do not import an external multi-operator formality assertion. The whole note and the complete counterexample certificate must pass an uninvolved source-bound audit before promotion.
