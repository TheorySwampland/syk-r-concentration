# Global section consequence of universal coefficient faithfulness

Date: 2026-10-28. Status: the generic branch with at most one linear pencil generator is excluded by the first compatible derivative. The higher-dimensional pencil branch remains unresolved. The full universal coefficient-linear vanishing theorem is used as an input, with its stated pending independent review; it is not re-proved here.

The unit [entry](../ENTRY.md) was read in full. This continuation retains the actual omitted coefficients, the common base quotient, and the restriction of one global source section. It uses no finite parameter instance, exterior matrix enumeration, or numerical rank certificate.

## Input and coefficient convention

Put $p=2s\ge4$, $\dim W=3p+2$, $E=\Lambda W$, and $D=L_W^s$. Retain the actual spaces

$$
T=(E/(D))_{2p},\qquad \bar T=T/CZ,
$$

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
\qquad
Z=E_{p-1}\oplus E_{p-2}^{\oplus2}\oplus E_{p-3}.
$$

The base has coefficient degrees $(p+1,p+2,p+2,p+3)$. Work on the nonempty actual base open on which $C$ is injective and the universal coefficient theorem in [grassmannian-normal-gap.md](grassmannian-normal-gap.md) applies. The independently derived [principal-order-descent.md](principal-order-descent.md) supplies the same input.

Write

$$
\mathcal A_{\mathrm{raw}}=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2},
\qquad
\mathcal A=(E_p/\mathbb CD)\oplus(E_{p+1}/DW)^{\oplus2}\oplus(E_{p+2}/DE_2),
$$

and let $F_\theta:P\to\bar T$ be the actual product map. The input theorem is

$$
\boxed{F_\theta L(\theta)=0\text{ for every }\theta\in\mathcal A
\quad\Longrightarrow\quad L=0}
\tag{1}
$$

for an arbitrary coefficient-linear $L:\mathcal A\to P$, with no transfer-rank or operator-order restriction.

The raw and reduced coefficient conventions do not leave a loophole in applying (1). Suppose a linear $L:\mathcal A_{\mathrm{raw}}\to P$ satisfies the same diagonal identity. For every redundant direction $\lambda$ with $F_\lambda=0$, polarization gives

$$
F_\theta L(\lambda)=0\qquad\text{for every }\theta.
$$

The combined coefficient action on $P$ is injective because one generic pair has injective joint-column map. Hence $L(\lambda)=0$. In particular $L$ factors through $\mathcal A$, and (1) applies. The same reasoning covers any additional redundant direction of the actual product map.

## The full omitted span

For fixed base and two generic first layers $a,b$, put

$$
A=F_a,\qquad B=F_b,\qquad
K_j=\ker[(xA+yB):P\otimes\mathbb K[x,y]_j\longrightarrow\bar T\otimes\mathbb K[x,y]_{j+1}],
$$

where $\mathbb K$ is the rational function field in the actual first-layer coefficients. The sign $B=-\bar F_e$ in the geometric convention is absorbed into $b$. On the inherited open,

$$
J:P\longrightarrow\bar T^2,\quad u\longmapsto(Au,Bu)
\quad\text{is injective},\qquad K_0=0.
$$

The omitted coefficient space is exactly

$$
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1}.
$$

For $k=xu_0+yu_1\in K_1$ set

$$
\Gamma_k(\theta)=[(F_\theta u_0,F_\theta u_1)]
\in\mathcal R:=\bar T^2/J(P).
$$

The corrected first free response is the actual polarization

$$
\widehat E_k(\tau)(v)=\Gamma_k((v\tau_g)_g),
\qquad \tau\in\mathcal E,\quad v\in W.
\tag{2}
$$

Every basis monomial of $E_{a_g}$ is $v\wedge\tau_g$ for an allowed $v$ and $\tau_g\in E_{a_g-1}$. Taking the other coefficient slots zero shows that these directions span all of $\mathcal A_{\mathrm{raw}}$, hence also $\mathcal A$. Consequently

$$
\widehat E_k=0\quad\Longleftrightarrow\quad\Gamma_k=0.
\tag{3}
$$

This is a statement about the span of all $(v,\tau)$; it does not replace the actual simultaneous dependence on one tuple $\tau$ in the extension equation.

## Exclusion of the rank-one branch

**Theorem.** On the preceding actual generic base open, suppose the generic pencil has $\dim_{\mathbb K}K_1=1$. Then its nonzero generator has a nonzero corrected first free response. For generic omitted coefficients $\tau$, the complete first compatible obstruction is injective. In particular,

$$
H^0(\mathbb P(U),\mathcal K(1))=0
\tag{4}
$$

for generic actual coefficients on this branch. The same conclusion holds immediately when $K_1=0$.

**Proof.** Choose a generator $0\ne k\in K_1$. If $\widehat E_k=0$, (3) and the coefficient-action identification in [pencil-generator-constraint.md](pencil-generator-constraint.md) imply that every induced operator $D_\theta:Q_1\to Q_2$ kills $k$. The rank-one descent theorem in that note therefore supplies a nonzero coefficient-linear $L$ with $F_\theta L(\theta)=0$. After the coefficient reduction above, this contradicts (1). Thus $\widehat E_k\ne0$.

The full line map contains $Cz$ as well as $(xA+yB)u$. Since $C$ is injective, projection onto $u$ identifies its kernel with $K_1$: the required $z$ is uniquely determined. Its one-dimensional line kernel is independent of the omitted tuple $\tau$.

The exact corrected first obstruction from [transverse-separation.md](transverse-separation.md) is affine in that tuple. For this fixed generator it has the form

$$
\widehat\Phi_\tau(k)=c(k)+\widehat E_k(\tau)
\tag{5}
$$

in the fixed compatible target, up to the common harmless sign of the free term. Here $c(k)$ includes the actual coefficient derivative and the derivative of the chosen canonical global lift. No term is discarded. Because $\widehat E_k\ne0$, the vanishing set of (5) is empty or a proper affine subspace of $\mathcal E$. Thus generic $\tau$ gives a nonzero obstruction. Every nonzero element of the one-dimensional line kernel is a scalar multiple of $k$, even if that scalar depends rationally on $\tau$, and hence has nonzero obstruction there as well.

Finally, [second-jet-compatibility.md](second-jet-compatibility.md) proves that restriction from the global kernel to this fixed symplectic line is injective under exactly the retained $C$ and $J$ injection hypotheses. Every global section must give a first-compatible line value. Since no nonzero such value exists for generic $\tau$, the global kernel is zero. The argument over the coefficient function field gives a nonempty Zariski-open set after denominators are cleared. $\square$

The contraction-shadow theorem in [joint-column-separation.md](joint-column-separation.md) strengthens the properness statement: every nonzero $\widehat E_k$ has rank at least $p=2s$. Therefore, for fixed generic base and layers in this rank-one branch, the omitted tuples permitting a global section lie in an affine subspace of codimension at least $2s$, or form the empty set. No second-obstruction assertion is needed for this exclusion.

Equivalently, any remaining generic global-section obstruction must occur on a branch with

$$
\boxed{\dim_{\mathbb K}K_1\ge2.}
\tag{6}
$$

This is a conditional restriction on a possible surviving branch, not a proof that this branch occurs.

## Exact incidence criterion in higher dimension

For arbitrary $K=K_1$, retain the same affine compatible map

$$
\widehat\Phi_\tau:K\longrightarrow V,
\qquad \widehat\Phi_\tau(k)=c(k)+\widehat E_k(\tau).
$$

For each $r\ge0$, define the locally constructible compatible stratum

$$
X_r=\{[k]\in\mathbb P(K):\operatorname{rank}\widehat E_k=r,
\ -c(k)\in\operatorname{im}\widehat E_k\}.
\tag{7}
$$

At a point of $X_r$, the allowed omitted tuples form an affine space of dimension $\dim\mathcal E-r$. Hence the incidence over $X_r$ has dimension

$$
\dim X_r+\dim\mathcal E-r.
\tag{8}
$$

In particular, the following is a sufficient criterion for generic first-compatible injection:

$$
\boxed{X_0=\varnothing,\qquad \dim X_r<r\quad\text{for every }r>0.}
\tag{9}
$$

It retains both the rank-zero stratum and the actual constant compatibility term. Merely knowing that every nonzero $\widehat E_k$ has positive rank does not establish (9), because a surviving line value can change with $\tau$.

The uniform positive-rank floor supplies the useful conditional consequence

$$
\dim K_1\le2s\text{ and }X_0=\varnothing
\quad\Longrightarrow\quad
\widehat\Phi_\tau\text{ is generically injective}.
\tag{10}
$$

Indeed every positive stratum has $\dim X_r\le\dim K_1-1<2s\le r$. Equation (1) proves $X_0=\varnothing$ when $\dim K_1=1$ by the theorem above. It has not been shown to do so for larger $K_1$.

## Higher-rank boundary

For $\dim K_1>1$, the equation $D_\theta[k]=0$ means that $\mathscr D_\theta k$ is a linear combination of $xK_1+yK_1$. These corrections can mix different line generators. The projective endpoint descent used in the rank-one proof therefore does not follow. In particular, $Q_2=0$ alone cannot be turned into a universal coefficient-linear $L$.

The exact alternative remains the second Cartan criterion

$$
H^0(\mathbb P(U),\mathcal K(1))
\cong\ker\left[\Theta_g:\ker\widehat\Phi_\tau
\longrightarrow\mathcal C_1(R_0)_{4s-1}\right]
\tag{11}
$$

from [second-jet-compatibility.md](second-jet-compatibility.md). All first source corrections and all second terms in that formula remain necessary. The companion continuation notes investigate the higher-rank pencil geometry and the common-source polynomial compatibility; neither a general splitting theorem nor independent corrections in separate transverse directions may replace (11).

The rank-one branch is therefore settled, conditional only on the cited universal coefficient theorem and the accepted exact jet reductions. The remaining research obligation is genuinely higher-dimensional: establish (9), or prove injectivity of the actual second obstruction on its surviving compatible kernel.
