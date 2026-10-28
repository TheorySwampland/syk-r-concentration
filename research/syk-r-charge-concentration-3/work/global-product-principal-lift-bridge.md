# The global response product and its missing principal lift

Date: 2026-10-28. Status: the one-cycle assembly and generic no-lift statement below are proved; independent review is pending. This is a bounded interface with the global-section branch. It does not exclude that branch without an additional principal-cycle lift.

The unit [entry](../ENTRY.md) was read in full. The [literal joint-column equations](joint-column-separation.md#exact-evaluation-and-literal-product-test) and the [full response block](global-section-boundary-response.md#the-surviving-full-block-and-actual-restrictions) are inputs. No support theorem is re-reviewed and no finite instance is computed.

## The actual response data

Use the global branch notation

$$
p=2s\ge4,\qquad \dim W=3p+2,\qquad
X=W\oplus\mathbb Ce\oplus\mathbb Cf.
$$

The critical coefficient is the full odd form

$$
F=a_0+e a_e+f a_f+ef\tau_a\in\Lambda^{p+1}X,
\tag{1}
$$

whose four displayed coefficient blocks have degrees $p+1,p,p,p-1$. These are independent full coordinates in the actual four-coefficient line family. The fixed even form is

$$
D_X=(ef+\omega_W)^s,
\qquad D_W=\omega_W^s.
\tag{2}
$$

For a joint-column dual pair $(\xi_0,\xi_1)$, the literal equations include

$$
\deg\xi_i=p+2,\qquad
D_W\xi_i=a_0\xi_i=0,
\qquad a_f\xi_0-a_e\xi_1=0.
\tag{3}
$$

The critical source components have degree p and define

$$
P=u_{a,0}\xi_0+u_{a,1}\xi_1\in\Lambda^{2p+2}W.
\tag{4}
$$

The surviving response description can make P a nonzero scalar multiple of $\operatorname{vol}_S\wedge u(k)$, with $\dim S=2p+1$. Noncritical slot products vanish. These are identities of the actual joint-column response; they do not state that either critical source component is an F-cycle.

## One principal cycle does assemble

Define

$$
\Xi=e\xi_0+f\xi_1\in\Lambda^{p+3}X,
\qquad
U=f u_{a,0}-e u_{a,1}\in\Lambda^{p+1}X.
\tag{5}
$$

The dual conditions (3) imply, for every $\tau_a$,

$$
\boxed{F\Xi=0,\qquad D_X\Xi=0,\qquad U\Xi=-efP.}
\tag{6}
$$

For the first identity, the $a_0$ terms vanish and the remaining cross term is $ef(a_e\xi_1-a_f\xi_0)$. The $ef\tau_a$ term repeats e or f. For the second, expand $D_X=D_W+s,ef\omega_W^{s-1}$ and use (3). The last identity follows directly from the even degrees of the body source and dual components.

Thus the dual pair supplies one actual principal cycle. The missing second cycle is not a matter of interpreting the common factor.

Indeed, direct multiplication gives

$$
FU=e(a_0u_{a,1})-f(a_0u_{a,0})
+ef(a_eu_{a,0}+a_fu_{a,1}).
\tag{7}
$$

Therefore U is an F-cycle precisely when all three displayed body conditions vanish. The actual source equations are instead the four-slot pencil equations in a common quotient by the base image and $D_W$. They do not supply (7).

## A stronger generic no-lift statement

Set $q_F=p+1$. The coefficient (1) is full generic in $\Lambda^{q_F}X$, and

$$
\dim X=3p+4=3q_F+1.
$$

The accepted [degree-q vanishing theorem](../../syk-r-charge-concentration-2/work/upstream-synthesis.md#main-result) therefore gives

$$
H_F^{p+1}=0.
\tag{8}
$$

**Proposition.** On the simultaneous generic coefficient open, if $P\ne0$, there is no $\Delta\in\Lambda^{p+1}X$ satisfying

$$
\Delta\Xi=0,
\qquad F(U+\Delta)=0.
\tag{9}
$$

**Proof.** By (8), any cycle $U+\Delta$ in that degree is an F-boundary. Every boundary multiplied by the cycle $\Xi$ is zero. But (6) and (9) give

$$
(U+\Delta)\Xi=-efP\ne0,
$$

a contradiction. $\square$

In particular, no correction $\Delta=D_Xh$, $h\in X$, can supply this lift: such corrections are product-invisible by $D_X\Xi=0$. Changing the critical source representatives by their scalar $D_W$ gauge is a special case. Even a quotient-cycle premise $FU\in(D_X)$ for the single F is not supplied by the four-slot pencil equations; if such a premise were established, the proposition would still obstruct lifting it to a genuine F-cycle while preserving the nonzero response product.

## Interface with the support exclusion

The [all-dimension product-support theorem](all-dimension-product-support-gap.md) does not apply directly to the body expression (4): it is a sum of two products, one factor is not known to be a principal cycle, and a decomposable output does not control the factors' joint support. Matching its body product degree to an odd multiplier would require degree p+1, but the body dimension $3p+2$ is below that theorem's stated range.

The assembly (5) resolves the sum-of-products issue and gives one actual cycle. Its ambient dimension is still $3q_F+1$, below the support theorem's range $N\ge3q_F+3$. Here (8) provides a stronger direct obstruction to the missing cycle lift, without any support assumption.

The fixed symplectic power $D_X$ must not be identified with the odd multiplier F. The independent critical coefficient (1) is full generic even though $D_X$ is fixed, so (8) applies to F. This does not imply that every odd principal coefficient encoded by the complete normalized four-slot construction is full generic in a different ambient space.

The exact remaining bridge is therefore substantive: a global-section argument would have to force an actual degree-$(p+1)$ F-cycle with the nonzero product (6), possibly after corrections known to annihilate $\Xi$. Such a lift would contradict (8) and eliminate that response. No statement in the current source/dual equations forces it, and no contradiction to the global branch follows merely from its large common-factor tensor.
