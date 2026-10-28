# The actual even-sector lift pairing

Date: 2026-10-28. Status: frozen at the proved cofactor comparison, complete lift-variation cancellation, all-lift external-spin endpoint reduction, and unique-remainder evaluation of the actual conormal trace pairing. Nondegeneracy of the resulting form is not established. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. This note concerns the actual symmetric form of [the next-Tor reduction](spin-compound-next-tor.md), equations (19)–(23), in the even body $\mathcal B=\Lambda Z$. It keeps the full lift quotient and the actual relative spin matrix. The [matrix-moment realization](spin-compound-middle-moment.md) is not replaced by pointwise matrix rank or a positive integral.

## The form and its actual lift

Put $q=2h+1$, $n=2h+2$, $d=2h$, and write

$$
T=\Lambda^2\Omega,\qquad c=c_\Omega,\qquad
\mathcal K=T-\frac1h\Omega c,
\qquad \mathcal P_n=\{\chi\in\mathcal B_n:P\chi=0\}.
\tag{1}
$$

For $\chi\in\ker\kappa\subseteq\mathcal P_n$, choose an actual source lift

$$
X_\chi\in\Lambda^2U\otimes\mathcal B_d,
\qquad \mathcal KX_\chi=-\Omega\chi,
\qquad u_\chi=\frac1h cX_\chi.
\tag{2}
$$

The symmetric residual form is

$$
\mathscr B(\psi,\chi)
=\int_Z\psi\chi+rac1h\langle X_\psi,\mathcal KX_\chi\rangle
=\int_Z\psi(\chi-u_\chi).
\tag{3}
$$

The first pairing in (3) includes the actual spin contraction and top exterior coefficient. The second equality uses the full lift equation and the adjointness of multiplication by $\Omega$ and contraction by c. The class of $\chi-u_\chi$ lies in
$(A\otimes\mathcal B)_n/\operatorname{im}\ell$,
where $\ell[Z]=[cZ/h]$ for a pure $\mathcal K$-cycle. Every such cycle is allowed as a change of lift.

## The cofactor comparison retains a trace square

The [actual cofactor inverse](spin-compound-factor-inverse.md) in exterior degree two is

$$
\mathscr R_2=T-\frac1{h-1}\Omega c.
$$

The coefficient difference from the corrected middle map is essential:

$$
\boxed{
\mathscr R_2=\mathcal K-\frac1{h(h-1)}\Omega c,
\qquad T=h\mathcal K-(h-1)\mathscr R_2.}
\tag{4}
$$

Substitution into the actual pairing gives

$$
\boxed{
\mathscr B(\psi,\chi)
=\int_Z\psi\chi
+\frac1h\langle X_\psi,\mathscr R_2X_\chi\rangle
+\frac1{h-1}\int_Zu_\psi u_\chi.}
\tag{5}
$$

This identity retains the trace component of the cofactor inverse. It does not identify $\mathscr R_2$ with the corrected pure-factor differential.

There is an exact obstruction to using only the middle term of (5). If Z is any allowed change of lift, $\mathcal KZ=0$, then

$$
\boxed{\mathscr R_2 Z=-\frac1{h(h-1)}\Omega cZ.}
\tag{6}
$$

Replacing $X_\chi$ by $X_\chi+Z$ changes the cofactor term of (5) by

$$
-\frac1{h-1}\int_Zu_\psi\frac{cZ}{h},
$$

and changes its trace-square term by the opposite amount. They cancel literally, before discarding any quotient. The same applies in the other argument. For an incoming gradient boundary $Z=\alpha\beta$, the saved identity $c\alpha\beta=hP^{\mathsf T}\beta$ gives the special case

$$
\mathscr R_2\alpha\beta
=-\frac1{h-1}\Omega P^{\mathsf T}\beta.
\tag{7}
$$

Thus the cofactor bilinear term does not separately descend through the actual incoming boundary or through the pure-cycle lift ambiguity. The complete sum (5) does. The perfect cofactor inverse-system pairing for $M_2$ cannot by itself be substituted for this lift form.

## The induced conormal trace pairing

Use the exact [conormal comparison](relative-quadric-conormal-comparison.md). For an eligible $\chi\in\ker\kappa$, choose its next-scalar-Tor representative $Y_\chi$ with

$$
Y_\chi\Omega=0,\qquad
\frac{Y_\chi^{\mathsf T}-\operatorname{tr}(Y_\chi)I_U}{2}
=\chi I_U+Z_\chi\Omega.
\tag{8}
$$

The skew source $Z_\chi$ is related to (2) by $X_\chi=2hZ_\chi$. The conormal calculation gives

$$
\mathscr B(\psi,\chi)
=-h\int_Z\psi\bigl(\operatorname{tr}Y_\chi+2\chi\bigr).
\tag{9}
$$

There is a useful actual polarization of (9). Multiply (8) by $Y_\psi^{\mathsf T}$ and take the matrix trace and top exterior coefficient. Its boundary term is zero, since

$$
\operatorname{tr}(Y_\psi^{\mathsf T}Z_\chi\Omega)
=\operatorname{tr}(\Omega Y_\psi^{\mathsf T}Z_\chi)=0
$$

by $Y_\psi\Omega=0$ and $\Omega^{\mathsf T}=-\Omega$. It follows that

$$
\boxed{
2\int_Z\chi\operatorname{tr}Y_\psi
=\int_Z\left[
\operatorname{tr}(Y_\psi Y_\chi)
-\operatorname{tr}Y_\psi\operatorname{tr}Y_\chi
\right].}
\tag{10}
$$

In particular the two scalar trace cross-pairings agree. The full lift form can therefore be evaluated as

$$
\boxed{
\mathscr B(\psi,\chi)
=-\frac h2\int_Z\left[
\operatorname{tr}(Y_\psi Y_\chi)
-\operatorname{tr}Y_\psi\operatorname{tr}Y_\chi
+4\psi\chi\right].}
\tag{11}
$$

This is an explicit ambient trace form on the actual eligible conormal lifts. It is not the restriction to an independently chosen subspace of matrices. Canonical changes of representative and changes by the pure-factor image leave (11) unchanged precisely because (8), (10), and the established quotient by $\operatorname{im}\ell$ are retained.

The trace-transpose operator
$\Theta(Y)=(Y^{\mathsf T}-\operatorname{tr}Y\,I_U)/2$
has eigenvalues $-1/2$, $1/2$, and $-h$ on skew, symmetric traceless, and scalar matrices. These ambient eigenvalues alone do not evaluate the radical of (11) on the actual derived intersection. In particular, (11) is not a positive norm identity.

## Evaluation through the unique scalar remainder

The completed [truncation-conductor theorem](conormal-truncation-conductor.md) makes this trace evaluation more precise. On its actual eligible space $\mathcal J_g=\ker\nu_g$, every representative Y has a unique literal decomposition

$$
\boxed{Y^{\mathsf T}=X^\flat\Omega+\lambda I_U,
\qquad X^\flat\in\Lambda^2U\otimes\mathcal B_d,
\quad\lambda\in\mathcal B_n.}
\tag{11a}
$$

Uniqueness is the proved vanishing of the actual scalar-inverse equation: $X\Omega=\mu I_U$ forces both X and $\mu$ to be zero. Its source is the third-Tor vanishing for the fixed truncation $S/\mathfrak m^{2h}$, not a pointwise matrix inverse.

Transpose (11a), use $Y\Omega=0$, and retain the normalization $cX=-\operatorname{tr}(X\Omega)/2$. Then

$$
\boxed{
Y=\Omega X^\flat+\lambda I_U,\qquad
TX^\flat=\lambda\Omega,\qquad
\chi=\frac{\lambda-\operatorname{tr}Y}{2}
=cX^\flat-h\lambda.}
\tag{11b}
$$

The scalar $\chi$ is a literal element of $\ker\kappa\subseteq\mathcal P_n$. Its actual corrected lift is
$X_\chi=hX^\flat$,
because $\mathcal K(hX^\flat)=-\Omega\chi$. Consequently the full pairing is evaluated by

$$
\boxed{\mathscr B(\psi,\chi)=-h\int_Z\psi\lambda_\chi.}
\tag{11c}
$$

There is also a literal multiplication identity for any two eligible lifts:

$$
\boxed{
Y_\psi Y_\chi=\lambda_\chi Y_\psi,\qquad
Y_\chi Y_\psi=\lambda_\psi Y_\chi.}
\tag{11d}
$$

Indeed substitute the first expression in (11b) for the right factor and use $Y_\psi\Omega=0$. Taking trace gives
$\lambda_\chi\operatorname{tr}Y_\psi
=\lambda_\psi\operatorname{tr}Y_\chi$.
Together with $2\psi=\lambda_\psi-\operatorname{tr}Y_\psi$, this proves symmetry of (11c) directly on the actual representatives. It also reproduces the trace polarization (10), without selecting a new complement or preimage.

Both incoming quotients remain explicit. A canonical change
$Y\mapsto Y+vP^{\mathsf T}$
changes $X^\flat\mapsto X^\flat+\alpha_v$ and
$\lambda\mapsto\lambda+P^{\mathsf T}v$.
It leaves the literal $\chi$ unchanged. The change in (11c) vanishes because $P\psi=0$.

For a pure corrected-factor cycle Z, the actual image
$j[Z]=[\Omega Z+(cZ/h)I_U]$
changes the eligible lift of the same $\chi$ by

$$
X^\flat\mapsto X^\flat+Z,\qquad
\lambda\mapsto\lambda+cZ/h.
\tag{11e}
$$

The second change is precisely $\operatorname{im}\ell$ in the scalar quotient. Since $\psi\in\ker\kappa$ annihilates that image by the proved adjointness of $\kappa$ and $h\ell$, (11c) is independent of this complete remaining lift ambiguity. Thus the scalar remainder is not paired before quotienting by $\operatorname{im}\ell$.

A zero remainder does not by itself force the matrix class to vanish. If $[\lambda]=0$ modulo I, a canonical repair makes $\lambda=0$ literally. Equations (11b)–(11d) then give

$$
Y=\Omega X^\flat,\qquad TX^\flat=0,\qquad Y^2=0.
\tag{11f}
$$

Such a square-zero matrix can still be nonzero in the actual exterior coefficient algebra. The truncation theorem's prohibition of a scalar-inverse equation does not exclude (11f), whose right side is a matrix cycle rather than a scalar matrix. For the radical of (11c), the same repair first retains the possible pure-factor change (11e), then the canonical I change. Excluding the resulting nonzero class is the remaining trace-rank obligation.

## The actual external-spin endpoint

The coefficient spin decomposition is multiplicity-free:

$$
\Lambda^2\operatorname{Sym}^{2h}H
=\bigoplus_{\substack{1\le l\le2h-1\\l\text{ odd}}}V_l,
\qquad V_l=\operatorname{Sym}^{2l}H.
\tag{12}
$$

The actual matrices $\Omega_g$ span exactly the unique $V_1$. Consequently multiplication by $\Omega_g$ lands only in that endpoint, and c vanishes on every $V_l$ with $l\ge3$. The trace correction $\Omega c$ changes only the $(V_1,V_1)$ block.

The complete ordinary compound is block tridiagonal in (12), for every relative g. Its coefficient tensor belongs to $\operatorname{Sym}^2(V_1)=V_0\oplus V_2$, and the odd-spin parity in (12) leaves only

$$
\boxed{\Pi_l T\Pi_{l'}=0\quad\text{unless }l'=l,l\pm2.}
\tag{13}
$$

Here $\Pi_l$ is the actual spectral projector of the diagonal spin Casimir, so every block is fixed by the same original spin representation and body coefficients. Relative g does not change this external tensor selection rule; it need not preserve a diagonal symmetry with the body.

The adjacent coupling is not a freely chosen matrix. In the standard binary highest-vector normalization, put

$$
v_l=(x_1y_2-x_2y_1)^{2h-l}x_1^ly_1^l.
$$

The highest component of the actual quadratic operator satisfies

$$
\boxed{(E\otimes E)v_l
=-(2h-l)(2h-l-1)v_{l+2}.}
\tag{14}
$$

This follows by differentiating once in each binary factor. It is nonzero at every permitted adjacent external pair. It does not assert injectivity of the corresponding body block: those blocks are rectangular, and the actual multiplication by quadratic body forms can have a kernel.

## A full lift reduction that allows singular higher blocks

Use the nondegenerate exterior pairing to identify the target of T with the dual of its source. Split the raw source as $E_1\oplus E_H$, where $E_1=V_1\otimes\mathcal B_d$ and $E_H$ is the sum of every higher odd external spin. Write the actual ordinary matrix as

$$
T=\begin{pmatrix}A&B\\B^{\mathsf T}&D\end{pmatrix}.
\tag{15}
$$

All these spaces and maps include the full body, and (13) is retained. There is no assumption that D is invertible. Define

$$
N=B\ker D\subset E_1^*,\qquad
\mathcal D=N^\perp\subset E_1.
\tag{16}
$$

For $x\in\mathcal D$, choose z with $Dz=-B^{\mathsf T}x$. Such z exists precisely because D is symmetric and x annihilates $B\ker D$. Define a symmetric form on the actual domain $\mathcal D$ by

$$
t(x,x')=\langle x',Ax+Bz\rangle.
\tag{17}
$$

It is independent of the entire ambiguity $z\mapsto z+\ker D$, because $x'\in N^\perp$. Equations (16)–(17) retain the domain, all higher-spin source lifts, and the multivalued endpoint output N. They are the full reduced linear relation, not an inverse chosen on an arbitrary complement.

The same domain and output ambiguity apply to $\mathcal K$ and $\mathscr R_2$, since their changes are confined to the first diagonal block. Writing $c_1=c|_{E_1}$, their induced endpoint forms are exactly

$$
\boxed{
k=t-\frac1h\langle c_1(-),c_1(-)\rangle,
\qquad
r_2=k-\frac1{h(h-1)}\langle c_1(-),c_1(-)\rangle.}
\tag{18}
$$

The scalar pairing here is the actual middle exterior pairing. Thus no singular higher-spin block or trace-free internal cycle has been discarded in this endpoint reduction.

For $\chi\in\mathcal P_n$, its full lift equation is solvable if and only if there is $x_\chi\in\mathcal D$ with

$$
\boxed{k(x_\chi,x')=-\int_Z\chi\,c_1x'
\quad\text{for every }x'\in\mathcal D.}
\tag{19}
$$

Indeed, (19) says that the desired endpoint output differs by an element of N; an actual element of $\ker D$ removes that difference. The remaining internal lift ambiguity is $\ker D\cap\ker B$, together with endpoint changes in $\operatorname{rad}k$. The former has zero c, and the latter changes the connecting form by the already retained $\operatorname{im}\ell$ ambiguity. Incoming gradients are still quotiented as in (2)–(3).

The actual residual form is therefore evaluated entirely at the endpoint by

$$
\boxed{\mathscr B(\psi,\chi)
=\int_Z\psi\chi-\frac1h\int_Z\psi\,c_1x_\chi,}
\tag{20}
$$

where (19), not an unqualified inverse of k, specifies the lift. This is an all-lift transfer formula for the whole external chain.

For a literal finite continued reduction, start at external spin $2h-1$ with the graph of its actual diagonal block. At each next lower spin retain the relation

$$
\{(x,y):\exists z,\ (z,-B_l^{\mathsf T}x)
\text{ lies in the retained tail relation},\
y=A_lx+B_lz\}.
\tag{21}
$$

Its domain and multivalued part are carried forward. The resulting endpoint relation is exactly (16)–(17). Only if each relevant tail is invertible may (21) be written as an ordinary continued fraction with inverses. The general formula retains every higher Schur correction and every internal kernel.

There is one explicit evaluation useful for this reduction. If $\Omega\chi\in N$ with $\chi\in\mathcal P_n$, the lift can be chosen with $x_\chi=0$ and entirely in the higher-spin source. Then

$$
\mathscr B(\psi,\chi)=\int_Z\psi\chi
\quad\text{for all }\psi\in\ker\kappa.
\tag{22}
$$

This does not assert nondegeneracy on that subspace; its actual middle pairing must still be retained.

## Exact remaining obligation

The full even-sector residual still has dimension

$$
\dim\mathcal T_{{\rm alt},Z}
=\dim\operatorname{coker}\kappa+\dim\operatorname{rad}\mathscr B.
\tag{23}
$$

Equations (5), (11), and (20) are literal evaluations of the second term's form, with every source lift and quotient retained. To conclude nondegeneracy one must prove that a pair satisfying the actual conormal membership (8), equivalently the full endpoint lift condition (19), and orthogonal to all other eligible pairs represents zero in the established quotient. The cofactor perfectness statement, the pointwise eigenvalues of $\Theta$, or genericity without that actual membership does not supply this implication. The trace-free internal kernel in (16) remains part of $\operatorname{coker}\kappa$; endpoint reduction does not remove it from the full raw-kernel problem.

No channel-signature calculation, null-direction boundary calculation, finite physical instance, numerical rank certificate, RESULT edit, or commit was used in this note.
