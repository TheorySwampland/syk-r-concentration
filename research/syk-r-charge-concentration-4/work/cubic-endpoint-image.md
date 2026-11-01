# The actual cubic endpoint image

Date: 2026-11-01. Status: the conditional rank-one character decomposition, quotient realization, and low residual exclusions below have complete derivations, pending independent review. Their generic cubic application is now superseded by the [actual endpoint-action theorem](cubic-endpoint-action.md), which proves $m(a)\ge p+1$ and excludes every rank-one and rank-two class in the stated full-generic predecessor. No generic RC conclusion follows from that action bound alone.

The unit [entry](../ENTRY.md) was reread in full after resumption. The [quotient-plane construction](all-dimension-plane.md), the accepted [lowest-degree factor theorem](../../syk-r-charge-concentration-3/work/radical-action-stratum.md), and the [coefficient-codimension theorem](../../syk-r-charge-concentration-3/work/radical-residual-codimension.md) are inputs. The calculation uses no finite physical cases or numerical ranks.

## The decisive actual bridge

Write $C=C_0+zB$ on $V=V_0\oplus\mathbb Cz$, with $\dim V_0=2p$, and put $b=p-1$. The full generic even predecessor $C_0$ has no cohomology below $b$. The actual cone sequence therefore makes both

$$
H_C^b\longrightarrow H_{C_0}^b,
\qquad
z:H_{C_0}^{b+1}\longrightarrow H_C^{b+2}
$$

injective. For a nonzero endpoint class $a$ with image $a_0$, the quadratic subfamily $zv$ acts as $z(va_0)$. The lowest-degree factor theorem gives

$$
\boxed{
m(a)\ge\operatorname{rank}(V_0\to H_{C_0}^{b+1},\ v\mapsto va_0)
\ge2p-b=p+1.
}
$$

Thus every prospective low-image branch below is absent on the full generic predecessor open. The later sections retain their conditional realization structure and the route boundary that led to this bridge; they do not assert that a generic rank-one stratum exists.

## The actual endpoint module

Take $q=3$ and

$$
\dim V=n=2p+1,\qquad p\ge4,
\qquad A=H_C^{p-1},\qquad U=H_C^p,
$$

for a full generic concentrated cubic coefficient. Retain the established properties

$$
\operatorname{supp}H_C\subseteq[p-1,p+2],\qquad
\Lambda^{\ge3}V\,H_C=0,\qquad
\operatorname{Soc}(H_C)^{p-1}
=\operatorname{Soc}(H_C)^p=0.
\tag{1}
$$

The socle statement is the lower-gap bound together with generic-vector injectivity on the bottom. Put $T=H_C^{p+1}$ and define the actual linear map

$$
\Phi:A\longrightarrow\operatorname{Hom}(\Lambda^2V,T),
\qquad \Phi(a)(B)=Ba.
\tag{2}
$$

This map is injective. If every quadratic kills $a$, every vector multiple $va$ is in the degree-$p$ socle, hence is zero; then $a$ itself is in the bottom socle. Equation (1) forces $a=0$.

For a nonzero class $a$, let

$$
m(a)=\operatorname{rank}\Phi(a),
\qquad S_a=\Lambda^2V\,a\subseteq T.
$$

Its cyclic module has precisely the level Hilbert function

$$
(1,n_1(a),m(a)),
\qquad n_1(a)=\dim Va,
\tag{3}
$$

with degrees shifted by $p-1$. There is no socle in its first two degrees by (1), and every top element is killed by $V$ because $\Lambda^3V,a=0$.

The transpose of $\Phi(a)$ identifies

$$
\Omega_a:=S_a^*\hookrightarrow\Lambda^2V^*.
\tag{4}
$$

This is the actual inverse two-form space of the cyclic module, of dimension $m(a)$. Its common radical is exactly the intrinsic linear annihilator of $a$:

$$
\boxed{
K_a:=\operatorname{Ann}_V(a)
=\bigcap_{\omega\in\Omega_a}\operatorname{rad}\omega.
}
\tag{5}
$$

One inclusion is immediate from $va=0$. Conversely, if $\omega(v,w)=0$ for every $w$ and every $\omega\in\Omega_a$, then $wva=0$ in actual cohomology for every $w$. Thus $va$ belongs to the degree-$p$ socle and is zero. This proves (5), including its actual incoming quotient.

## The literal Jacobian condition

For every covector $\xi\in V^*$, the contraction identity supplies a chain homotopy for multiplication by $\iota_\xi C$:

$$
(\iota_\xi C)\wedge(-)
=\iota_\xi(C\wedge-)+(C\wedge-)\iota_\xi.
$$

Consequently every inverse form in (4) annihilates the entire actual Jacobian contraction space:

$$
\boxed{
\Omega_a\subseteq
\{\omega\in\Lambda^2V^*: \iota_\omega C=0\}.
}
\tag{6}
$$

This is necessary for realization by $a$, but it is not sufficient. The next two sections retain two additional actual restrictions: one comes from an injective coefficient evaluation, and the other from the principal lower-gap complex.

## Rank one has only finitely many coefficient characters

Assume that some actual quadratic $B_*\in\Lambda^2V$ gives an injective map

$$
\Phi_{B_*}:A\longrightarrow T.
\tag{7}
$$

This holds for generic $B_*$ in the all-dimension first-failure setting: adding one variable to this odd predecessor gives a smaller even dimension where RC holds, and its cone sequence makes the indicated quadratic map injective. Equation (7) is not inferred merely from concentration in the odd dimension itself.

**Theorem.** Under (7), there are finitely many distinct two-form lines $[\omega_1],\ldots,[\omega_s]$ and nonzero linear subspaces $A_i\subseteq A$ such that

$$
\boxed{
\{[a]\in\mathbb P(A):m(a)=1\}
=\bigsqcup_{i=1}^s\mathbb P(A_i),
\qquad
\bigoplus_{i=1}^s A_i\subseteq A.
}
\tag{8}
$$

For every nonzero $a\in A_i$, its actual inverse line is exactly $\mathbb C\omega_i$. In particular $s\le\dim A$.

To prove this, the rank-at-most-one locus of (2) is a closed projective subvariety $X\subseteq\mathbb P(A)$. It contains no rank-zero point because $\Phi$ is injective. The Segre coefficient projection

$$
X\longrightarrow\mathbb P((\Lambda^2V)^*)
$$

is therefore a morphism with projective image. At every point its coefficient line $[\omega]$ satisfies $\omega(B_*)\ne0$, since otherwise $B_*a=0$ would contradict (7). Hence that projective image lies in the affine complement of the hyperplane $\omega(B_*)=0$. A projective closed subvariety of an affine variety is finite. This proves that only finitely many lines occur.

The fiber over one line is the projectivization of the linear space

$$
A_i=\{a\in A:\Phi(a)\in T\otimes\mathbb C\omega_i\}.
$$

Normalize $\omega_i(B_*)=1$. Then for $a\in A_i$,

$$
\Phi_B(a)=\omega_i(B)\Phi_{B_*}(a)
\qquad(B\in\Lambda^2V).
\tag{9}
$$

Choose a quadratic $B$ for which the finitely many scalars $\omega_i(B)$ are pairwise distinct. On the sum of the $A_i$, the actual map $\Phi_B$ takes values in the image of the injective map $\Phi_{B_*}$. Their quotient is therefore a well-defined endomorphism of that sum, with the $A_i$ as eigenspaces for distinct eigenvalues. They sum directly, proving (8).

Thus rank one cannot form an arbitrary moving projective family of inverse two-forms at one fixed predecessor coefficient. It consists of finitely many linear character spaces for the actual even action. The character lines and their radical spaces can still vary with $C$, possibly after a finite algebraic base change. No independence from the full cubic coefficients is assumed.

For generic $B$, the images of the direct sum in (8) all lie in the same fixed target $\Phi_{B_*}(\bigoplus_iA_i)$, with each character summand merely rescaled. This explains why individual injectivity of several quadratic multipliers does not eliminate the corresponding cubic curl triples.

There is also an actual module decomposition, not only a decomposition of bottom vectors. Put $K_i=\operatorname{rad}\omega_i$ and $d_i=\dim A_i$. The cyclic submodule generated by the sum in (8) is

$$
\boxed{
E\!\left(\bigoplus_iA_i\right)
\simeq\bigoplus_i
A_i\otimes\left(\mathbb C\oplus(V/K_i)\oplus\mathbb C\omega_i\right),
}
\tag{9a}
$$

where the three grades are shifted by $p-1$ and the last multiplication is the alternating form $\omega_i$. To verify the only possible mixed relation, choose bases $a_{ij}$ of the $A_i$ and suppose $\sum_{i,j}v_{ij}a_{ij}=0$ in $U$. Multiplication by an arbitrary $w\in V$ gives

$$
\sum_{i,j}\omega_i(w,v_{ij})B_*a_{ij}=0.
$$

The vectors $B_*a_{ij}$ are independent by (7) and (8). Thus every $v_{ij}$ belongs to $K_i$. The bottom and top grades are already direct by the same injectivity, proving (9a). In particular,

$$
\boxed{\sum_i\operatorname{rank}(\omega_i)d_i\le\dim U.}
\tag{9b}
$$

More precisely, $B_*A$ lies in $\operatorname{Soc}(H_C)^{p+1}\simeq(U/VA)^*$ by $\Lambda^3V,H_C=0$. Hence $\dim(U/VA)\ge\dim A$, and the proof of (9a) gives the conditional stronger count

$$
\dim U\ge\dim A+\sum_i\operatorname{rank}(\omega_i)d_i.
\tag{9c}
$$

These are module-size consequences of a hypothetical realization. They do not license discarding the primitive corrections in a two- or three-variable transfer. The generic bridge above excludes their rank-one application directly.

## The rank-one principal realization is an exceptional even quotient

Let $m(a)=1$, and choose its nonzero inverse form $\omega$. Write

$$
\operatorname{rank}\omega=2s,\qquad
K=\operatorname{rad}\omega,
\qquad k=\dim K=2p+1-2s.
$$

Since $V$ has odd dimension, $k$ is odd and at least one. By (5), $K$ is the actual linear annihilator of $a$.

The lowest-degree factor theorem now gives a canonical realization, with its incoming boundaries retained:

$$
\boxed{
a=\det K\wedge\bar a,
\qquad
0\ne\bar a\in H_{\bar C}^{\,r}(V/K),
\quad
\bar C=C\bmod K,
\quad
r=p-1-k=2s-p-2.
}
\tag{10}
$$

The equality denotes the canonical cohomology isomorphism; it also provides an actual cycle representative divisible by $\det K$. The form $\omega$ descends to a nondegenerate alternating form on $V/K$, and (6) descends to

$$
\iota_{\bar\omega}\bar C=0.
\tag{11}
$$

Crucially, the even-dimensional quotient in (10) has dimension $2s$ and

$$
\boxed{2s-2r=2p+4-2s=k+3>3.}
\tag{12}
$$

Thus its required nonzero cohomology is strictly below the cubic RC window. A rank-one endpoint class requires an **actual exceptional even quotient of the same cubic**, together with the nondegenerate inverse form and its Jacobian relation. A free inverse form satisfying only (6) does not supply (10).

For one character block $A_i$ from (8), the same radical $K_i$ annihilates every nonzero class. Hence the whole block embeds, after its determinant shift, into the same exceptional quotient group in (10). The quotient and the radical are not allowed to be chosen independently for different vectors inside that block.

The lower-gap factor theorem also gives $r\ge0$ and excludes $r=1$. In the latter case a quotient degree-one representative would supply an additional linear annihilator, contradicting the definition of $K$.

## Uniform exclusion of low residual degree

Put $d=p-1$. For a prospective linear annihilator of dimension $d-r$, the quotient dimension is

$$
m=p+2+r=d+3+r.
$$

The accepted coefficient-codimension theorem gives

$$
c_r(m,3)=\max_{J>r}(J-r)
\binom{\lfloor m/J\rfloor}{3}
\le\operatorname{codim}\{F:H_F^r\ne0\}.
$$

Restriction from the full cubic coefficient space is surjective for every fixed quotient. Allowing its annihilator plane to move therefore proves the actual simultaneous exclusion criterion

$$
\boxed{
c_r(p+2+r,3)>(p-1-r)(p+2+r)
\quad\Longrightarrow\quad
\text{no bottom class has annihilator dimension }p-1-r
}
\tag{13}
$$

for full generic $C$. This applies in particular to every rank-one character whose symplectic rank would be $p+2+r$. It counts actual quotient cohomology, not the unavoidable coefficient line or an abstract cyclic module.

The zero-residual case is excluded throughout the present range $p\ge4$. A degree-zero quotient class requires $\bar C=0$, costing $\binom{p+2}{3}$ coefficient conditions, whereas the quotient Grassmannian has dimension $(p-1)(p+2)$. Their exact difference is

$$
\binom{p+2}{3}-(p-1)(p+2)
=\frac{(p+2)(p-2)(p-3)}6>0.
\tag{14}
$$

Together with the impossibility of residual degree one, this already gives

$$
\dim Va\ge p+4
\tag{15}
$$

for every nonzero generic bottom class in the present odd cubic predecessor.

There is also a growing uniform version. Define

$$
\gamma(p)=\max\left\{1,
\left\lfloor\frac{\sqrt{p-1}}{64}\right\rfloor\right\}.
$$

Then

$$
\boxed{
\dim\operatorname{Ann}_V(a)\le p-\gamma(p)-2,
\qquad
\dim Va\ge p+\gamma(p)+3
\qquad(0\ne a\in A)
}
\tag{16}
$$

on a nonempty full coefficient open.

When $\gamma=1$, (16) is exactly (14) and the residual-degree-one gap. Otherwise put $r=\gamma=\lfloor\sqrt d/64\rfloor$, $m=d+3+r$, and use $J=2r$ in (13). Since $m\ge4r$,

$$
\left\lfloor\frac{m}{2r}\right\rfloor\ge\frac{m}{4r}.
$$

The elementary inequality $\binom b3\ge(b/3)^3$ for $b\ge3$ gives

$$
\begin{aligned}
c_r(m,3)
&\ge r\binom{\lfloor m/(2r)\rfloor}{3}
\ge\frac{m^3}{1728r^2}\\
&\ge\frac{64}{27}d^2
>2d^2
\ge(d-r)(d+3+r).
\end{aligned}
\tag{17}
$$

The last inequality uses $d\ge3$. Thus every quotient by a $(d-r)$-plane has zero degree-$r$ cohomology for generic $C$. If a bottom class had an annihilator of at least that dimension, the factor theorem applied to one such subplane would contradict this vanishing. This proves (16). All inequalities are symbolic in $p$.

For a rank-one character, (16) becomes the necessary actual restriction

$$
\boxed{
\operatorname{rank}\omega\ge p+\gamma(p)+3,
\qquad
r=\operatorname{rank}\omega-p-2\ge\gamma(p)+1,
}
\tag{18}
$$

with the rank rounded upward to an even integer. Thus the actual low-residual quotient strata are uniformly absent.

## Rank two and the remaining realization question

When $m(a)=2$, equation (4) is a pencil of alternating inverse forms. Equations (5) and (6) still hold. If its common radical has positive dimension $k$, the same factor theorem requires an actual quotient class in degree $p-1-k$ on dimension $2p+1-k$, whose displacement is again $k+3>3$. Criterion (13) and bound (16) apply to that common-radical branch as well.

A two-form pencil on an odd-dimensional space can have zero common radical. In that case (5) gives no nontrivial quotient, even though each individual pencil member has a radical. Replacing the common radical by one member's radical would be invalid. The rank-one projective argument also does not make rank-two inverse pencils finite: its Segre-line projection is specific to rank one.

For rank one, the maximal possible inverse rank $2p$ has a one-dimensional radical and would require a class in $H_{C\bmod K}^{p-2}$ on a $2p$-dimensional quotient. It satisfies the quotient-incidence inequalities by themselves. The decisive bridge above nevertheless excludes it, together with every other rank-one character, for the full generic cubic predecessor. It is no longer an open generic realization branch.

No Lefschetz operator is needed for that exclusion. A symplectic inverse form or inverse pencil satisfying the Jacobian equations is still not asserted to come from actual cohomology. The finite character decomposition and quotient certificate remain valid conditional statements; the actual endpoint-action theorem supplies the stronger full-generic conclusion $m(a)\ge p+1$.

The determinant-factor map in (10) is the bottom-degree cohomology identification supplied by the lower-gap theorem. Its map in the quadratic-action target can acquire an incoming kernel. Consequently rank-one quadratic action upstairs must not be silently transferred to the even quotient as rank-one action there. The quotient class, its nondegenerate inverse form, and (11) are the claims retained in (10)–(12).
