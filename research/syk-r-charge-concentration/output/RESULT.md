# Accepted result

The full fixed `conj:RC` remains unresolved. This file records results established in this research unit; imported coverage remains separately documented in the [input guide](../input/README.md).

## 1. Linear universal cycle

Let $V=\mathbb C^N$, let $q\ge1$ be odd, and let $0\le p<N-q$. If a complex-linear map $T:\Lambda^qV\to\Lambda^pV$ satisfies $C\wedge T(C)=0$ for every $C$, then

\[
T(C)=C\wedge\beta
\]

for a unique fixed $\beta\in\Lambda^{p-q}V$, with the negative-degree exterior power interpreted as zero. Thus every coefficient-linear universal cycle in this range is a boundary. The strict range matters; the review supplies a counterexample at $(N,q,p)=(6,3,3)$ outside it.

The [complete proof](../work/linear-universal-cycle.md), SHA-256 `1956ee8c9b88358b343817dc8711e702509743854b964a5e55f500975ee9ba6e`, passed a [fresh independent full review](../msg/linear-cycle-review.md) with no mathematical correction. The argument isolates monomial coefficients and then propagates them along an elementary connected disjointness graph. No finite numerical experiment is used to infer a universal assertion.

Every requested lower GCW degree satisfies the theorem's range. If generic cohomology fails there, clearing denominators of a rational cycle and splitting by coefficient degree gives a nonboundary homogeneous polynomial cycle. The constant component is zero, and the linear component is a boundary. Consequently a possible generic defect requires coefficient degree at least two.

This is a restriction on potential obstructions, not a new concentration range. It leaves higher coefficient degrees uncontrolled and does not settle RC or GCW.

## 2. Polynomial universal cycle in exterior degree q

Let $q\ge3$ be odd, $d\ge1$, and $N\ge2q+d$. Every homogeneous polynomial map $T:\Lambda^q\mathbb C^N\to\Lambda^q\mathbb C^N$ of coefficient degree $d$ satisfying $C\wedge T(C)=0$ identically is

\[
T(C)=f(C)C,
\]

where $f$ is a unique homogeneous scalar polynomial of degree $d-1$. The [complete proof](../work/polynomial-universal-cycle.md), SHA-256 `0ad1a476a71d782819b672ec71bc91c0563de9f4b7e9a33cd54d98be32197ce0`, passed a [fresh independent full review](../msg/polynomial-cycle-review.md) without mathematical correction.

The proof first shows a general support statement: if a coefficient-degree-$d$ universal cycle has exterior degree $p$ and $N\ge p+q+d$, every exterior monomial in a coefficient component contains some entire $q$-set appearing among that component's coefficient factors. For $p=q$, the component on $e_I$ is divisible by $c_I$. Comparing coefficients makes the resulting quotients equal along a disjointness graph. The graph remains connected after deleting all edges that could admit competing complementary-pair contributions; a direct common-neighbor count handles repeated coefficient factors as well.

At the first uncovered degree-$q$ layer, $N=3q+1$, all coefficient degrees $d\le q+1$ are covered. Since this dimension is even, degree $q$ lies in a required nonzero-index residue strictly below the central window. Any generic defect there must therefore have a nonboundary polynomial representative with a homogeneous component of coefficient degree at least $q+2$.

The theorem supplies no upper bound on the coefficient degree needed by a generic kernel. It does not extend the accepted RC dimension range.
