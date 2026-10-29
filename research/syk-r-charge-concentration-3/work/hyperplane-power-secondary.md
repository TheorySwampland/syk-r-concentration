# Hyperplane power and secondary map

Date: 2026-10-28. Status: the chain identifications and dual formula below are complete algebraic derivations. They do not prove generic injection for the two-form-power witness.

The [entry](../ENTRY.md) was reread in full. This note concerns a possible first failure of the all-dimensional concentration statement. It leaves the earlier full-kernel pole work frozen and uses no finite-parameter exterior rank calculation. The direct primitive quotient is recorded separately in [Hyperplane power primitive](hyperplane-power-primitive.md); the string and parity analysis is in [Hyperplane power string](hyperplane-power-string.md).

## Setup

Write

$$
q=2s+1,\qquad N=2p+q+1,\qquad p\ge q+1,
\qquad m=p+s.
\tag{1}
$$

Choose a decomposition

$$
V=Z\oplus\mathbb Cz\oplus\mathbb Ce,\qquad
\dim Z=2m,
$$

a nondegenerate two-form $\omega\in\Lambda^2Z$, and put

$$
B=\omega^s,\qquad
A=A_0+zA_1,\qquad
C=A_0+zA_1+eB,
\tag{2}
$$

where $A_0\in\Lambda^q Z$ and $A_1\in\Lambda^{q-1}Z$. Thus $W=Z\oplus\mathbb Cz$ has dimension $N-1$, and $\omega$ has maximal rank on $W$.

At a first possible failure in dimension $N$, generic $A_0$ is concentrated in the even-dimensional window

$$
H_{A_0}^r(Z)=0\qquad
\text{unless }p\le r\le p+q-1.
\tag{3}
$$

The derivation below only uses the indicated lower-degree vanishings until the dual formula. A generic pair $(A_0,A_1)$ can also be chosen so that $A$ lies in the preceding odd-dimensional concentration open set: the inverse image of the generic open set for $A_0$ and the generic open set for $A$ intersect in the irreducible parameter space.

Set

$$
\mathcal V=H_{A_0}^p(Z),\qquad
\mathcal V^\vee_{\mathrm{top}}=H_{A_0}^{p+q-1}(Z),
\qquad
\mathcal U=H_{A_0}^{p+q-2}(Z).
\tag{4}
$$

Top wedge on $Z$ identifies the first two spaces dually. Let

$$
a=A_1\wedge-:\mathcal V\longrightarrow
\mathcal V^\vee_{\mathrm{top}},
\qquad
b=B\wedge-:\mathcal V\longrightarrow
\mathcal V^\vee_{\mathrm{top}}.
\tag{5}
$$

These are actual cohomological maps.

## Bottom cohomology after one extension

Every degree-$p$ form on $W$ has the shape $x+zu$, with $x\in\Lambda^p Z$ and $u\in\Lambda^{p-1}Z$. Since $q$ is odd,

$$
A(x+zu)=A_0x+z(A_1x-A_0u).
\tag{6}
$$

Consequently projection to $x$ induces a canonical isomorphism

$$
\boxed{H_A^p(W)\ \cong\ \ker a.}
\tag{7}
$$

Indeed, a class $[x]\in\ker a$ admits $u$ with $A_0u=A_1x$, and then $x+zu$ is a cycle. Choices of $u$ differ by an $A_0$-cycle of degree $p-1$, hence by an $A_0$-boundary by (3). Changing $x$ by $A_0t$ changes the lift by the boundary $A t$, up to such a $z$-boundary.

For injectivity, a cycle whose $x$-component is an $A_0$-boundary can first be adjusted by an $A$-boundary to remove $x$. Its remaining $u$ is then an $A_0$-cycle of degree $p-1$ and is removed by a $z$-boundary. No assertion about the rank of $a$ is needed.

## Secondary connecting map

Let

$$
K=\ker a\cap\ker b\subset\mathcal V.
\tag{8}
$$

For $v=[x]\in K$, choose actual forms $u,v_B\in\Lambda^{p-1}Z$ satisfying

$$
A_0u=A_1x,\qquad A_0v_B=Bx.
\tag{9}
$$

Define

$$
\boxed{
\delta_{A_1,B}(v)
=
[B u-A_1v_B]\in\mathcal U.}
\tag{10}
$$

This is a well-defined linear map. Its representative is closed because the two even multipliers commute:

$$
A_0(Bu-A_1v_B)=BA_1x-A_1Bx=0.
$$

Changing $u$ or $v_B$ by an $A_0$-cycle changes (10) by a boundary, since $H_{A_0}^{p-1}(Z)=0$. Changing $x$ to $x+A_0t$ permits the choices $u+A_1t$ and $v_B+Bt$, which leave the expression unchanged.

The actual bottom multiplication kernel is exactly

$$
\boxed{
\ker\!\left(
B:H_A^p(W)\longrightarrow H_A^{p+q-1}(W)
\right)
\ \cong\
\ker\!\left(\delta_{A_1,B}:K\longrightarrow\mathcal U\right).}
\tag{11}
$$

To see this directly, lift $[x]\in\ker a$ to $\alpha=x+zu$. If $B[\alpha]=0$, its $Z$-component shows $b[x]=0$, so $[x]\in K$. Subtracting the incoming boundary $A v_B$ gives

$$
B(x+zu)-A v_B=z(Bu-A_1v_B).
\tag{12}
$$

The right side is an $A$-boundary precisely when its $Z$ coefficient is an $A_0$-boundary, because the ambiguity from a nonzero $Z$ part of the boundary lies in $A_1H_{A_0}^{p-1}(Z)=0$. This is exactly $\delta_{A_1,B}[x]=0$.

Thus singularity of $b$ on the even-dimensional cohomology is not failure of the required odd-dimensional injection. The class must lie in the common kernel $K$, and its secondary value must also vanish.

## Full two-extension complex

The same formula identifies the critical cohomology in dimension $N$ without suppressing any channel. A degree-$p$ form on $V$ is

$$
x+zu+ev+zew.
$$

With $z$ written before $e$, the actual differential is

$$
\begin{aligned}
C(x+zu+ev+zew)
={}&A_0x
+z(A_1x-A_0u)
+e(Bx-A_0v)\\
&+ze(A_0w+A_1v-Bu).
\end{aligned}
\tag{13}
$$

Its four cycle equations are therefore

$$
A_0x=0,\quad
A_0u=A_1x,\quad
A_0v=Bx,\quad
A_0w=Bu-A_1v.
\tag{14}
$$

Projection to $[x]$ gives

$$
\boxed{H_C^p(V)\ \cong\ \ker\delta_{A_1,B}.}
\tag{15}
$$

Surjectivity follows by choosing $u,v,w$ in (14). For injectivity, successively remove an $A_0$-boundary $x$, then the closed degree-$p-1$ components $u,v$, then the closed degree-$p-2$ component $w$, using (3) and the corresponding $C$-boundaries. Thus (15) retains the incoming boundaries in every channel.

Since $N=2p+q+1$, degree $p$ is immediately below the allowed closed window in dimension $N$. Equation (15) is an exact reformulation of the required vanishing for this structured witness family. It is not an independent rank theorem.

If a linear right inverse $h$ of $A_0$ on its boundary space is fixed, the secondary map can also be written

$$
\delta_{A_1,B}[x]
=
[B\,h(A_1x)-A_1\,h(Bx)].
\tag{16}
$$

The right inverse is only applied to the two boundaries specified by $[x]\in K$. The cohomology class is independent of its choice. This gives a finite algebraic operator on the known cohomology spaces, but does not justify dropping either summand.

## Pencil covariance

The common kernel and the secondary map have exact covariance under a change of basis of the multiplier pencil. For

$$
A_1'=rA_1+tB,\qquad B'=uA_1+vB,
\qquad rv-tu\ne0,
$$

the common kernel is unchanged, and choosing the corresponding linear combinations in (9) gives

$$
\delta_{A_1',B'}=(rv-tu)\delta_{A_1,B}.
\tag{17}
$$

In particular, adding a scalar multiple of $B$ to $A_1$ does not change the secondary map. For the special choice $A_1=B$, the primary common kernel is $\ker b$ and the secondary map is zero. That specialization has an unused exterior direction after replacing $z,e$ by $z+e,e$; it supplies no generic failure claim.

## Dual formula

Let $\int_Z$ denote the chosen top-wedge functional. For either $T=A_1$ or $T=B$,

$$
\int_Z x\,Ty=(-1)^p\int_Z y\,Tx,
\qquad x,y\in\mathcal V.
\tag{18}
$$

Thus $a,b$ are symmetric when $p$ is even and alternating when $p$ is odd. This parity concerns the primary square maps only.

The secondary map pairs with $H_{A_0}^{p+1}(Z)$. For a representative $w$ of a class there, (3) gives primitives $\eta_A,\eta_B\in\Lambda^pZ$ satisfying

$$
A_0\eta_A=A_1w,\qquad A_0\eta_B=Bw.
\tag{19}
$$

The form $A_1\eta_B-B\eta_A$ is closed. Its class is well-defined modulo $a(\mathcal V)+b(\mathcal V)$, so it defines

$$
\delta^\vee:
H_{A_0}^{p+1}(Z)\longrightarrow
\frac{\mathcal V^\vee_{\mathrm{top}}}
{a(\mathcal V)+b(\mathcal V)},
\qquad
[w]\longmapsto[A_1\eta_B-B\eta_A].
\tag{20}
$$

The exact pairing identity, with this order of factors, is

$$
\boxed{
\int_Z w\,\delta[x]
=
\int_Z x\,\delta^\vee[w].}
\tag{21}
$$

For example,

$$
\int_Z w\,Bu
=\int_Z A_0\eta_B\,u
=(-1)^p\int_Z\eta_B\,A_0u
=\int_Zx\,A_1\eta_B,
$$

and the other term is identical with $A_1,B$ exchanged. The two signs in the displayed calculation cancel.

By top duality and (18), the quotient in (20) is canonically $K^*$. Hence the required injection is equivalently surjectivity of this explicit secondary map onto $K^*$. It is a rectangular duality statement, not a positive or alternating quadratic form on $K$.

## Scope and remaining step

The accepted [Central even injection](central-even-injection.md) treats a different source degree and a first power in a special dimension. Here the actual source is controlled by the common kernel of two maps on even-dimensional cohomology and by the secondary operator (10). Neither ambient injectivity of $\omega^s$ nor invertibility of a primary pairing can be substituted for this operator.

The [string note](hyperplane-power-string.md) records a uniform cubic family in which the primary map $b$ must be singular by parity. This blocks the sufficient strategy of proving $b$ invertible in every preceding even dimension. It leaves (11) open.

To establish the two-form-power witness uniformly, one must prove that generic $A_0,A_1$ satisfy

$$
\ker a\cap\ker b\cap\ker\delta_{A_1,B}=0,
\tag{22}
$$

where $\delta$ is defined only on the primary common kernel. An actual nonzero class satisfying all three conditions would show failure of this witness subfamily; it would still not by itself show failure for a generic $(q-1)$-form multiplier. No such generic class or uniform injectivity proof is obtained here.
