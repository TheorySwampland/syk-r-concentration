# The four-term volume pencil satisfies the conormal inequality above degree three

This note extends the cubic diagnostic to a natural family in every odd degree. The cubic member has $\dim L=30>28=\dim Q$, but every member of odd degree $q\ge5$ satisfies $\dim Q>\dim L$. The higher-degree statement follows from monomial counting; it needs no full exterior matrix or product-space computation.

## Family and conclusion

Let $q\ge5$ be odd, put $s=q-1$, and write

$$
V=\langle x,y,z\rangle\oplus A\oplus B\oplus C,
\qquad \dim A=\dim B=\dim C=s.
$$

Let $a,b,c$ be respective nonzero volume forms of the three blocks and set

$$
\alpha=x(a+c)+y(b+c)\in\Lambda^qV.
$$

As usual, define $L=\operatorname{Ann}^q(\alpha)$, $R=\operatorname{Ann}^{q-1}(\alpha)$, $T=\operatorname{Ann}^{q+1}(\alpha)$, and $Q=L^2+RT$. Then

$$
\boxed{\dim Q-\dim L\ge\binom{2q}{q}-(8q^2-3q+4)>0.}
\tag{1}
$$

At $q=5$, this gives a margin of at least $63$.

## Monomial subspace

Fix bases in the three blocks. A monomial annihilates each of the four individual terms $xa,xc,yb,yc$ precisely when it is divisible by a generator of the monomial ideal

$$
I=(xy,\ xBC,\ yAC,\ ABC).
$$

Here $xBC$ denotes all monomials $xuv$ with $u$ a basis vector of $B$ and $v$ a basis vector of $C$, and the other block products have the corresponding meaning. In particular, $I_q\subseteq L$.

Consider a degree-$2q$ monomial and let $(u,v,w)$ count its selected vectors in $(A,B,C)$. The monomial belongs to $I_q^2$ exactly under the following conditions:

| Selected distinguished vectors | Required block counts |
| --- | --- |
| Both $x,y$ | $u,v,w\ge1$ |
| $x$ alone | $u\ge1$, $v,w\ge2$ |
| $y$ alone | $v\ge1$, $u,w\ge2$ |
| Neither $x,y$ | $u,v,w\ge2$ |

To see sufficiency, select respectively the disjoint generator pairs $(xy,ABC)$, $(xBC,ABC)$, $(yAC,ABC)$, or $(ABC,ABC)$. Each generator has degree at most three, hence at most $q$. Distribute the remaining selected vertices between the two generators until both factors have degree $q$; their required remaining capacities are nonnegative and sum to the number of remaining vertices. Necessity follows by considering the possible disjoint generator pairs. The inclusion of $z$ does not affect this criterion.

## Complement count

Since $s\ge4$, the bad conditions below do not overlap except where explicitly grouped. Counting degree-$2q=2s+2$ monomials that fail the criterion gives:

| Status of $x,y$ | $z$ absent | $z$ present | Total |
| --- | ---: | ---: | ---: |
| Both present | $3$ | $6s$ | $6s+3$ |
| $x$ alone | $2s$ | $4s^2+3$ | $4s^2+2s+3$ |
| $y$ alone | $2s$ | $4s^2+3$ | $4s^2+2s+3$ |
| Neither present | $0$ | $3s$ | $3s$ |

For the first row, a bad monomial has one empty block. The other two blocks are full when $z$ is absent; when $z$ is present, exactly one of their $2s$ vectors is omitted.

For the second row with $z$ absent, the selected block degree is $2s+1$. The only failures have exactly one selected vector in either $B$ or $C$, while the other two blocks are full, giving $2s$. With $z$ present, the selected block degree is $2s$. An empty $A$, $B$, or $C$ gives one monomial each. Exactly one selected vector in $B$ gives $s\cdot2s=2s^2$ monomials, because one vector is then omitted from $A\oplus C$; the same holds for $C$. These failure events are disjoint: two blocks with at most one selected vector would force at least $2s-2>s$ vectors in the remaining block, and an empty $A$ cannot coexist with a deficient $B$ or $C$. The third row is symmetric.

For the fourth row, the selected block degree is $2s+2$ or $2s+1$. A block with at most one selected vector is impossible in the first case. In the second case it must have exactly one selected vector, with the other two blocks full, giving $3s$.

Therefore the total complement is

$$
(6s+3)+2(4s^2+2s+3)+3s
=8s^2+13s+9
=8q^2-3q+4.
$$

Distinct monomials are linearly independent, so

$$
\dim Q\ge\dim I_q^2=\binom{3q}{q}-(8q^2-3q+4).
\tag{2}
$$

## Comparison with the annihilator

For every nonzero degree-$q$ form in dimension $3q$, multiplication from degree $q$ has rank at least $\binom{2q}{q}$. Indeed, fix a nonzero coefficient on a support $S$ of size $q$, use source columns indexed by the $q$-subsets $U$ of the complement of $S$, and target rows indexed by $S\cup U$. This square submatrix is diagonal, with each diagonal entry equal up to sign to the chosen nonzero coefficient. Hence

$$
\dim L\le\binom{3q}{q}-\binom{2q}{q}.
\tag{3}
$$

For $f(q)=8q^2-3q+4$, one has $\binom{10}{5}=252>189=f(5)$. The central binomial coefficient grows from $q$ to $q+1$ by the factor $2(2q+1)/(q+1)>3$, while

$$
3f(q)-f(q+1)=16q^2-22q+3>0\qquad(q\ge2).
$$

Thus $\binom{2q}{q}>f(q)$ for every integer $q\ge5$. Combining (2) and (3) proves (1).

## Cubic boundary and review

At $q=3$, $s=2$ and the disjointness claim in the second counting row fails: its two singleton-block events overlap. The formula (2) is therefore not asserted at that boundary. Its corrected monomial-square dimension is $25$, which is compatible with the independently checked full product dimension $28$ and annihilator dimension $30$ of the cubic pencil.

The parent investigation supplied the monomial-ideal route and conjectured the closed complement count. The present note supplies the count, exact-degree partition argument, and uniform comparison proof. The parent independently derived the count in all four occupancy strata and cross-checked the completed argument; this parent-contributor check passes. It is not an uninvolved review. A fresh independent review remains requested before treating this as an accepted family theorem.
