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
