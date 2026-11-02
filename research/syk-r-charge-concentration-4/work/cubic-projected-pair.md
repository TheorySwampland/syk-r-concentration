# The actual projected pair and its shared response

Date: 2026-11-01. Status: the even-module realization, shared-response theorem, and exact curvature-to-curl identification below have complete algebraic derivations; independent review is pending. They do not prove generic injection of the projected pair or decide cubic RC. No finite physical instance or numerical rank is used.

The unit [entry](../ENTRY.md) was read in full. The actual coefficient family is the one in [the cubic volume contraction](cubic-volume-contraction.md), with the accepted smaller-dimensional concentration hypotheses. All maps below act on the same actual cohomology module.

## The projected pair

Let $c\in\Lambda^3W$ be full generic, with $\dim W=2p+1$, and suppose its cohomology is concentrated in $[p-1,p+2]$. Put

$$
A=H_c^{p-1},\qquad U=H_c^p,\qquad T=H_c^{p+1}\simeq U^*.
$$

For a quadratic coefficient $B\in\mathcal B:=\Lambda^2W$, write $F_B:A\to T$ for its actual action. Choose $\beta$ in the nonempty open where $F_\beta$ is injective; this is supplied by concentration of the smaller even coefficient $c+z\beta$. Set

$$
Q=T/F_\beta(A),\qquad
\psi_B:A\longrightarrow Q,
\qquad \psi_B=\pi F_B.
\tag{1}
$$

Two independent actual coefficient directions $D,E\in\mathcal B$ give

$$
\Psi_{\beta,D,E}=(\psi_D,\psi_E):A\longrightarrow Q\oplus Q.
\tag{2}
$$

Let $R=\ker\Psi$ and $I=\operatorname{im}\Psi$. Throughout the response argument, $(\beta,D,E)$ is a general point of the open set on which $F_\beta$ is injective and the rank of (2) is maximal. The quotient $Q$ varies with $\beta$; its variation will be retained using the unquotiented equations.

## The quotient is an actual even cohomology subspace

Put $V'=W\oplus\mathbb Cz$, $Y=c+z\beta$, and $M=H_Y$. The known even concentration window is $[p,p+2]$. The hyperplane cone sequence gives

$$
0\longrightarrow zA\longrightarrow M^p
\longrightarrow\ker(\beta:U\to A^*)\longrightarrow0,
\tag{3}
$$

and an injection

$$
zQ\hookrightarrow M^{p+2}.
\tag{4}
$$

Moreover,

$$
\boxed{\ker(z:M^p\to M^{p+1})=zA.}
\tag{5}
$$

Indeed multiplication by $z$ kills the left term of (3), while on its right term it is the natural inclusion into $zU\subset M^{p+1}$; the incoming source in that target is below the body window. For $a\in A$, the action of a body quadratic $B$ is exactly

$$
\boxed{B(za)=z\psi_B(a)\quad\text{under (4)}.}
\tag{6}
$$

Quadratic coefficients in $zW$ kill $zA$ identically, so (6) includes the full quadratic family on that subspace. If

$$
P_0(M)=\bigcap_{\Gamma\in\Lambda^2V'}
\ker(\Gamma:M^p\to M^{p+2})
$$

is the actual common quadratic radical of the even bottom, then

$$
\boxed{z\left(\bigcap_{B\in\mathcal B}\ker\psi_B\right)
=zA\cap P_0(M).}
\tag{7}
$$

Thus every class in this particular primitive radical survives every first projected response. Collective faithfulness of the unprojected action $F_B$ on $A$ does not eliminate (7). The actual quotient by $F_\beta(A)$ is essential here.

## A common image absorbs every first response

Define the common coordinate image of $I$ by

$$
S_0=\{q\in Q:(q,0)\in I\text{ and }(0,q)\in I\}.
\tag{8}
$$

The two embedded copies of $S_0$ in $Q\oplus Q$ are disjoint and belong to $I$. Consequently

$$
2\dim S_0\le\dim I=\dim A-\dim R.
\tag{9}
$$

**Shared-response theorem.** At the general coefficient triple specified above,

$$
\boxed{\psi_B(R)\subseteq S_0\qquad(B\in\mathcal B).}
\tag{10}
$$

For a fixed $a\in R$, injectivity of $F_\beta$ gives unique $d,e\in A$ satisfying

$$
F_Da=F_\beta d,\qquad F_Ea=F_\beta e.
\tag{11}
$$

These source maps $a\mapsto d,e$ are linear. They obey the further simultaneous restriction

$$
\boxed{(\psi_Bd,\psi_Be)\in I
\qquad(B\in\mathcal B).}
\tag{12}
$$

To prove (10), vary $D$ in the arbitrary actual direction $B$ while fixing $\beta,E$. The tangent to a maximal-rank matrix family maps its kernel into its image. Thus $(\psi_Ba,0)\in I$. Varying $E$ instead gives $(0,\psi_Ba)\in I$, proving (10).

For (12), vary $\beta$ by $B$ and choose a local section of the kernel bundle through $a$. Differentiate (11) before passing to the varying quotient. With dots denoting the local derivatives, one obtains

$$
F_D\dot a=F_Bd+F_\beta\dot d,
\qquad
F_E\dot a=F_Be+F_\beta\dot e.
$$

Projection to the quotient at the initial coefficient gives

$$
\Psi\dot a=(\psi_Bd,\psi_Be),
$$

which proves (12). This step would be lost by treating $Q$ as a coefficient-independent target while $\beta$ varies.

## The curvature is compressed into the same image

Define the actual body-cohomology curvature

$$
\mathcal F(a)=F_De-F_Ed\in T,
\qquad a\in R,
\tag{13}
$$

using the unique $d,e$ from (11). It is a linear map on $R$. Equations (12) for $B=D$ and $B=E$, followed respectively by subtracting $\Psi(d)$ and $\Psi(e)$, give

$$
(0,\pi\mathcal F(a))\in I,
\qquad
(-\pi\mathcal F(a),0)\in I.
$$

Hence

$$
\boxed{\pi\mathcal F(R)\subseteq S_0.}
\tag{14}
$$

The target in (13) is the full $T$, not its quotient $Q$. In the volume-axis normal calculation this is the first projection of the second obstruction into a different actual cohomology block. Equation (14) constrains its quotient component; it does not put (13) into the old first-normal image or make the second obstruction zero.

If $S_0=0$, equations (10) and (14) say that every residual class is in the common projected kernel and every curvature lies in $F_\beta(A)$. Neither statement forces the classes themselves to vanish. The first is exactly the primitive intersection (7), while the second leaves an actual $A$-valued curvature after using the injective $F_\beta$.

## Literal product form of the whole response

The actual dual of $Q$ is

$$
J=\ker(\beta:U\to A^*)=F_\beta(A)^\perp.
$$

Let

$$
\mathscr C=I^\perp
=\{(u,v)\in J\oplus J:F_D^*u+F_E^*v=0\}
\tag{15}
$$

and put $J_0=\operatorname{pr}_1\mathscr C+\operatorname{pr}_2\mathscr C$. Top-wedge pairing and arbitrary variation of the full coefficient $B\in\Lambda^2W$ turn (10)–(12) into the literal identities

$$
\boxed{
aJ_0=0,\qquad du+ev=0
\quad(a\in R,\ (u,v)\in\mathscr C).
}
\tag{16}
$$

Indeed pairing $(\psi_Ba,0)$ and $(0,\psi_Ba)$ with $\mathscr C$ gives $\operatorname{top}(Bau)=\operatorname{top}(Bav)=0$ for every $B$, forcing the first product vanishing. Pairing (12) gives $\operatorname{top}(B(du+ev))=0$ for every $B$, forcing the second. Products of cycle representatives are independent of all incoming boundary choices because any boundary multiplies a cycle to zero literally.

The annihilator of $J_0$ in $Q$ is precisely $S_0$. Thus (9) also says

$$
\operatorname{codim}_J J_0=\dim S_0
\le\frac{\dim A-\dim R}{2}.
\tag{17}
$$

These restrictions concern one shared actual cokernel and the two correlated predecessor maps $d,e$, rather than unrelated pointwise rank bounds.

The known generic identity $\Lambda^{\ge3}W\,H_c=0$ gives $A^2=0$ literally and $WA\subseteq J$. It also gives $WA\subseteq\ker F_D^*\cap\ker F_E^*$, so $WA\subseteq J_0$. Accordingly, a large part of (16) is automatic on the vector-generated middle subspace. Its possible new content lies in the remaining primitive middle quotient; $J_0$ cannot be replaced by all of $U$.

## The second projection recovers exactly the curl kernel

Because $F_\beta$ is injective, (11) determines $d,e$ uniquely. Therefore

$$
\boxed{
\ker(\mathcal F:R\to T)
\simeq
\{(a,d,e)\in A^3:
F_\beta d=F_Da,\quad
F_\beta e=F_Ea,\quad
F_De=F_Ed\}.
}
\tag{18}
$$

The isomorphism is $a\mapsto(a,d,e)$. A curl triple with $a=0$ has $d=e=0$ by injectivity of $F_\beta$, proving that no additional source is omitted.

The right side is exactly the full actual three-direction curl for $(\beta,D,E)$ from [the plane transfer](all-dimension-plane.md). Thus first projected injection would be a sufficient condition stronger than curl vanishing. If that first injection fails, its curvature projection does not pose a new weaker vanishing problem: its kernel is precisely the old curl. The remaining scalar-dual component of the second volume-axis obstruction retains the primitive correction and can still remove a curl class. No assertion about that final component is made here.

## Scope

The actual even-module bridge identifies the universal first-response obstruction as (7). The shared-response theorem then controls the full coefficient motion, including $\beta$, by one coordinate image $S_0$, the curvature restriction (14), and the coupled literal products (16). These are necessary constraints at generic rank, without any endpoint-dimension hypothesis.

They do not establish that the primitive intersection is zero, that a generic pair injects its complement, or that the remaining full second obstruction injects the curl. A proof must control those actual primitive products or the retained later normal; separate numerical dimensions or an unrelated generic matrix model do not supply that step.
