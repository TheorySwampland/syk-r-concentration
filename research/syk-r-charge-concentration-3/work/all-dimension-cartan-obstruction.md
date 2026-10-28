# A moving Cartan obstruction beyond the first wall

Date: 2026-10-28. Status: the conditional all-dimension generator bound and first-failure reduction below have complete derivations; independent mathematical review remains pending. No uniform propagation theorem or RC conclusion is claimed.

The unit [entry](../ENTRY.md) and [specified RC statement](../input/39-syk-r-charge-concentration.md) were read in full. This branch applies a primary-source Cartan bound to the actual generic principal quotient. It does not review the preceding projected-rank proof, assume that its closure settles the first wall, or assume that settling the first wall settles every larger dimension. No finite parameter enumeration or numerical rank computation is used.

## The imported theorem and its exact scope

Let $E=\Lambda V$ over $\mathbb C$, with $\dim V=N$, and let $M=E/J$ for a homogeneous ideal $J$. For a generic ordered basis $v_1,\ldots,v_N$, put

$$
\alpha_{i,j}(M)=\dim H^j\bigl(M/(v_1,\ldots,v_{i-1})M,\,v_i\wedge-\bigr).
\tag{1}
$$

[Kämpf–Kubitzke, Theorems 3.5 and 3.15](https://arxiv.org/pdf/0903.3884) establish generic constancy and the bound

$$
\beta^E_{h,h+j}(M)
\le\sum_{i=1}^{N}\binom{N+h-i-1}{h-1}\alpha_{i,j}(M),
\qquad h\ge1,\quad j\ge0.
\tag{2}
$$

This applies to every homogeneous exterior ideal, so it applies to the actual odd principal ideal. Equality throughout requires componentwise linearity; only the inequality is used here. Their Example 4.2 also warns that generic annihilator numbers for an entire flag need not be componentwise minima among arbitrary flags. A special flag therefore cannot replace (1).

The terms in (1) are homology for multiplication by a linear form on successive quotients. They are not, by definition, the degree-$q$ cohomology in RC. The next argument gives the necessary bridge without identifying these two kinds of homology.

## The actual flag bridge

Fix odd $q\ge3$. For an $n$-dimensional space, split

$$
E_n=F\oplus vF,\qquad F=\Lambda U,\qquad
C=A+vB,
\quad A\in F^q,\quad B\in F^{q-1}.
\tag{3}
$$

Let $M_n=E_n/(C)$ and $H_A=\operatorname{Ann}_F(A)/(A)$. Since $B$ is even, multiplication by $B$ induces a degree-$(q-1)$ operator on $H_A$.

**Proposition.** For every pair $(A,B)$, not only a generic pair,

$$
\boxed{
H^j(M_n,v\wedge-)
\simeq
\operatorname{im}\bigl(B:H_A^{j-q+1}\longrightarrow H_A^j\bigr).
}
\tag{4}
$$

**Proof.** Reduction modulo $v$ induces an injection

$$
H^j(M_n,v\wedge-)\longrightarrow
(M_n/vM_n)^j=(F/(A))^j.
$$

Indeed a cycle represented by $x+vy$ maps to $[x]$. If $x=Aw$, subtracting $Cw$ shows that its class is a multiple of $v$, hence a boundary in the linear-form complex.

The cycle equation says that $vx=C(u+vw)$ for some $u,w$. Comparing the components with and without $v$ gives

$$
Au=0,\qquad x=Bu-Aw.
$$

Its image in $F/(A)$ is therefore $B[u]$ with $[u]\in H_A^{j-q+1}$. Conversely $Au=0$ implies $vBu=Cu$, so $Bu$ represents a linear-form cycle in $M_n$. Replacing $u$ by $u+At$ changes $Bu$ by an $A$-multiple. This proves (4). $\square$

For the full generic $C\in\Lambda^q\mathbb C^N$ and a generic flag, the quotient after $i-1$ linear forms has dimension $n=N-i+1$. The induced pair $(A,B)$ in (3) is full generic in its two coefficient spaces. These statements hold simultaneously for all finitely many flag stages: the restriction maps are surjective maps of coefficient spaces, and the generic flag open from (1) can be intersected with their inverse images. Consequently

$$
\alpha_{i,j}(M_N)
=\operatorname{rank}\bigl(B:H_A^{j-q+1}\longrightarrow H_A^j\bigr),
\qquad \dim U=N-i.
\tag{5}
$$

This retains the actual common coefficient and the actual cohomology action of $B$. No arbitrary map between the two graded spaces is substituted.

There is also an exact Hilbert-series version. Let $A_n(t)$ denote the generic principal-quotient Hilbert series in dimension $n$, with $A_n(t)=(1+t)^n$ for $n<q$. A generic quotient by $v$ is the generic principal quotient in dimension $n-1$. The linear-form homology sequence gives

$$
\boxed{
t\sum_j\alpha_{i,j}(M_N)t^j
=(1+t)A_{N-i}(t)-A_{N-i+1}(t).
}
\tag{6}
$$

Equation (6) records the unknown multiplication rank in (5); it does not determine it from the smaller-dimensional Hilbert series alone.

## A conditional moving bound on every Betti row

Assume, for this fixed $q$ and $N$, that generic cohomology in every dimension $m<N$ is supported in

$$
|2p-m|\le q.
\tag{7}
$$

For $m<q$ this condition is automatic. For the remaining dimensions it follows if RC has been proved in every dimension below $N$: even dimensions have no zero-index residue, and an even-dimensional witness extended by one unused exterior variable gives the closed-window statement in the next odd dimension.

Both source and target in (5) must lie in (7), with $m=N-i$. Thus

$$
\boxed{
\alpha_{i,j}(M_N)=0
\quad\text{unless}\quad
\left\lceil\frac{N-i+q-2}{2}\right\rceil
\le j\le
\left\lfloor\frac{N-i+q}{2}\right\rfloor.
}
\tag{8}
$$

In particular, every $\alpha_{i,j}$ vanishes for $j>\lfloor(N+q-1)/2\rfloor$. Applying (2) gives the simultaneous bound

$$
\boxed{
\beta^E_{h,h+j}(M_N)=0
\quad(h\ge1,\quad j>\lfloor(N+q-1)/2\rfloor).
}
\tag{9}
$$

Only support, rather than an unproved equality case of (2), is used.

Write $H_N=\operatorname{Ann}(C)/(C)$ and let $\mu_p(H_N)$ be its number of minimal exterior generators in degree $p$. The accepted [principal-resolution identity](generic-generator-resolution.md#the-exact-second-betti-row) is

$$
\mu_p(H_N)=\beta^E_{2,q+p}(M_N)-\varepsilon(C)\mathbf1_{p=q},
\qquad
\varepsilon(C)=\mathbf1_{C\notin\mathfrak m\operatorname{Ann}(C)}.
\tag{10}
$$

Substituting $h=2$ and $j=q+p-2$ in (9) proves

$$
\boxed{
\mu_p(H_N)=0
\quad\text{for}\quad
p>\left\lfloor\frac{N-q+3}{2}\right\rfloor.
}
\tag{11}
$$

This is a moving upper bound on the actual generator degree, conditional on all preceding dimensions. It extends the shape of the previously isolated first-wall resolution obstruction to every possible first failure. It is not an unconditional two-degree generation theorem.

## The first possible failure has three generator degrees

Suppose $N$ is the first dimension at which RC fails for the fixed odd $q$. Then $N$ is even. Indeed if $N$ were odd, the closed-window witness in the preceding even dimension, extended by an unused variable, would be a closed-window witness in dimension $N$; upper semicontinuity would transfer its vanishing to full generic coefficients.

Set

$$
L=\frac{N-q+1}{2}.
\tag{12}
$$

The preceding odd dimension has generic support in $[L-1,N-L]$. Extending such a coefficient by an unused variable gives a witness in dimension $N$ with support in $[L-1,N-L+1]$. Therefore full generic cohomology in dimension $N$ satisfies

$$
\operatorname{supp}H_N\subseteq[L-1,N-L+1].
\tag{13}
$$

Every residue has nonzero index in even dimension. Since each residue contains exactly one degree in the closed window, failure of RC forces cohomology outside it. Duality and (13) show that the bottom degree is exactly $L-1$.

Equation (11) gives no minimal generators above $L+1$. There are none below the bottom $L-1$. Finally the accepted [generator-width inequality](generation-width-bound.md) uses the actual generic identity $E^{\ge q}H_N=0$ and top-wedge duality: if $p_0$ is the bottom and $g$ the generator width, then $N-2p_0\le q-1+g$. Here $p_0=L-1$ gives $g\ge2$. Thus the upper possible generator degree $L+1$ must occur.

**First-failure theorem.** Under the assumption that RC holds in every smaller dimension, a failure in dimension $N$ has all the following properties:

* $N$ is even.
* The only possible degrees outside the closed window are $L-1$ and its dual $N-L+1$; both occur.
* The minimal generators of $H_N$ lie in the three degrees $L-1,L,L+1$.
* Both outer generator degrees $L-1$ and $L+1$ occur.

Equivalently, after the principal correction in (10), the second exterior Betti row is supported in

$$
q+L-1,\qquad q+L,\qquad q+L+1,
\tag{14}
$$

with both outer terms nonzero. At $N=3q+3$, these become $2q+1,2q+2,2q+3$, agreeing with the earlier first-wall interface. The derivation here explains what replaces that interface at every later possible first failure.

For even $N$, let $j_*=(N+q-1)/2=q+L-1$. In (8), only $i=1$ can contribute at $j=j_*$. Hence (2) also supplies the exact quantitative necessary bound

$$
\mu_{L+1}(H_N)
\le N\alpha_{1,j_*}(M_N)
=N\operatorname{rank}\bigl(B:H_A^{L}\longrightarrow H_A^{N-L}\bigr),
\qquad \dim U=N-1.
\tag{15}
$$

Thus any first failure requires a nonzero actual degree-$(q-1)$ action from the inner lower degree to the upper endpoint of the preceding odd-dimensional cohomology. Equation (15) does not exclude that action. It identifies where the surviving upper generator can come from in the flag mechanism.

## Why the available general theorem stops here

The Cartan estimate allows both outer terms in (14). It cannot be changed to equality without an additional hypothesis. The principal ideal is generically not componentwise linear in the range at issue, as proved in the accepted [resolution note](generic-generator-resolution.md#why-a-linear-resolution-shortcut-fails). That rules out importing the equality clause of (2) automatically.

The general genericity results of [Fröberg–Löfwall, Proposition 2.1 and Section 2](https://arxiv.org/html/2504.13591v2#S2) guarantee minimal Hilbert series on the appropriate generic coefficient stratum. They do not evaluate the odd principal series. Their quadratic results and strictly generic Koszul-dual theorem concern quadratic presentations; the fixed exterior quadratic relations together with one relation of odd degree $q\ge3$ do not meet those hypotheses.

[Marchesi–Miró-Roig, Question 6.3 and Remark 6.4](https://arxiv.org/html/2501.15635v2#S6) explicitly leave the relevant generic exterior-contraction rank problem open. Their constant-rank constructions assume the required contraction ranks at the points where they use them; they do not supply an all-dimension rank theorem that can discharge (14).

The companion [odd-principal literature note](odd-principal-literature.md) treats the exact Lundqvist–Nicklasson lower bound and conjecture, the even/odd distinction in Moreno–Socías–Snellman, and RC's free odd-dimensional endpoint. Those are separate from the imported Cartan inequality and the deductions above.

## The neat-form literature does not supply a uniform witness

[Esin's primary manuscript](https://arxiv.org/pdf/1808.00686), Section 1, defines a neat form as a sum of decomposable forms whose supports are jointly independent; its stated generator theorem is for even neat forms. The full 2007 Esin–Koç paper advertised by its abstract was not accessible in this search, so no unverified theorem for arbitrary odd forms is imported from that abstract.

For comparison, the odd homogeneous neat family can be analyzed directly. Let

$$
V=U_1\oplus\cdots\oplus U_r\oplus Z,
\qquad\dim U_i=q,\quad\dim Z=m,
\qquad C=\sum_{i=1}^r\operatorname{vol}_{U_i}.
\tag{16}
$$

The complex is the graded tensor product of the $r$ volume-multiplication complexes and the zero complex on $\Lambda Z$. On a single block the only nonzero differential is $\Lambda^0U_i\to\Lambda^qU_i$, an isomorphism. Künneth therefore gives the exact symbolic formula

$$
\boxed{
\operatorname{Hilb}(H_C,t)
=(1+t)^m\bigl((1+t)^q-1-t^q\bigr)^r.
}
\tag{17}
$$

Its bottom and top degrees are $r$ and $N-r$. This family is supported in the desired window only if

$$
r(q-2)+m=N-2r\le q.
\tag{18}
$$

In particular, increasing the number of independent blocks cannot produce all-$N$ witnesses for any fixed odd $q\ge3$. This is an exact obstruction to using this structured family, not a generic counterexample and not a finite-instance calculation. A formula for its annihilator dimensions must not be promoted to the full generic coefficient space.

## Research boundary

No available theorem located here proves RC beyond the first wall. The substantive new interface is (11)--(15): a hypothetical first failure at any later dimension is forced into the same three-generator-degree pattern, and the top generator is bounded by one actual preceding-endpoint action. A successful all-$N$ argument must exclude simultaneous outer strands at every even step or prove a mechanism that does so uniformly. A proof confined to the first wall does not provide that implication by itself.
