# Pfaffian third residual

Date: 2026-10-28. Status: the polynomial Gaussian normal form, compound-matrix formula, and first-wall nonflat-kernel identification below are proved. They do not establish first-wall vanishing or injectivity of the corrected Tor-three page map.

The unit [entry](../ENTRY.md) was reread in full during this continuation. This note continues [the forced third extension](pfaffian-third-transfer.md) without modifying that accepted note. The actual $\eta$ differential and all actual two-form coefficients are retained. No finite parameter rank computation or independent audit is used.

## Polynomial Gaussian change of basis

Let $q=2h+1$, let $U$ have volume $\omega_U$, and put

$$
B=\sum_{i<j}b_{ij}\iota_j\iota_i,
\qquad
\Psi=e^B\omega_U,
\qquad
R=\mathbb C[b_{ij}].
$$

The operator $B$ is nilpotent because it lowers $U$ degree by two, so $e^{\pm B}$ are finite polynomial $R$-linear automorphisms. This remains true after substituting actual even two-forms for the $b_{ij}$.

Let $m$ denote exterior multiplication, and use the graded tensor convention for operators on its two inputs. Directly applying two contractions to a product gives

$$
Bm=m\left(B\widehat\otimes1+1\widehat\otimes B+\mathscr C\right),
\qquad
\mathscr C=-\sum_{i,j}b_{ij}\,\iota_i\widehat\otimes\iota_j.
\tag{1}
$$

All operators in the exponent commute. Consequently

$$
\boxed{
e^{-B}m(e^B\widehat\otimes e^B)
=m e^{-\mathscr C}.}
\tag{2}
$$

For example, the product of two odd generators in the changed multiplication is $u_i u_j-b_{ij}$; the graded tensor sign in (1) is essential.

Apply (2) with the first input $\omega_U$. The actual conjugate of wedge multiplication by $\Psi$ is

$$
\boxed{
d'(\alpha)=
e^{-B}\bigl(\Psi\wedge e^B\alpha\bigr)
=
m\exp\left(\sum_{i,j}b_{ij}
\iota_i\widehat\otimes\iota_j\right)
(\omega_U\widehat\otimes\alpha).}
\tag{3}
$$

This is not multiplication by $\omega_U$. Its cross contractions are precisely the extra annihilator terms that a false contraction-conjugacy would omit.

## The volume pair separates exactly

Equation (3) gives $d'(1)=\omega_U$ and $d'(\omega_U)=0$. Put

$$
K=\bigoplus_{k=1}^{q-1}\Lambda^kU.
$$

For $\alpha\in K$, $d'(\alpha)$ has no $U$-degree-zero term. Write

$$
d'(\alpha)=\mathcal N_B(\alpha)+\lambda_B(\alpha)\omega_U,
\qquad
\mathcal N_B=\pi_Kd'|_K.
$$

The top coefficient is explicit:

$$
\boxed{\lambda_B(\alpha)=[e^{2B}\alpha]_{U\text{-degree }0}.}
\tag{4}
$$

Indeed, $B$ is self-adjoint for the top-wedge pairing, and $e^{-B}$ cannot change the top-degree coefficient of its argument. Moving the two copies of $e^B$ across that pairing gives (4).

Define an even, degree-preserving triangular basis change by

$$
S(1)=1,\qquad S(\omega_U)=\omega_U,\qquad
S(\alpha)=\alpha-\lambda_B(\alpha)1\quad(\alpha\in K).
$$

It is invertible. Since $d'^2=0$, one has $\mathcal N_B^2=0$ and $\lambda_B\mathcal N_B=0$. Hence

$$
\boxed{
S^{-1}d'S
=
(1\mapsto\omega_U\mapsto0)\ \oplus\ \mathcal N_B.}
\tag{5}
$$

Thus the full multiplication complex is polynomially isomorphic to one contractible pair plus the explicit interior differential $\mathcal N_B$.

After $b_{ij}\mapsto\beta_{ij}\in\Lambda^2W$, both $e^{\pm B}$ and $S$ commute with the actual $\eta$ differential under the graded tensor convention. The contractible pair tensored with the $\eta$ complex remains contractible. Therefore

$$
\boxed{
(\Lambda(U\oplus W),(\eta+\Psi(\beta))\wedge-)
\simeq
(K\otimes\Lambda W,D_\eta+\mathcal N_\beta).}
\tag{6}
$$

Every map in this comparison is polynomial before specialization. No flatness or ordinary-homology replacement is used.

## Closed compound formula

For an increasing index set $I=(i_1,\ldots,i_r)$, write
$\iota_I=\iota_{i_r}\cdots\iota_{i_1}$.
Expanding the exponential in (3), antisymmetry on both tensor factors converts the coefficient sum into the ordinary minor $\det(b_{I,J})$. Since $q$ is odd, the graded tensor sign gives

$$
d'(\alpha)=
\sum_{r=0}^q(-1)^{r(r+1)/2}
\sum_{\substack{|I|=|J|=r}}
\det(b_{I,J})\,
(\iota_I\omega_U)\wedge(\iota_J\alpha).
\tag{7}
$$

The sign comes from $r(r-1)/2$ tensor interchanges and from applying an odd right contraction $r$ times past the odd left input.

For an input of $U$ degree $k$, an $r$-fold cross contraction has output degree $q+k-2r$. Terms with output degree exceeding $q$ vanish, and the degree-$q$ term is removed in (5). Thus

$$
\boxed{
\mathcal N_B(\alpha_k)=
\sum_{r=\lfloor k/2\rfloor+1}^{k}
(-1)^{r(r+1)/2}
\sum_{|I|=|J|=r}
\det(b_{I,J})\,
(\iota_I\omega_U)\wedge(\iota_J\alpha_k).}
\tag{8}
$$

This is a closed formula for the actual positive-$b$ differential after unit cancellation. It contains compound minors of the same matrix $b$, with no independent higher-normal symbols or undetermined multiplicity matrices.

In particular a block from $U$ degree $k$ to $U$ degree $\ell$ can be nonzero only if

$$
k+\ell\ge q,\qquad k+\ell\equiv q\pmod2.
\tag{9}
$$

The antidiagonal block $\ell=q-k$ is

$$
\boxed{
(-1)^{k(k+1)/2}\,\Lambda^k b}
\tag{10}
$$

followed by the fixed volume identification of its target. All other blocks lie strictly above that antidiagonal.

The original shared-Pfaffian residual in the preceding note and (8) are related by the induced polynomial change of basis $\pi_Ke^{-B}|_K=e^{-B|_K}$, with contractions leaving $K$ omitted. The two descriptions retain the same actual quadratic return; (8) sums it through the Gaussian change of basis.

## First-wall consequence and its limit

For full generic $\eta$ on $\dim W=2q+3$, the accepted bottom support degree is at least $h+2$. At physical degree $q+1$, the initial $\eta$-homology of the right side of (6) therefore has $U$ degrees only $1,\ldots,h$.

By (9), this lower half maps only to the upper half $h+1,\ldots,q-1$. Its antidiagonal maps on actual $\eta$-cohomology are

$$
\Lambda^kU\otimes H_\eta^{q+1-k}
\longrightarrow
\Lambda^{q-k}U\otimes H_\eta^{q+1+k},
\qquad1\le k\le h,
\tag{11}
$$

with matrix (10) evaluated at the actual two-forms. For a scalar matrix times a single two-form, these entries become the scalar compounds times $\beta^k$, explaining the actual two-form and square maps proved in the preceding continuation. An odd scalar skew matrix still has a kernel, so that specialization is not declared sufficient.

Triangular support does not remove $\eta$-primitive corrections. Under a formal rescaling $\beta\mapsto t\beta$, (8) gives the exact initial operations in a $t$-adic transfer; an image that is $\eta$-exact can still be repaired before a later operation acts. No finite transfer on $H_\eta$ is asserted merely from (9). The polynomial comparison (6), rather than a truncated transfer, remains the exact model.

## The new compound kernel is precisely a Tor term

Fix $1\le k\le h$. Suppress the fixed volume/dual twist and define the graded scalar compound map

$$
A_k=\Lambda^k b:
R(-2k)\otimes\Lambda^kU
\longrightarrow R\otimes\Lambda^kU^*,
\qquad
Q_k=\operatorname{coker}A_k,
\qquad
K_k=\ker A_k.
\tag{12}
$$

Let $p$ be the maximal-Pfaffian null vector. Over the fraction field, $b$ has rank $q-1$, so
$\ker\Lambda^k b=p\wedge\Lambda^{k-1}U$.
Both $K_k$ and $\ker(p\wedge:\Lambda^kU\to\Lambda^{k+1}U)$ are saturated submodules of the same free module. Equality over the fraction field therefore gives equality over $R$, with the grading shift in (12) understood.

The boundary part of this scalar kernel is generated by the maximal Pfaffians. Its further quotient is the Pfaffian Koszul homology $H_{q-k}(p;R)$. The accepted pure-factor grading gives minimum physical generator weight $q$ when $k$ is odd and $q+1$ when $k$ is even. Here physical weight includes the input $U$ degree $k$. For $k=1,2$, the extra Koszul homology is zero and the same lower bounds follow directly from the Pfaffian boundary generators.

Now take $M=H_\eta(W)$ with the actual $R$-action $b_{ij}\mapsto\beta_{ij}$. The two image-cokernel exact sequences for $A_k$ give

$$
\boxed{
\frac{\ker(A_k\otimes_R M)}
{\operatorname{im}(K_k\otimes_R M)}
\cong \operatorname{Tor}_1^R(Q_k,M).}
\tag{13}
$$

This retains the failure of flatness exactly; no scalar kernel generator is assumed to account for every specialized kernel.

At the degree in (11), the ordinary internal degree for the shifted map (12) is $q+1+k$. A scalar kernel generator would need a multiplying class of $M$ in degree at most one: its coefficient weight is at least $q-k$ for odd $k$, or $q+1-k$ for even $k$. Full generic $\eta$ has $H_\eta^0=H_\eta^1=0$. Hence the denominator in (13) vanishes in this degree, and

$$
\boxed{
\ker\!\left[
\Lambda^k\beta:
\Lambda^kU\otimes H_\eta^{q+1-k}
\to
\Lambda^{q-k}U\otimes H_\eta^{q+1+k}
\right]
\cong
\operatorname{Tor}_1^R(Q_k,H_\eta)_{q+1+k}.}
\tag{14}
$$

Thus every possible first-wall kernel of the antidiagonal action is a new kernel created by the actual nonflat action; the ordinary scalar Pfaffian kernel contributes nothing at this cohomological degree.

Vanishing of (14) would establish injection of the corresponding antidiagonal map. No such uniform Tor-vanishing theorem is proved here. Moreover the remaining blocks and the $\eta$ repairs in (6) must still be retained when combining these maps. This is the precise residual obligation exposed by the explicit normal form.

## Relation to the third page

The constant third-extension block from the anchored model remains invertible. The polynomial change (5) cancels it legitimately but does not preserve that anchor filtration. Therefore (8) is a closed representative of the whole corrected differential, not a declaration that the old Tor-three page map equals an isolated compound matrix.

The corrected third obstruction still contains its two primitive-repair terms and the actual second-page image quotient. Formula (8) removes unspecified scalar coefficient functions from a minimal representative, while (14) identifies one concrete source of unresolved cancellation. Neither result proves Tor-three survival impossible or constructs a whole-family surviving class.
