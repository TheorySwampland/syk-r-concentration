# Hodge coefficient injection for the full forced branch

Date: 2026-10-27. Author: Lacia research team. Status: a uniform same-family witness for zero-image injection and vanishing of the full forced linear branch, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The coefficient family is enlarged from diagonal even forms to all primitive even forms of rotation weight zero. The odd coefficient remains primitive with rotation weights $\pm1$, in the real form required by compact positivity. On this same family, the actual multiplication map $(u,w)\mapsto C_\alpha u-C_\beta w$ is generically injective after removing the scalar $u=D$. Compact positivity then eliminates the entire full forced linear kernel. This does not automatically extend the existing diagonal reduction of arbitrary linear kernels to this enlarged coefficient family.

## Coefficient family

Let

\[
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=X\oplus Y,\quad \dim X=\dim Y=n,
\qquad E=\Lambda W,
\qquad D=L^s.
\]

Here $X,Y$ are the two eigenspaces of a compatible compact rotation $\mathsf J$, with eigenvalues $i,-i$. The symplectic form $L$ has bidegree $(1,1)$. Write

\[
E^{p,r}=\Lambda^pX\otimes\Lambda^rY,
\qquad P^{p,r}=\ker\Lambda_L\cap E^{p,r}.
\]

The group $\operatorname{GL}(X)$ acts on $Y$ contragrediently. For $p+r\le n$, the primitive space $P^{p,r}$ is irreducible, of highest weight $(1^p,0^{n-p-r},(-1)^r)$ and dimension

\[
\dim P^{p,r}=\binom np\binom nr-\binom n{p-1}\binom n{r-1}.
\tag{1}
\]

The column Pieri decomposition gives the multiplicity-free Lefschetz decomposition

\[
E^{p,r}=\bigoplus_{j=0}^{\min(p,r)}L^jP^{p-j,r-j}.
\tag{2}
\]

Take the actual coefficient spaces

\[
\mathcal A=P^{s+1,s+1},\qquad
\mathcal B_+=P^{s+2,s+1},\qquad
\mathcal B_-=P^{s+1,s+2}.
\tag{3}
\]

For an even coefficient $\alpha$ and odd coefficient $\eta$, define the existing primitive multiplication maps by

\[
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod D,
\qquad
\eta w\equiv L^{s-1}C_\eta(w)\pmod D.
\tag{4}
\]

Their target is $P_L^{2s+4}W$. The source spaces are $E^{2s}/\mathbb CD$ and $E^{2s-1}$, respectively. All coefficients in (4) are exterior forms, not independent matrices.

## Weightwise actual tensor

For $0\le\ell\le s$, put

\[
U_\ell=E^{s+\ell,s-\ell},\qquad
V_\ell=E^{s+\ell-1,s-\ell},\qquad
T_\ell=P^{s+\ell+2,s-\ell+2},
\tag{5}
\]

and replace $U_0$ by $U_0/\mathbb CD$. The actual bilinear tensor is

\[
\boxed{
(\mathcal A\oplus\mathcal B_+)\times(U_\ell\oplus V_\ell)
\longrightarrow T_\ell,
\qquad
((\alpha,\eta),(u,w))\longmapsto C_\alpha(u)-C_\eta(w).
}
\tag{6}
\]

**Lemma.** Every irreducible source summand in (2), after the scalar removal, couples nontrivially in (6).

Here is a direct construction. Let a source summand be represented by $L^r h$, where $h$ is primitive. In all the summands under consideration,

\[
0\le r\le s-1.
\tag{7}
\]

For $U_\ell$ with $\ell\ge1$ this follows from $r\le s-\ell$; for $U_0$ it follows by removing $L^s$; for $V_0$ it follows from $r\le s-1$; and for the other $V_\ell$ it again follows from $r\le s-\ell$.

The invariant tensor dual to (6) is exterior top pairing of a coefficient, $L^rh$, and a primitive test vector in $P^{s-\ell+2,s+\ell+2}$. Reserve $r$ Darboux pairs for the factor $L^r$. On the remaining $n-r$ pairs, assign each $X$ generator and its paired $Y$ generator to two different slots among the coefficient, $h$, and the test vector. The required $X$ and $Y$ counts are their prescribed bidegrees.

Such an assignment exists. Equivalently, one needs a nonnegative integral $3\times3$ matrix with zero diagonal and the prescribed row and column sums. The only nontrivial matching inequalities are that the sum of the two degrees of each slot is at most $n-r$. The largest slot has total degree $2s+4$, and (7) gives $2s+4\le n-r$. The other slots have smaller total degree. The total row and column sums are both $n-r$, so the integral matching criterion applies.

Choose the three resulting exterior monomials. No slot contains both generators of a Darboux pair, so all three forms are primitive. Their product uses every generator on the $n-r$ assigned pairs exactly once. Only the reserved pairs can contribute to the remaining $L^r$, giving a nonzero top coefficient. This proves activity for every source summand in (6), including the middle weight.

## Incidence estimate

Use invariant Hermitian metrics for the compact unitary group. By the lemma, the source Gram operator is positive on every irreducible source summand. Rescale the metrics on those pairwise inequivalent summands so that the source Gram is the identity.

Write

\[
a=\dim\mathcal A,\quad b=\dim\mathcal B_+,
\quad u_\ell=\dim U_\ell,\quad v_\ell=\dim V_\ell,
\quad t_\ell=\dim T_\ell,
\]

where $u_0$ includes the scalar subtraction. Irreducibility and total trace give

\[
G_{\mathcal A}=\frac{u_\ell}{a}I,
\qquad
G_{\mathcal B_+}=\frac{v_\ell}{b}I,
\qquad
G_{T_\ell}=\frac{u_\ell+v_\ell}{t_\ell}I.
\tag{8}
\]

There is no cross coefficient Gram block: the $\mathcal A$ and $\mathcal B_+$ slots act on different source summands in (6).

The [uniform central-weight dimension estimate](20261027-central-weight-incidence-slope.md) proves, for every $s\ge1$ and $0\le\ell\le s$,

\[
\boxed{
\theta_\ell
=\max\left(\frac{u_\ell}{a},\frac{v_\ell}{b}\right)
+\frac{u_\ell+v_\ell}{t_\ell}
<\frac{499}{525}<1.
}
\tag{9}
\]

For clarity, the incidence consequence uses the actual tensor (6). On a smooth conic stratum of source vectors whose coefficient-to-target maps have rank $r$, differentiating a local kernel section makes the tensor vanish on tangent space times coefficient kernel times target left kernel. The three slot projections commute. With source Gram equal to the identity, their trace bound gives

\[
\dim(\text{source stratum})\le\theta_\ell r.
\tag{10}
\]

Indeed, the tensor component in the tangent source slot must lie either in the coefficient orthogonal complement of the kernel or in the target orthogonal complement of the left kernel. These spaces both have dimension $r$; their squared tensor norms are bounded by the two terms in (9). Projectivizing the source stratum subtracts one dimension, while the equation for a fixed source imposes $r$ linear conditions on the coefficient. Since $\theta_\ell<1$, the bad-coefficient incidence has dimension smaller than the coefficient space. Proper projection from the projective source makes its image closed.

Consequently there is a nonempty Zariski-open subset of the actual space $\mathcal A\oplus\mathcal B_+$ on which

\[
\boxed{
C_\alpha(u)=C_\eta(w),\quad
(u,w)\in U_\ell\oplus V_\ell
\quad\Longrightarrow\quad(u,w)=0.
}
\tag{11}
\]

There are finitely many $\ell$, and the coefficient space is irreducible, so these opens intersect for the same pair $(\alpha,\eta)$.

## One real compact pair

Let $K$ denote ordinary conjugation in the real Darboux basis. It interchanges the rotation eigenspaces and preserves $L$. The real form $\mathcal A^K$ is Zariski dense in $\mathcal A$. Hence the common open in (11) contains a pair with

\[
K\alpha=\alpha,\qquad
\beta_+=\eta\in\mathcal B_+.
\]

Set

\[
\beta_-=K\beta_+,\qquad \beta=\beta_++\beta_-.
\tag{12}
\]

Complex conjugation transports (11) to the corresponding negative-weight statement for the same $\alpha$ and $\beta_-$. This does not choose independent coefficients in the different weight blocks.

The compact conjugation is $\sigma=\exp(\pi\mathsf J/2)K$. Thus

\[
\sigma\alpha=\alpha,\qquad
\mathsf J^2\beta=-\beta,\qquad
\sigma\beta=\mathsf J\beta.
\tag{13}
\]

In particular, this is exactly a compact-positive coefficient pair: $\alpha$ is in one primitive even irreducible summand, and $\beta$ is primitive with the required conjugate-orbit condition.

## Full zero-image injection

**Theorem.** For a pair chosen as above,

\[
\boxed{
C_\alpha(u)=C_\beta(w),\qquad
u\in E^{2s}/\mathbb CD,\quad w\in E^{2s-1}
\quad\Longrightarrow\quad u=w=0.
}
\tag{14}
\]

Decompose $u$ and $w$ into rotation weights, which are respectively even and odd. In output weight $2\ell$, the relation is

\[
C_\alpha(u_{2\ell})
=C_{\beta_+}(w_{2\ell-1})
+C_{\beta_-}(w_{2\ell+1}).
\tag{15}
\]

Start at $\ell=s$. The second odd source on the right is absent because $w$ has degree $2s-1$. Equation (11) gives $u_{2s}=w_{2s-1}=0$. Descending through $\ell=s-1,\ldots,1$, the already vanishing upper odd component removes the second term in (15), and (11) gives

\[
u_{2\ell}=w_{2\ell-1}=0.
\]

The conjugate negative-weight injections, starting at $-2s$, similarly remove all negative-weight components of $u$ and $w$. The only remaining source is $u_0$, and (11) at $\ell=0$, with its odd source set to zero, gives $u_0=0$ in the scalar quotient. This proves (14).

In particular, this proves injectivity of $C_\alpha$ on the entire reduced source, including weight zero. It also proves that zero-image injection holds on a nonempty coefficient open inside the same compact family, and therefore on a nonempty open in the unrestricted coefficient space. No diagonal-family intersection is inferred from this last observation.

The separate [full even primitive injection theorem](20261027-full-even-primitive-injection.md) gives a quantitative full-space version, including simultaneous injectivity for every symplectic $L$ when $q\ge9$. Its coefficient space and quantitative conclusion are distinct from the constrained joint witness proved here.

## Full forced consequence

For a special linear source $u_h(\tau,v)=\tau u-vw$, the full pencil equations imply

\[
p=C_\alpha(u)-C_\beta(w),\qquad
\alpha\rho(\mathfrak{sp}(W))p
=\beta\rho(\mathfrak{sp}(W))p=0.
\tag{16}
\]

These are the actual primitive consequences of the full equations, with the same two coefficients. Equations (3), (13) meet the hypotheses of the [compact-orbit positivity theorem](compact-orbit-forced-image-positivity-20261027.md). It gives $p=0$. The zero-image injection (14) then yields $u=w=0$. Thus

\[
\boxed{
\text{the full forced linear kernel is zero for this same actual coefficient pair.}
}
\tag{17}
\]

No separate constant-kernel or balancedness assumption is needed for (17). In fact the constant infinity kernel already vanishes for this real $\alpha$: for $p=C_\alpha(u)$ the infinity condition gives $\alpha\rho(\mathfrak{sp}(W))p=0$. The single-summand Casimir argument implies $\alpha p=0$. Definiteness of the primitive Hermitian pairing gives

\[
J(p,\sigma p)=\operatorname{top}_W(p\alpha\sigma u)=0,
\]

so $p=0$ and injectivity of $C_\alpha$ gives $u\in\mathbb CD$.

The fixed-source forced condition is polynomial in the coefficient pair. Hence (17) also supplies a nonempty unrestricted rank-open condition for absence of forced kernels. The [zero-primitive row sequence](20261027-zero-primitive-forced-row-sequence.md) shows that at this witness both its lower-annihilator term and its actual $D$ row defect vanish.

The remaining scope issue is separate: the existing theorem reducing arbitrary degree-one kernels to this forced family is proved for generic diagonal $\alpha$. The witness here allows the full primitive weight-zero even space. Nonemptiness of these two opens in different coefficient families does not establish an intersection. Therefore this note proves the forced-branch witness and its actual row consequence, but does not by itself prove arbitrary raw linear-kernel vanishing or RC.

## Linear infinity residual

For a general linear leading family $u_1(v)$, put $p(v)=C_\alpha(u_1(v))$. The raw infinity condition is

\[
\alpha\rho_v p(v)=0\qquad(v\in W).
\tag{18}
\]

The vector occurring in $\rho_v$ is also the argument of $p(v)$. Thus (18) does not state that every coefficient of $p$ is annihilated by $\alpha\rho(\mathfrak{sp}(W))$. The constant Casimir argument used above cannot be applied coefficient by coefficient.

Even the stronger condition $\rho_vp(v)=0$ would leave a further actual image problem. With $C_\alpha$ injective, the [linear primitive symbol theorem](20261025-fixed-column-linear-primitive-symbol.md#socle-quotient-and-forced-family) identifies its source space $\mathcal L_\alpha$ by the exact sequence

\[
0\longrightarrow E^{q-4}
\xrightarrow{\ w\mapsto(v\mapsto vw)\ }
\mathcal L_\alpha
\longrightarrow\operatorname{Soc}(E/(D,\alpha))^{2q-5}
\longrightarrow0.
\tag{19}
\]

Neither an upgrade from (18) to that stronger symbol condition nor vanishing of the socle in (19) is proved here. Full constant-source injection therefore does not by itself supply the missing reduction of arbitrary linear infinity families to the forced form.
