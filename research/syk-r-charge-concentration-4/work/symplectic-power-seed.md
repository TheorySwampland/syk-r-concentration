# A uniform symplectic-power seed

Date: 2026-11-15. Status: the primitive preimage theorem, uniform coefficient-rank estimate, and cohomological injection below have complete derivations, pending independent review. The subsequent [exact evaluation theorem](primitive-highest-evaluation-rank.md) and [stronger seed range](symplectic-power-range.md) improve the sufficient condition from $q\ge4a+1$ to $q\ge3a+1$. This note retains the original proof and actual target-boundary interface. No new RC concentration range is asserted.

The [entry](../ENTRY.md) was reread in full. The predecessor's [central even injection](../../syk-r-charge-concentration-3/work/central-even-injection.md) supplies power one for every odd $q\ge5$. The argument below treats higher powers and retains their actual target boundaries. It uses no finite physical-parameter rank calculation.

## Statement

Let $a\ge2$, let $q\ge4a+1$ be odd, and let $\dim W=2q+3$. Fix any maximal-rank two-form $\beta\in\Lambda^2W$. There is a nonempty Zariski-open dense set of $c\in\Lambda^qW$ such that

$$
\boxed{
\beta^a:H_c^{q+1-a}(W)\longrightarrow H_c^{q+1+a}(W)
\quad\text{is injective}.
}
\tag{1}
$$

In fact the same open satisfies the stronger literal preimage property

$$
\boxed{
\{b\in\Lambda^{a+1}W:
cb\in\beta^a\Lambda^{q+1-a}W\}=0.
}
\tag{2}
$$

For $a\ge2$, the incoming degree $a+1$ is strictly below $2a$, so no compulsory multiple of $\beta^a$ occurs in the source of (2). The power-one theorem has its separate unavoidable line $\mathbb C\beta$ and is used at its established scope.

## Exact primitive quotient

Put $n=q+1$, so $\dim W=2n+1$, and split

$$
W=\mathbb Cz\oplus Z,\qquad \dim Z=2n,\qquad \beta=\omega\in\Lambda^2Z
$$

with $\omega$ nondegenerate. Write $L=\omega\wedge-$ and let $P^rZ$ denote the symplectic primitive space in degree $r\le n$.

The ordinary exterior Lefschetz decomposition shows that

$$
L^a:\Lambda^{n-a}Z\longrightarrow\Lambda^{n+a}Z
$$

is an isomorphism, whereas its map from degree $n-a-1$ to $n+a-1$ is injective and misses exactly $L^{a-1}P^{n-a+1}Z$. Therefore

$$
\boxed{
\Lambda^{n+a}W/
\bigl(\omega^a\Lambda^{n-a}W\bigr)
\simeq z\,L^{a-1}P^{n-a+1}Z.
}
\tag{3}
$$

This quotient retains the full target boundary test; no cohomology projection is used in defining it.

Write

$$
c=c_0+zc_1,\qquad
c_0\in\Lambda^{n-1}Z,\quad c_1\in\Lambda^{n-2}Z,
$$

and

$$
b=b_0+zb_1,\qquad
b_0\in\Lambda^{a+1}Z,\quad b_1\in\Lambda^aZ.
$$

The $z$ coefficient of $cb$ is $c_1b_0-c_0b_1$. Let $\pi$ project onto $L^{a-1}P^{n-a+1}Z$ in the Lefschetz decomposition of $\Lambda^{n+a-1}Z$. Then (2) is exactly injection of the actual linear map

$$
F_{c_0,c_1}:
\Lambda^{a+1}Z\oplus\Lambda^aZ
\longrightarrow L^{a-1}P^{n-a+1}Z,
\qquad
F(b_0,b_1)=\pi(c_1b_0-c_0b_1).
\tag{4}
$$

The two coefficient components $c_0,c_1$ are independent original coefficient variables.

## A uniform evaluation rank

For fixed nonzero $b=(b_0,b_1)$, regard (4) as a linear evaluation map in $(c_0,c_1)$. Define

$$
\boxed{
R_{n,a}=
\binom{2n-2a-2}{n-2a}
-\binom{2n-2a-2}{n-2a-2}.
}
\tag{5}
$$

Every such evaluation map has rank at least $R_{n,a}$.

Here is a complete reduction and rank construction. Under $\operatorname{Sp}(Z)$ the source of (4) is the multiplicity-free sum

$$
\bigoplus_{j=0}^{\lfloor(a+1)/2\rfloor}L^jP^{a+1-2j}Z
\ \oplus\
\bigoplus_{j=0}^{\lfloor a/2\rfloor}L^jP^{a-2j}Z.
\tag{6}
$$

The two families have opposite parity of primitive degree and hence no repeated irreducible. Evaluation-rank loci in its projective space are closed and symplectic invariant. By the Borel fixed-point theorem, a nonempty rank locus contains one of the highest lines

$$
L^je_1\cdots e_s,\qquad
s=a+1-2j
\quad\text{or}\quad
s=a-2j,
\tag{7}
$$

in the indicated first or second source summand. Thus it suffices to give the rank bound at every line (7).

Choose the compatible Hermitian product with $L^\dagger=\Lambda$, the symplectic contraction. Put $k=n-a+1$. On a primitive $k$-form $\phi$,

$$
\Lambda^jL^{a-1}\phi
=\frac{j!(a-1)!}{(a-1-j)!}\,L^{a-1-j}\phi.
\tag{8}
$$

Every $j$ in (7) satisfies $j\le a-1$, since $a\ge2$, so this scalar is nonzero.

Split off the symplectic pairs $(e_i,f_i)$ for $1\le i\le s$, and call the remaining symplectic space $X$, of dimension $2M$ with $M=n-s$. Choose

$$
\psi\in P^{k-s}X=P^{M-a+1}X,\qquad
\phi=e_1\cdots e_s\psi.
$$

Then $\phi\in P^kZ$. The adjoint of evaluation at (7), applied to $L^{a-1}\phi$, first uses (8) and then extracts the $e_1\cdots e_s$ coefficient. Its result is a nonzero scalar multiple of

$$
L_X^{a-1-j}\psi.
\tag{9}
$$

The terms of $L$ involving the removed pairs vanish because their $e_i$ factor repeats. Equation (9) is injective on $P^{M-a+1}X$, since that primitive string has length $a$ and $a-1-j\le a-1$.

The smallest possible $M$ is $n-a-1$, attained at $s=a+1,j=0$. The dimensions $\dim P^{M-a+1}(\mathbb C^{2M})$ are nondecreasing with $M$: adjoining a symplectic pair and wedging by its first vector injects one such primitive space into the next. At the smallest $M$ the dimension is exactly (5). This proves the evaluation bound for every highest line, and hence every nonzero $b$.

The constructed adjoint outputs have the correct coefficient degrees: $n-2$ in the first source summand and $n-1$ in the second. Thus the argument does not enlarge the actual coefficient family.

## The incidence inequality for every $n\ge4a+2$

Let

$$
D_{n,a}=\dim\bigl(\Lambda^{a+1}Z\oplus\Lambda^aZ\bigr)
=\binom{2n+1}{a+1}.
$$

We prove the strict symbolic inequality

$$
\boxed{R_{n,a}>D_{n,a}\qquad(a\ge2,\ n\ge4a+2).}
\tag{10}
$$

At $n=4a+2$, formula (5) is

$$
R_{4a+2,a}=\frac{3a}{4a+1}\binom{6a+2}{2a+2},
\qquad
D_{4a+2,a}=\binom{8a+5}{a+1}.
$$

The factorization

$$
\binom{6a+2}{2a+2}
=\frac{\binom{6a+2}{a+1}\binom{5a+1}{a+1}}
{\binom{2a+2}{a+1}}
$$

and direct product comparison give

$$
\frac{\binom{6a+2}{2a+2}}{\binom{8a+5}{a+1}}
\ge
\left(\frac{(5a+2)(5a+1)}
{(7a+5)(2a+2)}\right)^{a+1}
\ge\left(\frac{22}{19}\right)^3>\frac32.
$$

For the middle inequality, subtracting $22/19$ from the rational factor has numerator $(a-2)(167a+91)$ after multiplying by its positive denominator. Since $(4a+1)/(3a)\le3/2$, this proves (10) at the entire symbolic boundary $n=4a+2$, without a list of parameter checks.

For growth in $n$,

$$
\frac{R_{n+1,a}}{R_{n,a}}
=\frac{(2n-2a)(2n-2a+1)}
{(n-2a+1)(n+1)}>3,
$$

where, writing $n=4a+2+t$, the numerator minus three times the denominator is $12a^2-7+6at+t^2>0$. Meanwhile

$$
\frac{D_{n+1,a}}{D_{n,a}}
=\frac{(2n+3)(2n+2)}
{(2n+2-a)(2n+1-a)}<\frac{16}{9}<2.
$$

Each of the two displayed factors is less than $4/3$ in the stated range. The ratio $R_{n,a}/D_{n,a}$ therefore increases, proving (10) everywhere required.

## Passage from incidence to actual cohomology

Let $\mathcal E$ be the full coefficient space of $(c_0,c_1)$, and form the incidence

$$
\{(c,[b])\in\mathcal E\times\mathbb P(\Lambda^{a+1}W):F_c(b)=0\}.
$$

Every fixed-source fiber has coefficient codimension at least $R_{n,a}$. Its dimension is therefore strictly less than $\dim\mathcal E$, by (10). Projection is closed because the source factor is projective. Its complement is a nonempty open on which (4) is injective, proving (2).

Now suppose a $c$-cycle $\alpha\in\Lambda^{n-a}W$ represents a class killed by $\beta^a$. The actual boundary equation is

$$
\beta^a\alpha=cb,\qquad b\in\Lambda^{a+1}W.
$$

Equation (2) forces $b=0$. Ambient multiplication by $\beta^a$ is injective in degree $n-a$, by the two Lefschetz blocks used in (3). Hence $\alpha=0$, proving (1). In particular this argument retains every possible incoming boundary in the target; ambient Lefschetz alone would not suffice.

All maximal-rank two-forms on this odd-dimensional space are conjugate under $\operatorname{GL}(W)$. The proof therefore works for any one fixed maximal-rank $\beta$, with a full coefficient open depending on that choice.

## Simultaneous seed and propagation interface

For fixed odd $q\ge5$, put

$$
m=\left\lfloor\frac{q-1}{4}\right\rfloor.
$$

Intersect the finite collection of opens above with the established power-one open. One fixed maximal-rank $\beta$ then satisfies, simultaneously,

$$
\boxed{
\beta^a:H_c^{q+1-a}\hookrightarrow H_c^{q+1+a}
\qquad(1\le a\le m)
}
\tag{11}
$$

for full generic $c$ in dimension $2q+3$.

The [hyperbolic extension](hyperbolic-exterior-extension.md) propagates this genuine seed through a pair of additional variables while keeping all mixed corrections. Its three-neighbor power criterion closes the diagonal range

$$
p\ge q+1,\qquad a\ge1,\qquad
p+a\le q+1+m,
$$

under the concentration hypotheses stated there. In this finite range those quotient dimensions are before the inherited first possible RC failure. In particular $q\ge9$ gives the next actual quadratic injection in dimension $2q+5$.

The later seed-range theorem supplies the larger common value $m_3=\lfloor(q-1)/3\rfloor$, and the target-boundary extension propagates through $a=h-1$ while retaining the actual source equation. The true incoming-target obstruction is now $a=h$, with $q=2h+1$. Powers beyond the stronger seed range and that endpoint remain separate obligations. No claim of all-dimensional strong Lefschetz, full alternating-corner injection, or RC follows from these action results alone.
