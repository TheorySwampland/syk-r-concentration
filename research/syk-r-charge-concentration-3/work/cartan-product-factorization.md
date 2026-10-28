# Product factorization forced by the actual Cartan cycle

Date: 2026-10-28. Status: the full coefficient reduction below is proved. A fixed transport whose quadratic Cartan potential vanishes identically is forced into the critical product-derivation problem, with its response lifted before the actual base quotient. The final classification of that critical problem is a separate input, identified in the last section. A moving line value depending on the omitted coefficients is not treated as fixed.

The unit [entry](../ENTRY.md) was reread in full during this branch. No finite physical parameter enumeration or numerical rank certificate is used. The earlier branch notes remain unchanged.

## Fixed actual transport

Put

$$
p=2s\ge4,\quad \dim W=3p+2,\quad E=\Lambda W,
\quad D=L_W^{p/2},\quad T=E_{2p}/DE_p.
$$

The one-layer coefficient degrees and source degrees are

$$
(a_a,a_b,a_c,a_d)=(p,p+1,p+1,p+2),
\qquad r_g=2p-a_g.
$$

Use the actual source

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2}
$$

and the full coefficient space $\mathcal A=\bigoplus_gE_{a_g}$. Multiplication into $T$ is denoted by $m$, and its projection through the same actual base $CZ$ by $\overline m$.

Let $\mathsf T:\mathcal A\to P$ be a coefficient-linear map satisfying

$$
\mathsf T(D\zeta\text{ in slot }g)=0
\quad\text{for every input slot }g
\text{ and }\zeta\in E_{a_g-p},
\tag{1}
$$

where the assertion concerns the entire output vector of $\mathsf T$ on that single-slot input. Every actual zero-first-free transport satisfies (1): such an input acts trivially after base division, and the paired column map $J$ is injective.

The omitted coefficient space is

$$
\mathcal E=\bigoplus_gE_{a_g-1}.
$$

Assume the common-factor cycle identity

$$
\boxed{\overline m(v\tau,\mathsf T(v\tau))=0
\quad\text{for every }v\in W,\ \tau\in\mathcal E.}
\tag{2}
$$

This is necessary when the fixed transport's quadratic Cartan potential

$$
\left[\sum_g\tau_g\mathsf T_g(v\tau)\right]
$$

vanishes identically: multiply that boundary identity by $v$. The reduction below only uses the weaker cycle identity (2).

## An elementary common-factor span

For positive integers $a,b$ with $a+b\le\dim W$, let $U_{a,b}$ be the linear span in $E_a\otimes E_b$ of tensors $\xi\otimes\eta$ in which $\xi,\eta$ are decomposable and have a common vector factor.

**Lemma.** Exterior multiplication has exactly this kernel:

$$
\boxed{U_{a,b}=\ker[E_a\otimes E_b\longrightarrow E_{a+b}].}
\tag{3}
$$

**Proof.** Every common-factor tensor wedges to zero. In a fixed basis, every pair of monomials with overlapping support is already such a tensor. Modulo their span, only disjoint-support pairs remain.

Fix their union of size $a+b$. Exchanging one basis vector $e_i$ from the first factor with one $e_j$ from the second factor gives a relation from the common-factor tensor

$$
((e_i+e_j)\wedge\xi')\otimes
((e_i+e_j)\wedge\eta'),
$$

where $\xi'$ and $\eta'$ are the products of the remaining disjoint basis vectors. Its expansion contains two overlapping pairs, which are already zero, and the two exchanged disjoint pairs. Their signs are exactly those imposed by exterior multiplication. Such exchanges connect every partition of the fixed union into subsets of sizes $a,b$. The quotient therefore has at most one dimension for each union. Exterior multiplication maps it onto the corresponding monomial basis of $E_{a+b}$, proving equality. $\square$

When $a=b$, symmetrize (3). The factor swap acts on the exterior-product quotient by $(-1)^a$. Hence common-factor symmetric tensors span

$$
\begin{cases}
\ker[\operatorname{Sym}^2E_a\to E_{2a}],&a\text{ even},\\
\operatorname{Sym}^2E_a,&a\text{ odd}.
\end{cases}
\tag{4}
$$

All the spanning pairs in this proof are decomposable. A finite subfamily can therefore be chosen to span each kernel in (3)--(4). No enumeration of the pairs is needed.

## Lift of the response before base division

Write $\mathsf T_{gh}:E_{a_h}\to P_g$ for its blocks. The symmetric response on the input pair $g,h$ is

$$
\mathscr S_{gh}(\xi,\eta)
=\xi\,\mathsf T_{gh}(\eta)
+\eta\,\mathsf T_{hg}(\xi)
\quad\text{in }T.
\tag{5}
$$

For $g=h$, this is the usual symmetric polarization. Varying the omitted tuple in (2), with the vector factor $v$ held fixed, gives

$$
\mathscr S_{gh}(\xi,\eta)\in CZ
\quad\text{whenever }\xi,\eta\text{ have that common factor}.
\tag{6}
$$

For a decomposable pair, the same response also lies in the actual two-carrier sum

$$
\xi P_g+\eta P_h\subseteq T.
$$

The full projected rank gap and carrier incidence in [grassmannian-normal-gap.md](grassmannian-normal-gap.md) imply that, for each fixed such pair, one nonempty actual base open satisfies

$$
CZ\cap(\xi P_g+\eta P_h)=0.
\tag{7}
$$

Choose the finite spanning families from (3)--(4), for all ten input-slot pairs, and intersect their nonempty base opens. The same fixed actual base then makes every response (6) zero already in $T$. By linearity, it vanishes on the whole corresponding exterior-product kernel. This uses a finite common base open, rather than an unproved assertion of simultaneous two-carrier avoidance for all possible carriers.

Consequently there are unique linear maps

$$
\Delta_{gh}:E_{a_g+a_h}\longrightarrow T
\tag{8}
$$

such that

$$
\boxed{\mathscr S_{gh}(\xi,\eta)=\Delta_{gh}(\xi\eta)}
\tag{9}
$$

for $g\ne h$ and for the two even diagonal slots. The odd diagonal responses vanish identically. This is an actual response identity before base division. It is not obtained by asserting that a quadratic identity extends from a spanning set of coefficient vectors; the relevant quadratic kernel is identified and spanned explicitly in (3)--(4).

## The top degree removes every noncritical block

Condition (1) forces each map in (8) to kill the corresponding $D$-multiple. Indeed, substitute $\xi=D\zeta$ into (5). Its first term is a $D$-multiple, and its second term is zero by (1). Thus

$$
\Delta_{gh}(D\zeta\eta)=0.
$$

Products $\zeta\eta$ span $E_{a_g+a_h-p}$, so

$$
\boxed{\Delta_{gh}\text{ factors through }(E/(D))_{a_g+a_h}.}
\tag{10}
$$

The actual quotient $E/(D)$ vanishes above degree $2p$. At degree $2p+1$ this is the central isomorphism $D:E_{p+1}\to E_{2p+1}$; multiplying by vectors gives surjectivity in every higher degree. Therefore (10) is zero whenever $a_g+a_h>2p$. The only exceptional pair is $g=h=a$.

Remove the critical block $\mathsf T_{aa}$ from $\mathsf T$, calling the remaining map $\mathsf T'$. Every symmetric response of $\mathsf T'$ is now zero in $T$: the noncritical responses vanished by (10), and its critical diagonal block is zero by definition. In particular,

$$
\overline m(\theta,\mathsf T'(\theta))=0
\quad\text{for every }\theta\in\mathcal A.
$$

The full actual coefficient-linear universal-syzygy vanishing theorem in [grassmannian-normal-gap.md](grassmannian-normal-gap.md), alternatively [principal-order-descent.md](principal-order-descent.md), gives $\mathsf T'=0$.

**Theorem.** On one actual base open, every map satisfying (1)--(2) is pure critical. Its only nonzero possible block is

$$
R=\mathsf T_{aa}:V\to V,
\qquad V=E_p/\mathbb CD,
$$

and there is a linear map $\Delta:T\to T$ satisfying

$$
\boxed{\xi R(\eta)+\eta R(\xi)=\Delta(\xi\eta)
\quad\text{in }T\quad(\xi,\eta\in V).}
\tag{11}
$$

Every noncritical input column and every noncritical output row has vanished, not just the two odd diagonal blocks. The map $\Delta$ is unique because products of degree-$p$ forms span $T$.

## The exact critical structure

Equation (11) says that $R$ on degree one and $\Delta$ on degree two form a graded derivation of the algebra

$$
\mathbf k\oplus V\oplus T,
$$

whose nonconstant product is the actual multiplication $\operatorname{Sym}^2V\to T$ and whose products with $T$ are zero. In particular, formal exponentiation gives

$$
\mu(e^{tR}\xi,e^{tR}\eta)=e^{t\Delta}\mu(\xi,\eta).
\tag{12}
$$

This follows by differentiating both sides and using (11), with equality at $t=0$. Thus $e^{tR}$ preserves every multiplication-rank stratum in $V$. This is a property of the projected multiplication tensor; no raw Grassmannian-preserver theorem has been silently transferred to it.

The remaining classification statement is precise: every $R$ satisfying (11) should be the action on $V$ of a conformal symplectic derivation of $E$. Scalar multiples of the identity on $V$ are included by scalar vector derivations. The separate geometry note [critical-product-derivation.md](critical-product-derivation.md) is the designated proof of this classification; this branch does not duplicate its argument.

## Consequence once the critical classification is applied

Take a fixed nonzero actual line kernel $k=xu_0+yu_1$ invisible to every corrected free first direction, with its unique transport

$$
J\mathsf T_k(\theta)=(F_\theta u_0,F_\theta u_1).
$$

It satisfies (1) and the normalization

$$
\mathsf T_k(a)=-u_0,\qquad \mathsf T_k(b)=-u_1.
\tag{13}
$$

If its quadratic Cartan potential were identically zero in the omitted tuple, it would satisfy (2). The theorem above reduces it to (11). Applying the separate critical classification turns it into a pure critical conformal symplectic derivation transport. The complete actual exclusion in [global-section-derivation-closure.md](global-section-derivation-closure.md) then makes $\mathsf T_k=0$, and (13) gives $k=0$, a contradiction.

Thus, conditional only on that separately supplied critical classification, no nonzero fixed first-free-invisible line kernel has an identically vanishing quadratic Cartan potential. The same implication already follows from the weaker assumption that its quadratic potential is a Cartan cycle for every omitted tuple.

This statement does not make the line value of a generic global section independent of the omitted tuple. The homogeneous moving-kernel condition in [global-section-second-obstruction.md](global-section-second-obstruction.md) evaluates the transport and its line value at the same varying $\tau$; it does not supply the fixed-map identity (2) for each coefficient of that line value. No generic moving-kernel exclusion or RC conclusion is claimed here.
