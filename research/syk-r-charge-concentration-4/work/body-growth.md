# Higher label adjacent chain obstruction

Date: 2026-11-01. Status: the uniform body theorem below has a complete derivation and is awaiting independent review. It excludes the last adjacent-chain body configuration identified by the [actual rank-two argument](pencil-geometry.md). It is not, on its own, an eta-cohomology or RC theorem.

The [entry](../ENTRY.md) and [specified problem](../input/39-syk-r-charge-concentration.md) were read in full. The complete body presentation, null window, and invariant-quadratic isomorphism from the pinned predecessor are used as established results. No finite physical-parameter enumeration or numerical rank certificate is used.

## Full body and accepted input

Put $S=\mathbb C[x,y,z]$ and $V_j=\operatorname{Sym}^j\mathbb C^2$, with

$$
Ex=0,\quad Ey=x,\quad Ez=2y,\quad Ee=0,\quad Ef=e,
$$

$$
Fx=2y,\quad Fy=z,\quad Fz=0,\quad Fe=f,\quad Ff=0.
\tag{1}
$$

The weights of $x,y,z,e,f$ are $2,0,-2,1,-1$. Set $\Delta=xz-y^2$. For $s\ge0$ and $b=2c\ge4$, retain the complete module

$$
M_{s,2c}=\operatorname{coker}\left[
S(-s-1)\otimes V_{2s+2c+2}
\longrightarrow S\otimes V_{2c}
\right],
\tag{2}
$$

whose relation columns are all coefficients of

$$
(x+2ty+t^2z)^{s+1}(e+tf)^{2c}.
\tag{3}
$$

Its critical degree is $d=s+c-1$. Work in any finite direct sum

$$
\mathcal B=\bigoplus_{s\ge0,\ c\ge2}
W_{s,c}\otimes(M_{s,2c})_{s+c-1},
\tag{4}
$$

with the complete multiplicity spaces $W_{s,c}$ and the same three body operators. The multiplicity factors are $\operatorname{SL}_2$-trivial. Write $\mathcal B^{[j]}$ for the corresponding degree-$j$ target.

The [pinned higher-label theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/higher-label-shadow.md) supplies the following exact facts.

* $\Delta:\mathcal B\to\mathcal B^{[2]}$ is an isomorphism.
* In each summand, $\operatorname{Ann}_x M_{s+t}$ is a free binary-polynomial window $\mathbb C[y,z]_t^{\,s+1}$ for $0\le t\le2c$. Multiplication by a nonzero binary polynomial is injective when both degrees stay in this window.
* For a nonzero highest-weight critical coefficient $\gamma$ with $x^2\gamma=0$, exactly two possibilities remain: $x\gamma=0$ and $\dim S_2\gamma=3$, or $x\gamma\ne0$, $\operatorname{Ann}_2(\gamma)=\mathbb Cx^2$, and $\dim S_2\gamma=5$.
* Every nonzero middle-degree coefficient in $\mathcal B^{[1]}$ has quadratic shadow at least three. If it is highest and its shadow has dimension three, it is killed by $x$.

All of these facts retain source relations. In particular $(M_{s,2c})_{s+c-1}$ is not replaced by a free source when $c\ge2$.

## Main body theorem

**Theorem.** There are no weight vectors $\gamma,\beta\in\mathcal B$ satisfying

$$
\gamma\ne0,\qquad E\gamma=0,\qquad E\beta=\gamma,
\qquad z^2\beta=0.
\tag{5}
$$

The statement is uniform in every higher even label, depth, and complete multiplicity. It makes no assumption about the individual quadratic rank of $\beta$ or $\gamma$.

### Weight of a singular-square kernel

On the actual exterior body $Z=E_{2r}\otimes\mathbb C^2$, critical physical degree is $2r-2$. Decompose according to the two flavor degrees $k$ and $2r-2-k$. Multiplication by $z$ is the symplectic Lefschetz operator on the second flavor. Its square is injective on second-flavor exterior degree at most $r-2$.

Consequently every weight occurring in the kernel of $z^2$ at the critical degree is nonpositive. Indeed a kernel can only occur when the second-flavor degree is at least $r-1$, and its body weight is then

$$
k-(2r-2-k)\le0.
\tag{6}
$$

This applies to every summand in (4), since each $M_{s,2c}$ is an actual body channel with the same critical grading after its determinant twist. It also applies to their direct sum.

Let $w$ be the highest weight of $\gamma$ in (5). Then $\beta$ has weight $w-2$, so (6) gives $w\le2$. Finite-dimensional $\operatorname{SL}_2$ representation theory gives $w\ge0$, and all present weights are even. Thus $w$ is either zero or two.

### Complete raising identity

Apply $E$ repeatedly to the literal last equation of (5). The result is

$$
\begin{aligned}
yz\beta&=-\tfrac14z^2\gamma,\\
xz\beta+2y^2\beta&=-2yz\gamma,\\
xy\beta&=-\tfrac12xz\gamma-y^2\gamma,\\
x^2\beta&=-4xy\gamma,\\
x^2\gamma&=0.
\end{aligned}
\tag{7}
$$

These identities follow from the actual derivation (1); no target projection or division has been introduced. For example the fourth and fifth identities come from $E^4(z^2\beta)=24x^2\beta+96xy\gamma$ and $E^5(z^2\beta)=120x^2\gamma$.

Since $x^2\gamma=0$, the accepted highest-line dichotomy leaves quadratic rank three or five. The next two subsections exclude both cases.

### The rank-three branch

Suppose $x\gamma=0$. Equation (7) gives $x^2\beta=0$ and $xy\beta=-y^2\gamma$. Both $x\beta$ and $y\gamma$ are in the middle-degree $x$-annihilator. The binary-window injection of $y$ therefore gives

$$
x\beta=-y\gamma.
\tag{8}
$$

Hence $xz\beta=-yz\gamma$, and the second equation of (7) becomes

$$
y^2\beta=-\tfrac12yz\gamma.
\tag{9}
$$

Multiplying (9) by $z$ and the first equation of (7) by $y$ produces the same left side with two different coefficients:

$$
y^2z\beta=-\tfrac12yz^2\gamma
\quad\text{and}\quad
y^2z\beta=-\tfrac14yz^2\gamma.
$$

Thus $yz^2\gamma=0$. In each full null-window component, the critical relative degree is $c-1$ and the degree after multiplication by $yz^2$ is $c+2$. Both lie in $[0,2c]$, because $c\ge2$. The binary polynomial $yz^2$ therefore acts injectively. This forces $\gamma=0$, contradicting (5).

### Reduction of the rank-five branch

Now suppose $x\gamma\ne0$. Weight $w=0$ is impossible: a highest weight-zero vector is invariant, so $x^2\gamma=0$ would annihilate the whole $V_4$ summand of $S_2$. Its quadratic rank would be at most one. Hence $w=2$.

There is a unique decomposition

$$
\beta=\tfrac12F\gamma+\eta,
\qquad E\eta=0,\qquad\operatorname{wt}(\eta)=0.
\tag{10}
$$

The vector $\eta$ is invariant. Since $F(x^2\gamma)=0$, equation (1) gives $x^2F\gamma=-4xy\gamma$. Comparing (10) with (7) gives

$$
x^2\eta=-2xy\gamma.
\tag{11}
$$

The source presentation (2) has no relation of highest weight zero or two. Its invariant source multiplicity is exactly one when $s$ is odd and is zero when $s$ is even: the decomposition

$$
S_{s+c-1}=\bigoplus_jV_{2s+2c-2-4j}
$$

contains $V_{2c}$ exactly when $s$ is odd, whereas the source relation module $S_{c-2}\otimes V_{2s+2c+2}$ has minimum highest weight $2s+6$.

On every even-depth component, $\eta=0$, so (11) gives $xy\gamma=0$. Together with $x^2\gamma=0$ and the full null-window injection of $y$, this implies $x\gamma=0$ on that component.

For odd depth $s\ge3$, the target relation module is $S_c\otimes V_{2s+2c+2}$, whose minimum highest weight is $2s+2\ge8$. Multiplication by $x^2$ sends a nonzero polynomial highest vector of weight two to a nonzero polynomial highest vector of weight six. No weight-six relation is present, so $x^2$ is injective on the source highest-weight-two space. Thus these components of $\gamma$ are zero.

It remains only to treat depth $s=1$. The following explicit calculation proves the same injection for every $c\ge2$.

## Depth-one highest-weight-two injection

Set

$$
A=xf-ye,\qquad B=xf^2-2yef+ze^2.
\tag{12}
$$

Here $A$ is highest of weight one and $B$ is invariant. The unique source highest-weight-two line of $(M_{1,2c})_c$ is represented by

$$
\gamma_c=eAB^{c-1}.
\tag{13}
$$

It is unaffected by source relations, whose minimum highest weight is eight. To prove $x^2\gamma_c\ne0$ in the full quadratic target, it suffices to show that its unique possible weight-six relation is not divisible by $x^2$ in the polynomial presentation.

Write

$$
(x+2ty+t^2z)^c=\sum_iQ_i t^i,
\qquad
(x+2ty+t^2z)^2(e+tf)^{2c}=\sum_jR_jt^j.
\tag{14}
$$

The unique weight-six highest vector of the relation module $S_c\otimes V_{2c+4}$ maps to

$$
\mathcal R_c=\sum_{i=0}^{2c-1}a_iQ_iR_{2c-1-i},
\qquad
a_i=(-1)^i\frac{(i+5)!(2c-i)!}{5!(2c)!}.
\tag{15}
$$

Indeed $EQ_i=(2c-i+1)Q_{i-1}$ and $ER_j=(2c+5-j)R_{j-1}$, so the highest-vector recurrence is $a_{i+1}(2c-i)+a_i(i+6)=0$. The next Cartan summand of $S_c$ has highest weight $2c-4$ and cannot contribute to weight six; hence (15) spans the entire relevant relation line.

For every $c\ge3$, setting $x=f=0$ gives

$$
\left.\mathcal R_c\right|_{x=f=0}
=32a_{2c-3}\binom c3
\frac{(c+4)(c+5)}{2(c+1)(2c+1)}
y^5z^{c-3}e^{2c}\ne0.
\tag{16}
$$

Only $j=2,3,4$ contribute to this evaluation. Factoring $32a_{2c-3}\binom c3$ leaves

$$
1-\frac{c-3}{c+1}
+\frac{(c-3)(c-4)}{(2c+1)(2c+2)}
=\frac{(c+4)(c+5)}{2(c+1)(2c+1)},
$$

which proves (16), including the boundary values where a binomial coefficient vanishes.

For the remaining label parameter $c=2$, the same symbolic relation (15), restricted to $f=0$, is

$$
\left.\mathcal R_2\right|_{f=0}
=(-36x^2yz+32xy^3)e^4.
\tag{17}
$$

It is not divisible by $x^2$. Thus (15) is never an $x^2$ multiple for $c\ge2$, while $x^2\gamma_c$ is a nonzero polynomial $x^2$ multiple. It cannot be a relation. This proves

$$
\boxed{x^2:\bigl((M_{1,2c})_c\bigr)^{\mathrm{highest},\,2}
\hookrightarrow(M_{1,2c})_{c+2}
\qquad(c\ge2).}
\tag{18}
$$

This is a uniform body-label calculation. The boundary treatment of $c=2$ is not a finite physical $(q,N)$ rank experiment.

Returning to the main theorem, the depth-one components of $\gamma$ are therefore zero. All odd-depth components are zero and every even-depth component is killed by $x$. Hence $x\gamma=0$ in the full sum, contradicting the assumed rank-five branch. Both branches have been excluded, proving (5).

## Consequence for a six-dimensional quadratic shadow

The same argument gives a full fixed-plane description useful independently of the actual-net calculation. Let $\mathcal S\subset\mathcal B$ be a Borel-stable plane and put $T=S_2\mathcal S$. Suppose $\dim T\le6$. Then either

$$
\mathcal S\subset\operatorname{Ann}_x\mathcal B,
\tag{19}
$$

or there is a weight basis $\gamma,\beta$ and a nonzero scalar $a$ such that

$$
\boxed{
x\gamma=0,\qquad x\beta=a\,y\gamma,\qquad
E\gamma=0,\qquad E\beta\in\mathbb C\gamma,
\qquad\operatorname{wt}(\beta)=\operatorname{wt}(\gamma)-2.
}
\tag{20}
$$

In the latter case $\dim T=6$ and $x^2\mathcal S=0$. In particular every such fixed plane has a coefficient of quadratic rank three; no coefficient-rank floor was assumed.

Here is a derivation retaining the possible rank drop. Choose a maximal-weight highest vector $\gamma\in\mathcal S$. If its quadratic rank is six, then $S_2\gamma$ is a five-step Borel chain with highest weight $\operatorname{wt}(\gamma)+4$, together with the invariant-product line $\mathbb C\Delta\gamma$. Since $\Delta\mathcal S$ has no weights above $\operatorname{wt}(\gamma)$, Borel stability and injectivity of $\Delta$ force $\mathcal S$ to be a line, a contradiction.

If the top rank is five, its target is a four-step Borel chain with highest weight $w+2$, together with the line $\mathbb C\Delta\gamma$ at weight $w$. A second independent highest coefficient $\beta$ cannot fit inside a total target of dimension six. First, if $\beta$ has rank six, then the entire target is $S_2\beta$, whose only highest weights are $w'+4$ and $w'$, where $w'\le w$ is the weight of $\beta$. The independent highest vectors $\Delta\gamma,\Delta\beta$ would require $w=w'+4$; but $S_2\gamma$ then has a nonzero vector of weight $w'+6$, above the whole target. Equal weights would instead require two independent highest vectors where only one exists. Thus this case is impossible. If $\beta$ has rank three or five and smaller weight, its shadow intersects $S_2\gamma$ in at most the one invariant-product line, requiring total shadow at least seven. At equal weight, a rank-three coefficient again requires at least seven. For two rank-five coefficients, independent highest chain outputs require at least eight; proportional outputs produce a nonzero linear combination killed by both $x^2$ and $xy$, reducing to the preceding rank-three case. The remaining possibility is a chain basis with $E\beta=\gamma$. Then $\Delta\beta$ is independent of $S_2\gamma$, since its raising image is $\Delta\gamma$, whereas the weight-$w-2$ raising image in $S_2\gamma$ is proportional to $xz\gamma+2y^2\gamma$. A target of dimension six therefore has no weight $w-6$, forcing $z^2\beta=0$. The main theorem excludes this case.

Thus the maximal highest coefficient has rank three and $x\gamma=0$. If the whole plane is not killed by $x$, choose $\beta$ with $x\beta\ne0$. The three independent outputs $S_2\gamma$ lie in $\ker(x:T\to\mathcal B^{[3]})$, while $S_2(x\beta)$ has dimension at least three. Rank-nullity forces equality throughout: $\dim T=6$, $\ker(x|_T)=S_2\gamma$, and $x\beta$ has quadratic rank three. The vector $x\beta$ is highest, so the middle-degree dichotomy gives $x^2\beta=0$. Consequently $xy\beta$ is a nonzero highest vector in $S_2\gamma$, hence a nonzero multiple of $y^2\gamma$. The binary-window injection of $y$ gives (20), and comparison of weights gives the displayed weight difference.

Statement (20) is a Borel-fixed-space classification. It does not assert that every arbitrary plane of shadow six has a rank-three coefficient: a nonfixed plane may acquire such a coefficient in its Borel degeneration. A valid actual-net incidence argument must retain that degeneration and the actual raw equation.

## Actual interface and remaining scope

In the companion actual rank-two argument, a Borel-fixed tensor with an adjacent coefficient chain has the form corresponding to $E\beta=\gamma$. The branch with $z^2\beta\ne0$ is treated there by actual auxiliary rows and the inherited complete five-shadow exclusion. The theorem (5) removes the complementary branch for every higher even body label, including arbitrary mixtures and multiplicities.

The actual second compound still requires the companion auxiliary calculations and generic-open transfer. Even a complete rank-two raw-source exclusion leaves every higher coefficient rank, the spectator-sensitive eta evaluation rank, incoming boundaries, primitive repairs, and higher compounds. No all-$q$, all-$N$ RC conclusion follows from the body theorem alone.
