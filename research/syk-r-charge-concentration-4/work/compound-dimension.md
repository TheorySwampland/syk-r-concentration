# The full compound dimension and its second normal form

Date: 2026-11-01. Status: the exact weighted-kernel reduction and second-order form below have complete derivations; independent review is pending. No upper bound on the full raw kernel, no nondegeneracy of the retained form, and no RC conclusion is claimed.

The [entry](../ENTRY.md) was read in full. The task remains the exact generic all-odd-$q$, all-$N$ RC proposition. This note uses the accepted polynomial resolution and complete body decomposition as inputs, without another review. It does not compute a finite list of physical parameter instances or numerical matrix ranks.

## The universal polynomial resolution is retained

Put $q=2h+1$, $r=h+1$, $S=\mathbb C[x,y,z]$, and $m=\binom q2$. Let $\Omega$ be an actual ternary linear alternating matrix whose maximal Pfaffian vector $P$ has height three. Write

$$
Q_2=\operatorname{coker}\left[
T=\Lambda^2\Omega:S(-2)\otimes\Lambda^2U
\longrightarrow S\otimes\Lambda^2U^*\right].
$$

The accepted [ordinary-compound resolution](../../syk-r-charge-concentration-3/work/spin-compound-cokernel.md) is valid for every such net:

$$
0\longrightarrow S(-2h-2)
\xrightarrow{P}S(-h-2)\otimes U
\xrightarrow{P\wedge-}S(-2)\otimes\Lambda^2U
\xrightarrow{T}S\otimes\Lambda^2U^*
\longrightarrow Q_2\longrightarrow0.
\tag{1}
$$

Its exact kernel uses height-three Koszul vanishing; it is not a new resolution established here. In particular, for $0\le j\le h+1$,

$$
\dim(Q_2)_j=m(2j+1),
\qquad
\dim(Q_2)_{h+2}=m(2h+5)+q.
\tag{2}
$$

These are Hilbert-function identities, not ranks after body substitution.

## An exact weighted family of square maps

Let $Z=E_{2r}\otimes H_2$ be the full even body. Its complete [Howe decomposition and actual Cartan presentation](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md) give, in the physical source degree $2h$,

$$
\Lambda^{2h}Z=
\bigoplus_{\substack{a,c\ge0\\a+2c\le h+1}}
W_{a,c}\otimes(M_{s,2c})_d,
\qquad
W_{a,c}=V_{\operatorname{Sp}_{2h+2}}(2^a,1^{2c}),
$$

$$
s=h+1-a-2c,\qquad d=s+c-1=h-a-c.
\tag{3}
$$

Terms with $d<0$ are absent. The target degree is $2h+4$, hence relative degree $d+2$. Every symplectic multiplicity in (3) remains.

Define the following actual Cartan map on the actual quotient $Q_2$:

$$
\mathcal A_{a,c}(\Omega):
(Q_2)_c\otimes V_{2s+2c+2}
\longrightarrow
(Q_2)_{s+c+1}\otimes V_{2c}.
\tag{4}
$$

Its degree-$(s+1)$ coefficients are exactly the full Cartan relation of $M_{s,2c}$. The spaces and the multiplication in $Q_2$ use the same $\Omega$; the entries of (4) are not replaced by independent parameters. Put $\kappa_{a,c}(\Omega)=\dim\ker\mathcal A_{a,c}(\Omega)$.

**Weighted-kernel identity.** The complete raw second-compound kernel satisfies

$$
\boxed{
\dim X_\Omega
=q+\sum_{a,c}\dim W_{a,c}\,\kappa_{a,c}(\Omega).}
\tag{5}
$$

For every nontrivial body type $a+c>0$, (4) is square, with both dimensions exactly

$$
\boxed{m(2c+1)(2s+2c+3).}
\tag{6}
$$

For $(a,c)=(0,0)$, the source dimension is $m(2h+5)$ and the target dimension is $m(2h+5)+q$.

To prove these statements, tensor (1) with one complete $M_{s,2c}$ and take internal degree $d+2$. The incoming canonical term is $U\otimes(M_{s,2c})_{d-h}$. Since $d-h=-a-c$, it is absent unless $a=c=0$. In the invariant channel it is $U$, and $P\wedge U$ is injective: the degree-$h$ invariant body piece is still the free polynomial piece, and the Pfaffian coefficients span $U$. This accounts for precisely the first term $q$ in (5).

The remaining kernel is $\operatorname{Tor}_1^S(Q_2,M_{s,2c})_{d+2}$. Compute the same Tor with the complete body resolution, whose relative shifts are $0,s+1,s+2c+2,2s+2c+3$. Its second free term has coefficient degree $d+2-(s+2c+2)=-c-1<0$, so there is no incoming term. Its first map is exactly (4). This proves (5), retaining every incoming term rather than assuming flat exterior substitution.

If $a+c>0$, both degrees in (4) are at most $h+1$. Formula (2), together with the dimensions of its two binary representations, gives (6). In the invariant channel its target degree is $h+2$, giving the stated excess $q$.

Consequently the proposed sufficient eta budget is exactly the following weighted nullity target:

$$
\boxed{
\sum_{a,c}\dim W_{a,c}\,\kappa_{a,c}(\Omega)
\le D_q-q,
\qquad D_q=\binom{q+4}{4}+2\binom{q+3}{4}.}
\tag{7}
$$

The expression for $D_q$ is the [rank-three exterior-shadow threshold](eta-rank-three-shadow.md), simplified by Pascal's identity. Equation (7) is not proved here. In particular, any type with $\dim W_{a,c}>D_q-q$ must have zero nullity if this coarse strategy is to work; a small multiplicity kernel in a large symplectic type cannot be ignored.

The known matched-spin Pell family has an exponentially large nontrivial body kernel, although it has exactly the polynomial resolution (1) and Hilbert function (2). The [accepted resonance theorem](../../syk-r-charge-concentration-3/work/pfaffian-spin-resonance.md) even gives a multiplicity exceeding $\binom{2q+3}{4}$ on its infinite family. This exceeds $D_q$: splitting a $(2q+3)$-set into sizes $q+3$ and $q$ gives

$$
\binom{2q+3}{4}\ge\binom{q+3}{4}+q\binom{q+3}{3}
\ge3\binom{q+3}{4}+\binom{q+3}{3}=D_q
\quad(q\ge2).
$$

Thus the resolution and its numerical invariants alone cannot imply (7). An actual body-rank argument must distinguish the chosen net from those matched resonances. This does not disprove a generic bound.

## The first normal map and its exact domain

The following calculation works on the whole even critical body, or on a self-dual body isotypic summand. Use its top-wedge pairing to identify the target of $T$ with the dual of its source. Then $T$ is self-adjoint. Multiplication by the skew form $\Omega$ is adjoint to its actual contraction $c_\Omega$ under compatible Pfaffian normalization.

Let $\alpha_i=\nabla_\Omega P_i$. The accepted identities are

$$
T\alpha\beta=\Omega(P\beta),\qquad
c_\Omega(\alpha\beta)=hP\beta.
\tag{8}
$$

Let $G$ be a space of canonical gradient cycles $g=\alpha\beta$ with $P\beta=0$, keeping a fixed linear choice of the coefficient vectors $\beta$. Put $K=\ker T$ and $\tau=c_\Omega|_K$.

For an actual matrix direction $D$, write $\Omega_t=\Omega+tD$, and use the actual Pfaffians and gradients $P_t,\alpha_t$. Define

$$
P_t\beta=t\chi_D(g)+O(t^2).
$$

The [spin-four normal calculation](spin-four-normal-action.md) and [pairing interface](spin-four-pairing.md) retain the exact identity

$$
\nu_D(g)=[\Omega\chi_D(g)]\in\operatorname{coker}T,
\qquad
\langle\nu_D(g),y\rangle=\langle\chi_D(g),\tau y\rangle
\quad(y\in K).
\tag{9}
$$

In particular define

$$
G_D=\{g\in G:\chi_D(g)\perp\tau(K)\}.
\tag{10}
$$

This is exactly the kernel of the full first normal map on $G$. It must not be replaced by $\ker\chi_D$. The first normal form is identically zero on $G\times G$, since $\tau G=0$.

## A second normal form requiring no second Pfaffian jet

For $g\in G_D$, choose an actual source $v_g$ satisfying

$$
Tv_g=-\Omega\chi_D(g).
\tag{11}
$$

Such a choice exists precisely by (9) and self-adjointness of $T$. A first-order lift of $g$ is supplied by

$$
\widehat g(t)=\alpha_t\beta+t v_g,
\qquad T_t\widehat g(t)=O(t^2),
\qquad T_t=\Lambda^2\Omega_t.
\tag{12}
$$

**Second-order identity.** The second normal obstruction, paired with another leading gradient class $g'\in G_D$, is the symmetric lift-independent form

$$
\boxed{
\mathscr N_D^{(2)}(g,g')
=h\langle\chi_D(g),\chi_D(g')\rangle
-\langle v_g,Tv_{g'}\rangle.}
\tag{13}
$$

All pairings in (13) are the actual full body pairings. In particular the formula keeps the ordinary-compound repair in (11); it is not a positive norm formula.

For the derivation, use (8) at every $t$:

$$
\langle\alpha_t\beta',T_t\alpha_t\beta\rangle
=h\langle P_t\beta',P_t\beta\rangle.
$$

Expand $\langle\widehat g'(t),T_t\widehat g(t)\rangle$ to order two. Its four terms are the preceding expression, the two cross terms containing one $v$, and the term containing both $v$'s. Their order-two coefficient is

$$
h\langle\chi',\chi\rangle
+\langle\chi',c_\Omega v_g\rangle
+\langle c_\Omega v_{g'},\chi\rangle
+\langle v_{g'},Tv_g\rangle.
$$

Equation (11) cancels one cross term and turns the other into minus the last pairing, giving (13). Since $T_t\widehat g(t)$ already starts at order two, this coefficient pairs the actual second obstruction with the leading class $g'$. Every second derivative of the Pfaffian or its gradient cancels from the result.

Changing a solution of (11) by an element of $K$ leaves (13) unchanged. More general first-order lift changes alter the second obstruction by the image of the first normal map; pairing with $G_D\subseteq\ker\nu_D$ removes that ambiguity because the normal map is self-adjoint. Thus (13) is a well-defined restricted second-page form. Its nondegeneracy would exclude every nonzero leading class in $G_D$ at second order, but nondegeneracy is not established here.

## The retained higher-factor radical

The repair form itself has an exact description of its radical. Put

$$
H_0=\{\chi:\Omega\chi\in\operatorname{im}T\}=\tau(K)^\perp,
$$

and on this full space choose $v_\chi$ with $Tv_\chi=-\Omega\chi$. Define

$$
\mathscr G(\chi,\psi)
=h\langle\chi,\psi\rangle-\langle v_\chi,Tv_\psi\rangle.
\tag{14}
$$

Let $K^{\rm corr}=T-\Omega c_\Omega/h$ be the actual corrected second compound of the first pure factor. Then

$$
\boxed{\operatorname{rad}\mathscr G
=c_\Omega(\ker K^{\rm corr}).}
\tag{15}
$$

The harmless nonzero scalar $-1/h$ does not change the displayed subspace. To prove (15), observe that

$$
\mathscr G(\chi,\psi)
=h\left\langle\chi+\frac1h c_\Omega v_\chi,\psi\right\rangle.
$$

It vanishes for every $\psi\in H_0$ exactly when $\chi+c_\Omega v_\chi/h$ belongs to $H_0^\perp=\tau(K)$. Subtracting a suitable element of $K$ from $v_\chi$ then gives a repair $v$ with $c_\Omega v=-h\chi$, and its equation $Tv=-\Omega\chi$ is precisely $K^{\rm corr}v=0$. Conversely such a corrected-kernel vector gives zero in (14).

The actual image $P\beta$ lies in this radical, since $K^{\rm corr}\alpha\beta=0$ and $c_\Omega\alpha\beta=hP\beta$. Hence (14) descends to the actual scalar quotient by that image. Its remaining radical is the trace image of the pure-factor second Tor, with the canonical gradient boundaries removed. This is the same higher-factor obligation retained by the [next-Tor connecting theorem](../../syk-r-charge-concentration-3/work/spin-compound-next-tor.md), now appearing as the exact second normal obstruction.

Equation (13) is the restriction of (14) along $\chi_D:G_D\to H_0$. Even injectivity of $\chi_D$ after quotienting (15) would not by itself prove that this restricted form is nondegenerate: an injective subspace of a nondegenerate bilinear space can be isotropic. No such positivity or transversality is assumed.

## Remaining global task

The weighted square maps (4) are a full finite description of what the coarse eta budget requires, including every symplectic multiplicity and the origin Tor. The new second-order identity gives a concrete continuation of the spin-four deformation when the first normal observation is insufficient. Neither supplies the required ranks automatically.

The accompanying [critical next-kernel graph](compound-resolution.md) retains a smaller exact model in the primitive two-form body channel. An actual upper bound in (7), or a nondegeneracy theorem for the relevant normal form together with the other body channels, remains necessary. Full eta incidence, incoming boundaries, higher compounds, and the all-dimension RC induction are not replaced by this calculation.
