# Higher label three-space closure through a double line

Date: 2026-11-01. Status: the symbolic derivation below is complete and awaits independent review. For the same irreducible actual spin net, it excludes every coefficient-rank-at-most-three raw source of quadratic shadow at most seven in all higher even body labels $b\ge4$, with full depths and multiplicities. The structural double-line classification is proved for $b\ge6$; the exact label-four boundary is closed by the actual row calculation below. Larger shadows, eta injection, and RC remain open.

The [entry](../ENTRY.md) and exact RC target were read in full. This argument uses the completed [raising-type theorem](spin-raising-type.md), [adjacent-chain theorem](body-growth.md), and pinned full body presentation and binary null window. It does not review the rank-two theorem or enumerate physical parameter instances.

## Range and actual body

Let $q=2h+1\ge9$, $n=2h$, and use the actual alternating spin net

$$
\Omega_*=xF-yH-zE
\quad\text{on}\quad U=\operatorname{Sym}^n\mathbb C^2.
\tag{1}
$$

For the structural body argument through (28), assume $c\ge3$ in each full channel $M_{s,2c}$ and use critical relative degree $d=s+c-1$. All physical channels satisfy $s+2c\le h+1$. Arbitrary complete multiplicity factors and finite mixtures of these channels are allowed. Let $\mathcal B$ denote their full critical direct sum and write $\mathcal B^{[j]}$ for the degree-$j$ target. The label $c=2$ is treated afterwards without invoking a fourth-power null-window injection.

The same three variables act in every component. In the complete null window

$$
\operatorname{Ann}_x(M_{s,2c})_{s+t}
\cong\mathbb C[y,z]_t^{\,s+1},
\qquad0\le t\le2c,
\tag{2}
$$

multiplication is literal binary-polynomial multiplication. In particular every nonzero binary polynomial of degree at most four acts injectively on a critical null coefficient, since $c-1+4=c+3\le2c$.

The invariant quadratic $\Delta=xz-y^2$ gives an isomorphism $\mathcal B\to\mathcal B^{[2]}$. At the middle degree, a nonzero highest coefficient of quadratic rank at most four has precisely one of the following forms:

$$
\begin{array}{c|c}
\text{rank }3&x\delta=0,\\
\text{rank }4&x^2\delta=\Delta\delta=0,\quad xy\delta\ne0.
\end{array}
\tag{3}
$$

This is the immediate sharp form of the accepted middle-degree proof. If $x^2\delta\ne0$, the Cartan raising chain gives five independent outputs. If $x^2\delta=0$ but $xy\delta\ne0$, it gives a four-step chain; the invariant product $\Delta\delta$, if nonzero, is an independent highest line. If both $x^2\delta$ and $xy\delta$ vanish, the full null window gives $x\delta=0$ and exactly three outputs.

## Reduction to a three-step chain with a null head

Suppose the projective raw-kernel locus with coefficient rank at most three and quadratic shadow at most seven were nonempty. It is closed and Borel-stable. A highest tensor point has rank exactly three by the fixed-net rank-two theorem. The raising-type theorem excludes types $1+1+1$ and $2+1$, so its body coefficient space has a weight basis

$$
E\gamma=0,\qquad E\beta=\gamma,\qquad E\theta=\beta.
\tag{4}
$$

The small-shadow three-space theorem in [spin-raising-type.md](spin-raising-type.md) gives

$$
x\gamma=0.
\tag{5}
$$

Write $w=\operatorname{wt}(\gamma)$. Then $\beta,\theta$ have weights $w-2,w-4$. Put

$$
T=S_2\langle\gamma,\beta,\theta\rangle,
\qquad\dim T\le7.
\tag{6}
$$

The following body analysis retains both the common-null case and the non-null extension; no individual-rank floor is substituted.

## The first successor has a forced null-window relation

**Lemma.** Under (4)–(6), there is a scalar $a$ such that

$$
\boxed{x\beta=a\,y\gamma.}
\tag{7}
$$

Set $\delta=x\beta$. It is highest at the middle degree because $x\gamma=0$. Let $T_2=S_2\langle\gamma,\beta\rangle$. Its $x$ kernel contains the three-dimensional binary shadow $S_2\gamma$, so $\dim S_2\delta\le4$.

If $\delta\ne0$ and $x\delta\ne0$, (3) forces $\delta$ to have rank four and $\Delta\delta=0$. Then $\dim T_2=7$ and $\ker(x|_{T_2})=S_2\gamma$. Since $x\Delta\beta=0$ and $E\Delta\beta=\Delta\gamma=-y^2\gamma$, the weight-$w-2$ line of this kernel forces

$$
\Delta\beta=-\tfrac12yz\gamma.
\tag{8}
$$

But the following eight target vectors are independent:

$$
x^2\beta;quad xy\beta,y^2\gamma;quad
y^2\beta,yz\gamma;quad yz\beta,z^2\gamma;quad z^2\beta.
\tag{9}
$$

Their respective weights are $w+2$, then $w,w$, then $w-2,w-2$, then $w-4,w-4$, then $w-6$. Independence within each pair follows successively by raising: $E(xy\beta)=x^2\beta\ne0$, $E(y^2\beta)=2xy\beta+y^2\gamma$, and, using (8), $E(yz\beta)=3y^2\beta+\tfrac12yz\gamma$. Finally $z^2\beta\ne0$ by the higher-label adjacent-chain theorem. This contradicts $\dim T_2\le7$.

Thus $x\delta=0$. If $\delta$ were not proportional to $y\gamma$, the two-dimensional Borel chain $\langle y\delta,z\delta\rangle$ would have highest line independent of the highest line of the three-dimensional chain $S_2\gamma$. Their intersection would be zero. Both lie in $\ker(x|_{T_2})$, while $xT_2=S_2\delta$ has dimension three. This again gives $\dim T_2\ge8$. The full null-window injection of $y$ therefore gives (7), including $a=0$.

If $a\ne0$, the exact six-vector list

$$
y^2\gamma,\ yz\gamma,\ z^2\gamma,
\ y^2\beta,\ yz\beta,\ z^2\beta
\tag{10}
$$

is a basis of $T_2$. It spans by (7). It has dimension six because a shadow of at most five would force the whole coefficient plane into $\operatorname{Ann}_x$, by the accepted five-shadow theorem.

## A null first successor gives a wholly null three-space

Suppose $a=0$, so $\gamma,\beta\in\operatorname{Ann}_x$. If $x\theta\ne0$, then the image of $x:T\to\mathcal B^{[3]}$ has dimension at least three. Its kernel contains $T_2$, whose binary quadratic shadow has dimension at least four. Equality is forced throughout:

$$
\dim T_2=4,\qquad \dim S_2(x\theta)=3,
\qquad\ker(x|_T)=T_2.
\tag{11}
$$

The binary equality case is elementary in the free window (2). Two independent vector-valued homogeneous binary forms have quadratic shadow four only when they are a common vector-valued factor times the full binary linear space. Indeed if they are independent over $\mathbb C(y,z)$ their quadratic images are disjoint. Otherwise write them as $f\xi,g\xi$ with coprime homogeneous $f,g$ of common degree $m\ge1$. The two quadratic shadows intersect in dimension at most $3-m$, so shadow four forces $m=1$.

Consequently the chain normalization in (4) gives

$$
\gamma=y\xi,\qquad\beta=\tfrac12z\xi,
\qquad E\xi=0,
\tag{12}
$$

and $T_2$ is the single four-step binary chain with highest weight $w$.

Now $\delta=x\theta$ is highest, because $x\beta=0$. Its rank three in (11) implies $x\delta=0$. Hence $xy\theta=y\delta$ is a nonzero highest vector in $\ker(x|_T)=T_2$, but it has weight $w-2$, whereas that binary chain has only one highest line, of weight $w$. This contradiction proves

$$
a=0\quad\Longrightarrow\quad x\mathcal S=0,
\qquad\mathcal S=\langle\gamma,\beta,\theta\rangle.
\tag{13}
$$

The same binary argument applies to full multiplicity spaces and mixed degrees by viewing (2) as a graded free binary module.

## The bottom square cannot vanish in the non-null case

Assume $a\ne0$. If $z^2\theta=0$, repeated raising with the three-step chain (4) gives

$$
\begin{aligned}
yz\theta&=-\tfrac14z^2\beta,\\
xz\theta+2y^2\theta&=-2yz\beta-\tfrac14z^2\gamma,\\
xy\theta&=-y^2\beta-\tfrac{a+1}{2}yz\gamma,\\
x^2\theta&=-(4a+2)y^2\gamma.
\end{aligned}
\tag{14}
$$

Multiply the third relation by $x$ and compare with the fourth multiplied by $y$. Using (7), the resulting coefficient of the nonzero null-window vector $y^3\gamma$ is $3a+2$. Therefore

$$
a=-\tfrac23.
\tag{15}
$$

Next multiply the second relation of (14) by $x$, substitute the third and fourth, and use (15). This gives

$$
y^3\beta=-\tfrac12y^2z\gamma.
$$

Multiplication by $x$ now forces $a y^4\gamma=0$. The full null window is injective through binary degree four because $c\ge3$, contradicting $a\ne0$. Hence

$$
z^2\theta\ne0.
\tag{16}
$$

The use of the fourth binary power is exactly where the label restriction $b\ge6$ enters. It is not extended to $b=4$.

## The exact seven-dimensional table

The six vectors (10) have no weight below $w-6$. Therefore (16) adds a new target direction of weight $w-8$, and (6) forces

$$
T=T_2\oplus\mathbb Cz^2\theta,
\qquad\dim T=7.
\tag{17}
$$

All other quadratic outputs of $\theta$ lie in $T_2$. The complete raising equations and $E\Delta\theta=\Delta\beta$ give a scalar $C$ such that

$$
\begin{aligned}
x^2\theta&=A y^2\gamma,
&A&=3(a+1)C+1-a,\\
xy\theta&=B yz\gamma+C y^2\beta,
&B&=\tfrac{(a+2)C+1}{2},\\
xz\theta&=\tfrac{C+a+1}{4}z^2\gamma+C yz\beta,\\
y^2\theta&=\tfrac{2C+1-a}{8}z^2\gamma
+(C+\tfrac12)yz\beta,\\
yz\theta&=\tfrac{3C+2}{4}z^2\beta.
\end{aligned}
\tag{18}
$$

For clarity, this table is forced without solving the body presentation anew. In the basis (10), the raising map from weight $w-4$ to weight $w-2$ is the invertible matrix with columns $(4,0)$ and $(a+1,2)$. Thus $\Delta\theta$ has the unique value

$$
\Delta\theta=\tfrac{3a+1}{8}z^2\gamma-\tfrac12yz\beta.
$$

Applying $E$ to the successive outputs of $\theta$ then gives (18), with only the displayed scalar $C$ remaining.

Commutativity of $x$ and $y$, together with the full null-window injection of $y^3$, gives $A=aC$, equivalently

$$
(2a+3)C=a-1.
\tag{19}
$$

Comparing $x(y^2\theta)$ with $y(xy\theta)$ in (18) gives

$$
C y^3\beta
=\tfrac{(a-2)C+a-1}{2}\,y^2z\gamma.
\tag{20}
$$

Multiplying (20) by $x$ gives $Ca y^4\gamma=0$. Since $a\ne0$ and the fourth binary power is injective, $C=0$. Equation (19) then forces $a=1$.

The complete table reduces to

$$
\begin{gathered}
x\gamma=0,\qquad x\beta=y\gamma,\qquad x^2\theta=0,\\
xy\theta=\tfrac12yz\gamma,\quad
xz\theta=\tfrac12z^2\gamma,\quad
y^2\theta=\tfrac12yz\beta,\quad
yz\theta=\tfrac12z^2\beta.
\end{gathered}
\tag{21}
$$

The full binary injection at the middle degree first gives $x\theta=\tfrac12z\gamma$. It then gives $y\theta=\tfrac12z\beta$, because their difference is killed by both $x$ and $y$. Thus

$$
\boxed{x\beta=y\gamma,\qquad
x(2\theta)=z\gamma,\qquad y(2\theta)=z\beta.}
\tag{22}
$$

## A genuine body lift and its cubic annihilator

Relations (22) are the closed Koszul one-cochain condition for $(\gamma,\beta,2\theta)$. The accepted [complete body resolution](../../syk-r-charge-concentration-3/work/spin-body-tor.md) has relative shifts

$$
0,\ s+1,\ s+2c+2,\ 2s+2c+3.
$$

The relevant first Koszul cohomology is the second Koszul homology in internal degree $d+2=s+c+1$, strictly below its only possible degree $s+2c+2$. It vanishes. Therefore there is an actual body coefficient $\zeta$ one degree below the critical source such that

$$
\boxed{\gamma=x\zeta,\qquad\beta=y\zeta,
\qquad2\theta=z\zeta,\qquad x^2\zeta=0.}
\tag{23}
$$

This is a lift in the complete module, not a formal division by a wedge operator. The resolution argument applies separately to every component of a full mixture.

The seven independent target vectors in (17) are exactly the seven cubic multiples of $\zeta$ surviving modulo $x^2S_1$. Hence the actual cubic annihilator is

$$
\boxed{\operatorname{Ann}_3(\zeta)=x^2S_1.}
\tag{24}
$$

The small-shadow non-null three-space is therefore a genuine linear multiplication space with an exact double-line cubic quotient.

## The same actual net excludes both alternatives

If the three-space is wholly contained in $\operatorname{Ann}_x$, the accepted [full null-window injection](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/higher-label-actual.md), Section 3, already excludes every raw source on it, with arbitrary coefficient rank. Its polynomial source degree is $c-1<h-1$ by the physical range.

In the other alternative, write the actual tensor as

$$
a=A\otimes\gamma+B\otimes\beta+D\otimes\theta
=\zeta\,(xA+yB+\tfrac12zD).
\tag{25}
$$

By (24), its raw equation is exactly

$$
(\Lambda^2\Omega_*)(xA+yB+\tfrac12zD)
\equiv0\pmod{x^2S_1}.
\tag{26}
$$

At $x=0$, this gives

$$
\Lambda^2(-yH-zE)(yB+\tfrac12zD)=0.
\tag{27}
$$

The exact binary compound kernel bundle is

$$
\mathcal O(1-h)^h\oplus\mathcal O(-h)^h.
\tag{28}
$$

Since $h\ge4$, it has no polynomial source section of degree one. Thus $B=D=0$. The coefficient of $x$ in (26) is then the degree-zero binary identity $\Lambda^2(-yH-zE)A=0$, which has no nonzero solution by the same gap. Hence $A=0$ as well.

Both body alternatives have been excluded for the same actual net (1).

## The exact label four boundary

Set $c=2$. The reduction (4)–(7) and the wholly-null conclusion (13) remain valid: they use the accepted adjacent-chain theorem and the null window only through degree three. Thus any remaining highest rank-three source has $x\beta=a y\gamma$ with $a\ne0$, and its first coefficient plane has the full six-dimensional target basis (10).

If $z^2\theta=0$, the universal raising identity (14) includes

$$
xy\theta=-y^2\beta-\tfrac{a+1}{2}yz\gamma.
$$

The body vector $y^2\beta$ is independent of $yz\gamma$. Any possible seventh target direction has weight $w-4$, so it cannot alter their weight-$w-2$ row. Writing the highest actual tensor as $P\gamma+Q\beta+R\theta$, that row is

$$
HHQ+FHR=0.
$$

The highest-tensor equation gives $R=w_k=\delta^k$ and $Q=-\tau\delta^k/2$. The same exact spin identity used in the rank-two theorem gives

$$
HHQ+FHR=\frac{n(n+2)}2\tau\delta^k\ne0.
$$

Thus the vanishing-bottom-square branch is excluded directly, regardless of whether $\Delta\theta$ belongs to the first plane's target.

If $z^2\theta\ne0$, the target is exactly seven dimensional. The full table (18) and compatibility (19) are valid also for $c=2$; only the subsequent fourth-power step was restricted to $c\ge3$. The exclusive lowest row forces $R=w_1=\delta$. The complete auxiliary chain, including its free highest correction, is

$$
Q=-\tfrac12\tau\delta,
\qquad P=\tfrac18\tau^2\delta+L\delta^3.
$$

The coefficient of $y^2\beta$ is $HHQ-CFHR=0$, hence

$$
C=-\frac{n-4}{2(n-1)}.
$$

Equation (19) then forces

$$
a=\frac{10-n}{2(2n-5)}.
$$

Put $d_0=(C+a+1)/4$, $f_0=(2C+1-a)/8$, and retain $A=3(a+1)C+1-a$ from (18). The $z^2\gamma$ row is $EEP-d_0FER+f_0HHR=0$, which fixes

$$
L=\frac{2Cn^2-2Cn-an^2+4an+n^2+2}{48}.
$$

Substitution into the actual $y^2\gamma$ row $HHP-aFHQ+AFFR=0$ leaves

$$
\boxed{
\frac{n^2(n-4)(n-2)(n+2)}{96(2n-5)}\,\delta^3\ne0.
}
$$

This contradicts the raw equation for every $n\ge8$. The complete row derivation is recorded in [higher-label-actual-chain.md](higher-label-actual-chain.md). It retains the free auxiliary highest correction $L$ and imposes no condition that could discard an exceptional parameter.

The label-four boundary is therefore closed for the same fixed actual net. The longer null-window argument has not been used outside its range.

## Result and preserved limitation

**Theorem.** For every odd $q\ge9$, the fixed irreducible spin net has no nonzero raw tensor supported in the full $b\ge4$ body projection with coefficient rank at most three and quadratic shadow at most seven.

Proper projection of the closed projective bad-source incidence therefore gives a nonempty actual-net open with the same exclusion. For a general full raw source of coefficient rank at most three and total quadratic shadow at most seven, its projection to any complete $b\ge4$ block, followed by any multiplicity functional, preserves both bounds and the same raw equation. The projected source vanishes. Thus one common nonempty actual-net open satisfies

$$
\boxed{K_\Omega a=0,\quad t(a)\le3,\quad\sigma(a)\le7
\quad\Longrightarrow\quad\operatorname{pr}_{b\ge4}a=0.}
\tag{29}
$$

The proof uses no rank bound on a substitute matrix. The full body relations, multiplicities, and possible coefficient-rank drops are retained through the proper incidence.

Equation (29) does not exclude rank-three sources of larger quadratic shadow. The scalar and second-label-two projections require their own actual arguments. The quadratic shadow remains different from the actual third-plus-fourth exterior shadow required by eta incidence. No full second-compound, first-wall, or RC conclusion follows.
