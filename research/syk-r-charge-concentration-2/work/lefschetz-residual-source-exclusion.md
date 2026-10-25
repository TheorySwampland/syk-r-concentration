# Lefschetz residual source exclusion

Date: 2026-10-25. Author: Lacia research team. Status: a general coefficient-incidence argument and a full-coefficient promotion for a fixed symplectic form, awaiting independent review. The unit entry was read in full and the Markdown style skill was applied. No finite exterior instance, instance enumeration, or numerical rank computation was used.

The [actual low-Jacobian-rank family](actual-low-jacobian-rank-obstruction.md) has an entire source space $X^{s-2}E^3$ when $H=X^{s-1}$ and $\eta$ is divisible by $X$. This note excludes that entire source space, apart from the forced boundary, for generic $\eta$. It permits arbitrary actual outputs $d=H^{-1}\eta c$, including every annihilator correction implicit in the equation $Hd=\eta c$. The same argument treats larger odd residual degrees. A further perturbation excludes the fixed-$X$ cubic source space for generic full coefficients $(H,\eta)$.

## Statement

Work over $\mathbb C$. Let $q=2s+3$, $N=3q-3=6s+6$, $E=\Lambda W$, and fix a nondegenerate $X\in E^2$. Write

$$
H_0=X^{s-1},\qquad
\mathcal K_{H,\eta}=\ker\bigl(\eta H^{-1}\eta:E^{q-4}\longrightarrow E^{2q+1}\bigr),
\tag{1}
$$

where $H:E^{q+1}\to E^{2q-4}$ is required to be an isomorphism. Always $HW\subseteq\mathcal K_{H,\eta}$.

For an integer $k\ge1$, put

$$
\mathcal L_k(X)=X^{s-k-1}E^{2k+1},\qquad
D_k=\binom N{2k+1}-N,\qquad
\rho_k=\binom{2q-2k-4}{q-2k}.
\tag{2}
$$

**Residual source theorem.** Suppose

$$
q\ge4k+5,\qquad \rho_k>D_k-1.
\tag{3}
$$

Then a nonempty Zariski-open set of $\eta\in E^q$ satisfies

$$
\boxed{\mathcal K_{H_0,\eta}\cap\mathcal L_k(X)=H_0W.}
\tag{4}
$$

In particular, (4) holds for $k=1$ and every odd $q\ge11$, and for $k=2$ and every odd $q\ge17$. For every fixed $k$, condition (3) holds for all sufficiently large odd $q$.

**Full-coefficient cubic theorem.** Fix $X$ as above and let odd $q\ge17$. A nonempty Zariski-open set of full coefficients $(H,\eta)\in E^{q-5}\times E^q$, within the middle-isomorphism open, satisfies

$$
\boxed{\mathcal K_{H,\eta}\cap X^{s-2}E^3=0.}
\tag{5}
$$

Consequently a nonzero class in $\mathcal K_{H,\eta}/HW$ has no representative in $X^{s-2}E^3$. The symplectic form $X$ is fixed before this generic open is chosen. This statement does not yet take the union over all moving nondegenerate $X$.

## Transverse derivative

Hard Lefschetz gives the middle isomorphism for $H_0$ and injectivity of $X^{s-k-1}:E^{2k+1}\to E^{q-4}$. Define

$$
K_k=H_0^{-1}X^{s-k-1}:E^{q+2k+1}\longrightarrow E^{q+1},
\qquad
P_k=1-X^kK_k.
\tag{6}
$$

One has $K_kX^k=1$. Thus $P_k$ is an $\operatorname{Sp}(W,X)$-equivariant projection with

$$
\ker P_k=X^kE^{q+1}.
\tag{7}
$$

For $b\in E^{q-2k}$ and $\theta\in E^q$, consider

$$
\eta_t=X^kb+t\theta,\qquad c=X^{s-k-1}a,\qquad a\in E^{2k+1}.
\tag{8}
$$

Both $b$ and $a$ are odd. The actual output and secondary equation are

$$
d_t=H_0^{-1}\eta_tc=ba+tK_k(\theta a),
\tag{9}
$$

$$
\eta_td_t
=t\,bP_k(a\theta)+t^2\theta K_k(\theta a).
\tag{10}
$$

Indeed, the constant term contains $b^2=0$, while the linear term is

$$
b\bigl(X^kK_k(\theta a)-\theta a\bigr)
=bP_k(a\theta).
$$

The derivative depends only on the class of $a$ in

$$
V_k=E^{2k+1}/X^kW,\qquad \dim V_k=D_k,
\tag{11}
$$

because $P_k(X^kv\theta)=0$. These discarded directions are exactly $c=H_0v$, whose full secondary equation vanishes identically for every $\eta$.

## Uniform primitive quotient rank

For every nonzero $[a]\in V_k$, the linear map

$$
T_a:E^q\longrightarrow E^{q+2k+1},\qquad
T_a(\theta)=P_k(a\theta)
\tag{12}
$$

satisfies

$$
\operatorname{rank}T_a\ge\rho_k.
\tag{13}
$$

Here is the uniform argument. Symplectic Lefschetz decomposition expresses $V_k$ as the multiplicity-free sum

$$
V_k\simeq\bigoplus_{j=1}^{k}X^{k-j}P^{2j+1},
\tag{14}
$$

where each $P^{2j+1}$ is the irreducible primitive module of highest weight $\omega_{2j+1}$. Apply the Borel fixed-point theorem to the projective orbit closure of $[a]$. The fixed point lies on one of the distinct highest-weight lines, so it has a representative

$$
a_j=X^{k-j}x_1\cdots x_{2j+1}
\quad (1\le j\le k)
\tag{15}
$$

in a symplectic basis. Rank can only drop in this degeneration. The representation-theoretic ingredients are the standard primitive decomposition and Borel fixed-point theorem; see [Goodman, Theorem 11.3 and Theorem 16.3](https://sites.math.rutgers.edu/~goodman/pub/hklect.pdf). Their use here concerns the equivariant rank of (12), not a difference of unrelated ranks.

Write $u=x_1\cdots x_{2j+1}$ and split off those $2j+1$ symplectic pairs. Let $Z$ be the remaining symplectic space, so

$$
\dim Z=n_j=N-4j-2.
$$

Restrict $\theta$ to $\Lambda^q Z$. By (7), $T_{a_j}(\theta)=0$ exactly when

$$
X^{k-j}u\theta\in X^kE^{q+1}.
\tag{16}
$$

Multiplication by $X^{k-j}$ is injective on $E^{q+2j+1}$, since

$$
(q+2j+1)+(k-j)=2s+k+j+4\le3s+3
$$

under $s\ge2k+1$. Thus (16) is equivalent to $u\theta\in X^jE^{q+1}$. Set the partner variables $y_1,\ldots,y_{2j+1}$ equal to zero and take the coefficient of $u$. This implies

$$
\theta\in X_Z^j\Lambda^{q-2j}Z.
\tag{17}
$$

Conversely, (17) implies $u\theta\in X^jE^{q+1}$ because $u$ kills every removed term $x_i y_i$ in $X$. Hard Lefschetz on $Z$ now gives the exact restricted rank

$$
R_j=\binom{n_j}{q}-\binom{n_j}{q-2j}.
\tag{18}
$$

To bound these uniformly, set

$$
n=N-4k-2=3q-4k-5\ge2q,
\qquad n'=2q-2k-4.
$$

Binomial unimodality and Pascal's identity imply

$$
R_j\ge\binom nq-\binom n{q-2}
\ge\frac2q\binom nq.
\tag{19}
$$

For the second inequality, the smallest relative difference occurs at $n=2q$, where it is $(4q+2)/((q+1)(q+2))\ge2/q$. A single Vandermonde term gives

$$
\binom nq
\ge\binom{n'}{q-2k}\binom{q-2k-1}{2k}.
\tag{20}
$$

Put $\Delta=q-2k-1$. The hypothesis gives $2\le2k\le\Delta-2$ and $\Delta\ge(q+3)/2$. Hence

$$
\binom\Delta{2k}\ge\binom\Delta2\ge\frac q2.
\tag{21}
$$

Combining (18)--(21) proves (13).

## Coefficient incidence

For every nonzero $\alpha\in E^{q+2k+1}$, actual exterior multiplication has rank

$$
\operatorname{rank}\bigl(b\longmapsto b\alpha\bigr)
\ge\binom{N-(q+2k+1)}{q-2k}
=\rho_k.
\tag{22}
$$

For completeness, select a nonzero coordinate of $\alpha$ supported on a $(q+2k+1)$-plane $A$, and let $B$ be its coordinate complement. Multiplication restricted to $\Lambda^{q-2k}B$ is injective after projection to the top $A$-degree, giving (22).

Fix $[a]\in\mathbb P(V_k)$ and consider $bT_a(\theta)=0$ in $E^{2q+1}$. The part with $T_a(\theta)=0$ has codimension at least $\rho_k$ by (13). On its complement, every $\theta$ imposes at least $\rho_k$ linear conditions on $b$ by (22). Therefore the full fixed-$a$ incidence has codimension at least $\rho_k$ in $E^{q-2k}\times E^q$.

Allowing all $[a]$ costs $D_k-1$ parameters. The bad pair locus consequently has

$$
\operatorname{codim}\left\{(b,\theta):\exists\,0\ne[a]\in V_k,
\ bP_k(a\theta)=0\right\}
\ge\rho_k-D_k+1>0.
\tag{23}
$$

The projection is closed because $[a]$ is projective. Thus there are $(b,\theta)$ for which the transverse derivative

$$
V_k\longrightarrow E^{2q+1},\qquad [a]\longmapsto bP_k(a\theta)
\tag{24}
$$

is injective. Choose a nonzero $D_k$-minor of (24). The corresponding minor of (10) is $t^{D_k}$ times a polynomial with nonzero constant term. Hence (10) is injective on $V_k$ for generic $t$, proving (4). Openness follows from the usual maximal-minor condition in the full $\eta$-space.

The codimension in (23) is a bound in the auxiliary transverse pair space $(b,\theta)$. The proof does not claim that it is also a global codimension bound for the bad locus in $\eta$ or in $(H,\eta)$.

## Threshold

For $k=1$ and $q=11$,

$$
\rho_1=\binom{16}{9}>\binom{30}{3}.
$$

For $k=2$ and $q=17$,

$$
\rho_2=\binom{26}{13}>\binom{48}{5}.
$$

These are scalar endpoint inequalities for the general estimates, not exterior-algebra instances. They propagate to every larger odd $q$. Indeed,

$$
\frac{\rho_k(q+2)}{\rho_k(q)}
=\frac{(2q-2k)(2q-2k-1)(2q-2k-2)(2q-2k-3)}
{(q-2k+2)(q-2k+1)(q-2)(q-3)}.
\tag{25}
$$

For $k=1,2$ in the stated ranges each paired factor is greater than $3/2$, whereas

$$
\frac{\binom{N+6}{2k+1}}{\binom N{2k+1}}
\le\left(1+\frac6{N-2k}\right)^{2k+1}<2.
\tag{26}
$$

This proves both stated uniform thresholds. For fixed $k$, $\rho_k$ grows exponentially in $q$ and $D_k$ polynomially, proving the final assertion of the residual source theorem.

## Full-coefficient promotion

Assume $q\ge17$. Choose $\eta$ from the residual theorem with $k=2$. Then

$$
\mathcal K_{H_0,\eta}\cap X^{s-3}E^5=H_0W.
\tag{27}
$$

First choose $Z_4\in E^4$ such that

$$
Z_4v\in XE^3\quad\Longrightarrow\quad v=0.
\tag{28}
$$

Such forms form a nonempty open. For a fixed nonzero $v$, symplectic transitivity permits $v=x_1$. Restrict $Z_4$ to the remaining $N-2$ dimensional symplectic space and set $y_1=0$. Exactly as in (17), the kernel of $Z_4\mapsto[Z_4v]\in E^5/XE^3$ on this restriction is $X_Z\Lambda^2Z$. The rank is therefore

$$
R_4=\binom{N-2}{4}-\binom{N-2}{2}>N-1.
\tag{29}
$$

For example, with $n=N-2$, this difference equals $n(n-1)(n-6)(n+1)/24$, which exceeds $n+1$ for $n\ge8$. Incidence over $[v]\in\mathbb P(W)$ proves (28).

Now set

$$
H_t=H_0+t\Phi,\qquad \Phi=X^{s-3}Z_4.
\tag{30}
$$

Suppose the restricted secondary map had a nonzero kernel over $\mathbb C(t)$ on the fixed space $\mathcal L_1(X)$. Clearing denominators and normalizing the valuation produces a formal kernel source

$$
c(t)=c_0+tc_1+\cdots\in\mathcal L_1(X)[[t]],\qquad c_0\ne0.
\tag{31}
$$

By (27), $c_0=H_0v_0$ for a nonzero $v_0$. The exact forced section $H_tv_0$ is a secondary kernel source for every $t$. Subtract it from (31) and divide by $t$. Specializing at zero gives

$$
c_1-\Phi v_0\in\mathcal K_{H_0,\eta}\cap X^{s-3}E^5=H_0W.
\tag{32}
$$

Since $c_1$ and $H_0W$ belong to $X^{s-2}E^3$, (32) implies $X^{s-3}Z_4v_0\in X^{s-2}E^3$. Multiplication by $X^{s-3}$ is injective on $E^5$, so $Z_4v_0\in XE^3$. This contradicts (28).

Thus generic $t$ makes the restriction injective. This supplies a full-coefficient witness, and the maximal-minor condition on the middle-isomorphism open proves (5). Subtracting any forced source $Hv$ preserves membership in $\mathcal K_{H,\eta}$, giving the stated exclusion after every boundary change.

## Schur boundary

The transverse argument excludes a fixed source locus. It does not prove that the entire secondary radical disappears: a radical vector could move out of that locus under the perturbation.

There is also an exact reason that mixed Schur equations against forced directions alone cannot settle this issue. At any coefficient point, split the actual symmetric form into a nondegenerate block and its radical and write its Schur matrix as $F(x)$. The universal affine radical sections $\ell_v(H,\eta)=(Hv,\eta v)$ have radical projections $r_v(x)$ satisfying

$$
F(x)r_v(x)=0
\tag{33}
$$

identically. A formal change of basis therefore splits off this forced $W$-summand from the Schur matrix to every order. The first informative obstruction acts on the extra radical quotient. At the divisible coefficient $\eta=-Xb$, the known cubic radical quotient is precisely $E^3/XW$, which is the space detected transversely by (24).

The present result controls an entire source stratum in the actual coefficient equations, rather than only a displayed low-rank pair. The remaining scope is explicit: moving $X$ requires an additional uniform coefficient-projection argument, and sources outside these Lefschetz residual spaces remain untreated.
