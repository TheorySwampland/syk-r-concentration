# Primitive quadratic output rank

Date: 2026-10-27. Author: Lacia.

Status: a sharp uniform rank theorem for a linear exterior operator, and its application to the actual stationary primitive domain, awaiting independent review. For odd $q\ge7$, a linear operator $T:\Lambda^qR\to\Lambda^{q+1}R$ that is not multiplication by one vector has at least $\binom{2q-3}{q}$ independent outputs $\eta T(\eta)$. Consequently a small actual multiplier kernel cannot admit primitive reconstruction on the entire linear coefficient space. Its stationary coefficient obstruction is already linear, strengthening the previous first-or-second-order alternative. No quantitative bound for a proper coefficient domain, or projected $9\rho$ estimate, is claimed.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Sharp output theorem

Let $q\ge7$ be odd, let $\dim R=n=3q-2$, and put $E=\Lambda R$. For a linear map $T:E_q\to E_{q+1}$ define

$$
\mathcal W_T=\operatorname{span}\{\eta T(\eta):\eta\in E_q\}
\subset E_{2q+1}.
$$

Equivalently, this is the image of the polarized map

$$
\mathcal Q_T:\operatorname{Sym}^2(E_q)\longrightarrow E_{2q+1},
\qquad
\eta\theta\longmapsto\eta T(\theta)+\theta T(\eta).
\tag{1}
$$

**Theorem.** Exactly one of the following holds:

* $T(\eta)=\eta u$ for one vector $u\in R$, and $\mathcal W_T=0$.
* $T$ has no such expression, and

$$
\boxed{\dim\mathcal W_T\ge R_q:=\binom{2q-3}{q}=\binom{2q-3}{q-3}.}
\tag{2}
$$

The bound is attained. The proof below computes the output rank of every irreducible highest-weight model and then uses rank semicontinuity.

## Highest-weight reduction

Let $\varepsilon_A$ denote exterior multiplication by a volume on a subspace $A$, and let $\iota_B$ denote contraction by a decomposable covector supported on a disjoint subspace $B$. The skew Pieri rule gives the multiplicity-free decomposition

$$
\operatorname{Hom}(E_q,E_{q+1})
\cong
\bigoplus_{k=0}^{q}
\mathbb S_{(2^{k+1},1^{n-2k-1})}R\otimes(\det R)^{-1}.
\tag{3}
$$

This is the exterior-power case of the rule stated in [Hunziker–Miller–Sepanski, Section 1.1](https://arxiv.org/pdf/1911.11045). Indeed $E_q^*\cong E_{n-q}\otimes(\det R)^{-1}$, and adding a vertical strip of length $q+1$ to the column of length $n-q$ gives precisely the partitions in (3).

For a standard basis, a highest-weight vector in the $k$th summand is

$$
T_k=\varepsilon_{e_1\cdots e_{k+1}}
\iota_{e_{n-k+1}^*\cdots e_n^*}.
\tag{4}
$$

Its weight is $(1^{k+1},0^{n-2k-1},-1^k)$. Every upper-triangular raising operator kills (4): its action on the first wedge creates a repeated basis vector, and its action on the final covector wedge does the same. The map is nonzero on $E_q$, since $q-k\le n-2k-1$. Distinct $k$ give the distinct highest weights in (3).

The $k=0$ summand is exactly the space of vector-multiplication operators. It is killed by $T\mapsto\mathcal Q_T$, because $q$ is odd. Thus (1) descends to the quotient by this summand. The remaining highest-weight output maps computed below are all nonzero, so this descended equivariant map is injective on every summand and hence on their direct sum.

Any nonzero projective class in this quotient has a highest-weight class in its orbit closure. One elementary way to see this is to use a torus limit to select a weight vector, then use successive unipotent limits to select the top nonzero term of a raising operator. Each such step raises the weight; the finite weight set makes the process terminate at a vector killed by all raising operators. Multiplicity-freeness and the distinct highest weights in (3) identify its line with one of (4), with $k\ge1$.

The rank of (1) cannot increase in such a limit. It is therefore enough to prove (2) for $T_k$, $1\le k\le q$.

## Exact highest-weight output

Write

$$
R=A\oplus B\oplus C,
\qquad \dim A=k+1,\quad\dim B=k,
\quad m:=\dim C=n-2k-1,
$$

so $T_k=\varepsilon_A\iota_B$. Every output contains the full $A$ volume. Terms of an input containing an $A$ coordinate can consequently be discarded for this calculation.

For a monomial output with $j<k$ coordinates in $B$, choose a monomial $c\in\Lambda^{q-k}C$ in its $C$ support and write the rest as a degree-$q$ monomial $a$ with exactly those $j$ coordinates in $B$. Polarizing the inputs $a$ and $\operatorname{vol}_B c$ gives, up to a nonzero sign, the desired output

$$
\operatorname{vol}_A\,a c.
$$

The second polarized term is zero because $a$ does not contain the full $B$ volume. Hence every such output monomial occurs.

The component containing all $k$ coordinates in $B$ is, up to sign,

$$
\operatorname{vol}_A\operatorname{vol}_B\,c^2,
\qquad c\in\Lambda^{q-k}C.
$$

When $k$ is even, $q-k$ is odd and this component is zero. When $k$ is odd, $q-k$ is even and its squares span $\Lambda^{2q-2k}C$: polarize disjoint monomials of degree $q-k$. At $k=q$ the same assertion is the scalar case. These constructions also account for every possible output support, so they give the exact rank

$$
\boxed{
\dim\mathcal W_{T_k}
=
\begin{cases}
\displaystyle\binom{3q-k-3}{q-3},&k\text{ odd},\\[6pt]
\displaystyle\binom{3q-k-3}{q-3}
-\binom{3q-2k-3}{q-3},&k\text{ even}.
\end{cases}
}
\tag{5}
$$

For odd $k$, the first line is minimized at $k=q$, where it equals $R_q$. This also proves attainability in (2).

## Uniform even-index bound

Put $d=q-3$. At $k=2$, Pascal's identity gives

$$
\dim\mathcal W_{T_2}
=\binom{3q-6}{d-1}+\binom{3q-7}{d-1}
\ge2\binom{2q-3}{d-1}
\ge\binom{2q-3}{d},
\tag{6}
$$

where the last inequality is $2(q-3)\ge q+1$, valid for $q\ge7$.

For even $k\ge4$, telescope the second line of (5) and retain its four largest summands. Since $k\le q-1$, this gives

$$
\dim\mathcal W_{T_k}
\ge\sum_{j=1}^{4}\binom{2q-2-j}{q-4}.
\tag{7}
$$

Divide (7) by $R_q$. The four ratios are

$$
\frac{q-3}{q+1},\quad
\frac{q-3}{2q-3},\quad
\frac{q(q-3)}{(2q-3)(2q-4)},\quad
\frac{q(q-1)(q-3)}{(2q-3)(2q-4)(2q-5)}.
$$

Their sum exceeds one for every $q\ge5$. Multiplying its difference from one by the positive denominator $(q+1)(2q-3)(2q-4)(2q-5)$, and writing $u=q-5$, gives

$$
7u^4+70u^3+239u^2+296u+60>0.
\tag{8}
$$

Equations (5)--(8) prove the required bound in every highest-weight summand, and hence establish the theorem.

## Actual primitive output confinement

Return to the [stationary primitive setup](20261027-stationary-primitive-coefficient-locus.md). Fix an actual multiplier kernel $J\subset E_{q-3}$ of codimension $r$, with

$$
r\le2q(q-3),\qquad r<R_q,
$$

and its canonical primitive $P$. Let $D_P\subset E_q$ be its linear coefficient domain and let $T_P:D_P\to E_{q+1}$ be the unique reconstruction, so

$$
F T_P(\eta)=\eta P(F)\qquad(F\in J,\ \eta\in D_P).
\tag{9}
$$

For every $\eta\in D_P$, multiply (9) by $\eta$. Since $\eta^2=0$ and $\deg F$ is even, one obtains

$$
F\eta T_P(\eta)=0\qquad(F\in J).
$$

Top pairing therefore gives the literal confinement

$$
\boxed{
\operatorname{span}\{\eta T_P(\eta):\eta\in D_P\}
\subseteq J^\perp\subset E_{2q+1},
\qquad\dim J^\perp=r.
}
\tag{10}
$$

This holds on the entire linear domain, before the cycle equation $\eta T_P(\eta)=0$ is imposed. It is not merely a property of the actual quadratic zero locus.

**Corollary.** For odd $q\ge7$, a nonzero actual canonical primitive in the stated rank range has

$$
\boxed{D_P\ne E_q.}
\tag{11}
$$

If $D_P=E_q$, equations (2) and (10), with $r<R_q$, force $T_P(\eta)=\eta u$. But then the actual normalized cycle at its original coefficient is an incoming boundary, contrary to its nonzero cohomology class. This proves (11).

Thus at every such actual pair there is a first-order coefficient direction that cannot lift while both $J$ and the distinguished Betti class remain fixed. Indeed fixing those invariants fixes $P$, and the lifted coefficient must lie in the proper linear space $D_P$. The previous possibility that all first-order directions lift but a quadratic obstruction first appears at second order is excluded in this range.

## Proper-domain continuation

The sharp exponential bound (2) concerns a map defined on all of $E_q$. Its direct application proves the strict linear defect (11). An arbitrary extension of $T_P$ off a proper domain can introduce many unrelated quadratic outputs, so the rank theorem alone does not give a restriction estimate with a controlled error.

The separate [primitive-curvature theorem](20261027-stationary-coefficient-curvature-codimension.md) supplies that quantitative step using the actual ideal $EJ$. If $1\le s\le q-1$ and $r<\binom{q-3+s}{s}$, it proves

$$
\operatorname{codim}_{E_q}D_P\ge\binom{2q-s-1}{q}.
$$

In particular $r\le q^2-9$ and odd $q\ge9$ allow $s=3$, giving $\operatorname{codim}D_P\ge\binom{2q-4}{q}$. That argument controls low-degree primitive curvatures through the first syzygies of $EJ$ and exterior-algebra injectivity; it does not require a restriction extension of the highest-weight proof above. The cost of moving $J$ or its distinguished class, and hence the full projected conormal estimate, remains open.
