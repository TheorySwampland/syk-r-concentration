# Complete injection on every physical depth-zero channel

Date: 2026-11-15. Status: the all-label depth-zero injection theorem below has a complete uniform derivation, pending independent review. It closes the actual self-normal gap for every $c\ge2$, $h\ge2c-1$, retaining the entire critical lift, cokernel, and physical multiplicity. The full raw second compound and the universal RC proposition remain separate unresolved targets.

The [entry](../ENTRY.md) was reread in full. No finite physical-parameter enumeration or numerical rank certificate is used. The new mechanism is an exact body commutator followed by [the crossed skew-insertion vanishing](depth-zero-skew-insertion.md). It removes the weighted critical-lift term left in [the normal split](depth-zero-normal-split.md), without imposing positivity on its individual spectral weights.

## The whole-channel theorem

Let $c\ge2$, $h\ge2c-1$, $U=R_h$, and let the full depth-zero body channel be

$$
M_{0,2c}=\operatorname{Sym}^{2c}(E\oplus W),
\qquad \dim E=\dim W=2.
$$

Its complete critical source and quadratic target are

$$
B_-=\operatorname{Sym}^{c+1}E\otimes\operatorname{Sym}^{c-1}W,
\qquad
B_+=\operatorname{Sym}^{c-1}E\otimes\operatorname{Sym}^{c+1}W.
$$

Consider an actual ternary alternating net on the auxiliary space $U$. Its ordinary second compound acts on the complete body channel as

$$
K_\Omega:\Lambda^2U\otimes B_-
\longrightarrow\Lambda^2U^*\otimes B_+.
\tag{1}
$$

**Theorem.** For every displayed $(h,c)$, a nonempty Zariski-open subset of actual ternary alternating nets makes (1) an isomorphism. A witness is obtained by a relative coefficient recombination of the irreducible spin net. At each fixed $h$, one relative recombination can be chosen to work for every physical $c\ge2$ simultaneously.

For the SYK body decomposition, the result tensors with the entire factor

$$
V_{\operatorname{Sp}_{2h+2}}(2^{h+1-2c},1^{2c}).
\tag{2}
$$

Thus no coefficient-rank restriction, small body-shadow restriction, or selected multiplicity is involved. The previously accepted label-two channel remains available separately; the new argument is stated in the physical range of the all-label crossed-kernel theorem.

## The actual body commutator

Use old spinor $E=(e,f)$ and new spinor $W=(u,v)$. Define

$$
D=W\cdot\partial_E,
\qquad
\mathbf S=\frac12W^{\mathsf T}\boldsymbol\sigma\partial_E,
$$

$$
\mathbf J_E=\frac12E^{\mathsf T}\boldsymbol\sigma\partial_E,
\qquad
\mathbf J_W=\frac12W^{\mathsf T}\boldsymbol\sigma\partial_W,
\qquad
\mathbf K_{\rm b}=\mathbf J_E-\mathbf J_W.
\tag{3}
$$

The matched first factor in auxiliary slot $A$ is

$$
\Omega_A=2\mathbf J_A\cdot\mathbf S,
$$

and likewise for $B$. These are the same complete differential operators used by the retained critical-lift theorem. Their critical-to-middle and middle-to-target placements are always retained.

The oscillator commutators and the Pauli anticommutator give

$$
[J_{E,i},S_j]
=-\frac14W^{\mathsf T}\sigma_j\sigma_i\partial_E,
\qquad
[J_{W,i},S_j]
=\frac14W^{\mathsf T}\sigma_i\sigma_j\partial_E.
$$

Subtracting, and using $\{\sigma_i,\sigma_j\}=2\delta_{ij}I$, proves the literal identity

$$
\boxed{[K_{{\rm b},i},S_j]=-\frac12\delta_{ij}D.}
\tag{4}
$$

Let

$$
\mathbf J=\mathbf J_A+\mathbf J_B+\mathbf J_E+\mathbf J_W,
\qquad
O=\mathbf K_{\rm b}\cdot\mathbf J,
\qquad U_A=\mathbf J_A\cdot\mathbf J.
\tag{5}
$$

The scalar matched operator $\Omega_A$ commutes with every total generator $J_i$. Therefore (4) gives

$$
\boxed{[O,\Omega_A]=-U_A D.}
\tag{6}
$$

In (6), $O$ on the left of $\Omega_A$ acts at the middle body degree, while $O$ on its right acts at the critical body degree. Equation (6) is an identity between those full spaces, not a formal replacement of the source by free coefficients.

The distinction between those two placements is explicit. On old/new bidegrees $(d,q)$ with $d+q=2c$,

$$
\mathbf K_{\rm b}\cdot(\mathbf J_E+\mathbf J_W)
=\mathbf J_E^2-\mathbf J_W^2
=\frac{(c+1)(d-q)}2.
$$

Thus $O=\mathbf K_{\rm b}\cdot(\mathbf J_A+\mathbf J_B)$ at the middle level, whereas the critical level retains the additional scalar $(c+1)I$. It is included in (6).

## Exact removal of the weighted lift

Fix any selected integral crossed root $t=T(T+1)$. Let $Y_A,Y_B$ be the complete middle-kernel embeddings, and let $Q_A,Q_B$ be their full invariant transpose rows in the fixed factorial Frobenius normalization. The unique actual critical lift satisfies

$$
\Omega_BX=Y_Aw_T,
\qquad
\Omega_AX=\eta Y_Bw_T,
\qquad
\eta=\sigma(-1)^T,
\tag{7}
$$

where $\sigma=-1$ on the ordinary-compound kernel. The second identity follows from auxiliary exchange of the first. The actual first-factor image relation gives $Q_A\Omega_A=0$ on the entire critical space.

Apply $Q_A$ to (6) and then to $X$. The term with $Q_A\Omega_A O$ vanishes, leaving

$$
\boxed{
Q_AU_ADX=-Q_AO\Omega_AX
=-\eta Q_AOY_Bw_T.
}
\tag{8}
$$

The right side contains no critical inverse. It is a crossed middle-body insertion of a fixed operator.

The decisive transpose uses the actual middle Frobenius pairing. Its complete identities are

$$
\mathbf J_E^{\mathsf t}=-\mathbf J_W,
\qquad
\mathbf J_W^{\mathsf t}=-\mathbf J_E,
\qquad
\mathbf K_{\rm b}^{\mathsf t}=\mathbf K_{\rm b},
\qquad
\mathbf J^{\mathsf t}=-\mathbf J.
\tag{9}
$$

Since $\sum_i[J_i,K_{{\rm b},i}]=0$, equation (9) gives $O^{\mathsf t}=-O$. The operator $O$ is invariant under the total spin action and is unchanged by exchanging auxiliary slots $A,B$.

For clarity, put $S_{AB}=Q_AOY_B$ as an endomorphism of the parameter space $R_h\otimes R_h$. Because $Q_A=Y_A^{\mathsf t}$ with the identity on the external slot retained,

$$
S_{AB}^{\mathsf t}=-Q_BOY_A.
$$

Auxiliary exchange $\tau$ on the parameter space gives

$$
\tau S_{AB}\tau=Q_BOY_A.
$$

But $S_{AB}$ is invariant and

$$
R_h\otimes R_h=\bigoplus_{T=0}^{2h}R_T
$$

is multiplicity free. Every invariant endomorphism is a linear combination of the total-Casimir projectors, each of which is self-transpose and commutes with $\tau$. Thus the preceding two identities force

$$
\boxed{Q_AOY_B=0}
\tag{10}
$$

on the entire parameter space. The separate [skew-insertion note](depth-zero-skew-insertion.md) gives the full pairing and operator-placement proof of this general lemma.

Equations (8) and (10) prove that the exact weighted scalar from the normal split vanishes:

$$
\boxed{\delta=0.}
\tag{11}
$$

This does not assert that the critical lift is zero, that $DX$ is zero, or that its individual signed weights vanish. In the split notation it also gives $\beta=t\alpha/2$. No positivity of $\alpha$, of those weights, or of a crossed metric is used.

## Explicit nonzero actual self-normal

Let

$$
H=h(h+1),\qquad
F_c(H)=\prod_{r=0}^{c}[H-r(r+1)].
$$

The completed [one-site vector contraction](depth-zero-one-site-vector.md) gives

$$
\gamma_c(h)=(c!)^2\frac{(c+1)F_c(H)}H>0.
\tag{12}
$$

Normalize the complete product cokernel row by $L\Omega_B=Q_A$, and normalize the actual critical embedding by the first equation in (7). The [full normal split](depth-zero-normal-split.md) is

$$
LV\mathcal WX=\bigl[t\gamma_c(h)+2(c+1)\delta\bigr]w_T,
$$

where

$$
V=\Omega_A+\Omega_B+(c+1)D,
\qquad
\mathcal W=U_A\Omega_B+U_B\Omega_A.
$$

Using (11), the complete actual projected axial normal is therefore

$$
\boxed{
\nu_T^{\rm ax}
=\frac{2t\gamma_c(h)}{(T+1)(2T+3)}
=\frac{2T\gamma_c(h)}{2T+3}\ne0.
}
\tag{13}
$$

Every denominator and product factor is nonzero in the physical range: $h\ge2c-1>c$, and every selected root has $T\ge c+2\ge4$.

For the actual symmetric traceless direction $G_0=\operatorname{diag}(-1,-1,2)$, the normal is three times the axial normal, because its scalar subtraction is a multiple of the old product. Its standard spin-$T$ quadrupole has highest value $T(2T-1)$. Consequently, in the complete first-factor normalization just specified, the reduced coefficient is exactly

$$
\boxed{
\widetilde\kappa_c(h,T)
=\frac{6\gamma_c(h)}{(2T-1)(2T+3)}
=\frac{6(c!)^2(c+1)F_c(H)}
{H(2T-1)(2T+3)}\ne0.
}
\tag{14}
$$

The coefficient defined using a separate invariant-dual critical-lift normalization differs by its nonzero intertwiner normalization. Its nonvanishing is the same. Equations (13)–(14) use the actual net derivative and complete cokernel, rather than a derivative of the compression polynomial or the artificial scalar-shift family.

## Repair of the entire matched kernel

The accepted [all-label lift theorem](depth-zero-lift-parity.md) exhausts the matched ordinary-compound kernel as the sum of selected, multiplicity-one representations $R_T$. It includes every physical representation boundary. The [selected-root gap](depth-zero-root-gap.md) gives

$$
|T-T'|\ge3
$$

for distinct surviving roots. A relative spin-two normal therefore has no cross block between them. On each self block, (14) is a nonzero multiple of the actual quadrupole operator.

Every surviving $T$ is at least four. The [quadrupole theorem](quadrupole-repair.md) therefore supplies a nonempty open set of symmetric traceless relative directions with invertible self block; its sole positive-spin exception $T=3$ is absent. There are finitely many selected roots at each $(h,c)$, so their nonempty opens intersect in the same irreducible direction space. Choose one such actual relative direction $G$.

In a fixed splitting into the matched kernel, a complementary source, the matched image, and the full cokernel, the complementary matched block is invertible. Its Schur complement under the actual line

$$
\Omega_\varepsilon=\Omega_*+\varepsilon D_G
$$

starts with $\varepsilon$ times the full normal, which is invertible by the preceding paragraph. Thus the determinant of the square map (1) is not identically zero on this line. If the matched kernel was empty, the matched determinant is already nonzero. In either case an actual relative coefficient recombination gives an isomorphism.

The entries of the compound are polynomial in the three original alternating matrices. A nonzero determinant at this witness defines a nonempty Zariski-open subset of the full irreducible actual-net space. This is the required whole-channel genericity, not genericity in independently chosen compound entries.

At fixed $h$, only finitely many $c$ satisfy $2c\le h+1$. The same finite-open intersection argument can first choose $G$ for every occurring pair $(c,T)$ and then choose $\varepsilon$ outside the finitely many determinant zero sets. Hence one relative recombination works on all those depth-zero channels simultaneously. Tensoring with (2) restores every physical symplectic multiplicity.

## Scope of the closure

The all-label depth-zero self-normal and whole-channel injection targets are closed in their complete physical range. The retained body commutator is what eliminates the critical inverse; the crossed skew-insertion lemma is what makes the remaining insertion vanish. The prior signed-weight and scalar-shift formulas remain valid identities, but their positivity is no longer required for this theorem.

Positive-depth channels, the remaining actual raw kernel, eta incidence, incoming boundaries, later corrected transfer terms, and all-dimension propagation remain necessary for the universal RC proposition. No conclusion about those unresolved pieces is inferred from the depth-zero theorem alone.
