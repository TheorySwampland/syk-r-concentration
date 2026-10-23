# Sharpness of the two-factor cycle threshold

Date: 2026-10-23. Author: Lacia.

Status: a general geometric consequence, awaiting independent review. Every balanced coefficient on the odd base has a nonboundary degree-$q$ cycle with two linear factors. For generic coefficients and odd $q\ge7$, the two-factor class locus has dimension at least $6q-8$, while no nonzero cycle has three independent linear factors. This is a sharp limit on strengthening the recent factor exclusion, not a counterexample to RC or a principal-chain witness.

The [unit entry](../ENTRY.md) governs this exploration. No finite exterior instance, enumeration, or numerical multiplication rank is used. The argument adapts the earlier [determinant-line obstruction](two-plane-normal-rank.md#the-uniform-gap-has-a-sharp-geometric-depth-limit) to the odd base and combines it with the [three-plane exclusion](exact-staircase-threshold.md#three-plane-consequence).

## Quotient kernel

Let $q\ge5$ be odd, let $\dim R=m=3q-2$, and fix $\gamma\in\Lambda^qR$. For a two-plane $L\subset R$, put

$$
n=m-2=3q-4,\qquad p=q-2,\qquad
e=\binom np,
$$

and consider the square map

$$
\phi_L:\Lambda^p(R/L)\longrightarrow\Lambda^{q+p}(R/L),
\qquad u\longmapsto(\gamma\bmod L)u.
\tag{1}
$$

The two exterior degrees are complementary because $q+2p=n$. Under top-degree duality, (1) is alternating: its bilinear form is $(u,v)\mapsto(\gamma\bmod L)uv$, and $p$ is odd.

For a nonzero volume $\ell\in\det L$, multiplication by $\ell$ gives an injection

$$
\det L\otimes\ker\phi_L
\hookrightarrow\operatorname{Ann}(\gamma)^q,
\qquad \ell\otimes u\longmapsto\ell u.
\tag{2}
$$

This map is intrinsic: changing a lift of $u$ adds a factor from $L$, which is killed by $\ell$. Its image consists exactly of the cycles divisible by $\det L$. Any two members of the image have zero exterior product.

If $\gamma$ is nonzero and multiplication by $\gamma$ is injective in degree one, the image (2) also injects into $A=H_\gamma^q$. Indeed, a nonzero boundary here is a scalar multiple of $\gamma$; divisibility by $\ell$ would give a nonzero linear annihilator of $\gamma$. The accepted balanced open supplies this lower gap.

## A singular two-plane always exists

On $G=\operatorname{Gr}(2,R)$ let $Q$ be the universal quotient bundle of rank $n$. The coefficient gives the alternating bundle map

$$
\phi_\gamma:\Lambda^pQ\longrightarrow
(\Lambda^pQ)^*\otimes\det Q.
\tag{3}
$$

On any Schubert projective line in $G$,

$$
Q\cong\mathcal O^{n-1}\oplus\mathcal O(1).
$$

The determinant of (3) is a section of $\mathcal O(d)$, where

$$
d=\binom{n-1}{p}-\binom{n-1}{p-1}
=\frac{eq}{n}>0.
\tag{4}
$$

Such a section either vanishes identically or has a zero. Therefore the bad-plane locus

$$
Z_\gamma=\{L\in G:\ker\phi_L\ne0\}
\tag{5}
$$

meets every Schubert line, for every coefficient $\gamma$. In particular it is nonempty. For each fixed line $x\subset R$, choose any three-plane containing $x$ and vary the two-planes between them; this is a Schubert line. Thus some bad two-plane contains $x$.

Combined with (2), this proves that every coefficient with the degree-one lower gap has a nonboundary two-factor cycle. Moreover, each prescribed line is a factor of some such cycle. No coefficient can be injective in degree $q-2$ on every two-plane quotient.

## Exact parity alternative

If $e$ is odd, every alternating matrix (1) is singular, so $Z_\gamma=G$ for every coefficient. The precise parity condition is

$$
\boxed{
e\text{ is odd}
\quad\Longleftrightarrow\quad
\text{the binary expansion of }q-1\text{ has no adjacent ones}.
}
\tag{6}
$$

For completeness, the factorization $(1+t)^n=\prod_{j:n_j=1}(1+t^{2^j})$ over $\mathbb F_2$ shows that $\binom np$ is odd exactly when adding $p$ to $n-p$ has no binary carry. Here, writing $r=q-1$, these summands are $r-1$ and $2r$. The lower bits changed when replacing $r$ by $r-1$ lie strictly below the least nonzero bit of $2r$. Thus $r-1$ and $2r$ have no common nonzero bit exactly when $r$ and $2r$ do, which is precisely the condition in (6). This extends the previously recorded subfamily $q=2^t+1$.

If $e$ is even, the alternating form has a Pfaffian section in the line bundle

$$
\mathcal P=(\det\Lambda^pQ)^{-1}\otimes(\det Q)^{e/2}.
$$

Its degree on a Schubert line is

$$
\frac e2-\binom{n-1}{p-1}=\frac{eq}{2n}=\frac d2>0.
\tag{7}
$$

Either the Pfaffian vanishes identically, or its zero locus is a nonempty effective divisor in $G$. At every such zero the kernel has dimension at least two, since an alternating matrix of even size has even corank. No assertion that the Pfaffian is nonzero for generic $\gamma$ is needed.

## A large locus with a unique factor plane

Now let $q\ge7$ and choose $\gamma$ in the intersection of the balanced open and the three-plane open. The latter says that no nonzero degree-$q$ cycle is divisible by a three-volume. Consequently every nonzero cycle in (2) has literal linear-annihilator space exactly $L$.

The plane is also unique after passage to cohomology. Suppose two such representatives give the same nonzero projective class. After scaling, write

$$
h'=h+c\gamma,
\qquad h\in\det L\,\Lambda^{q-2}R,
\quad h'\in\det L'\,\Lambda^{q-2}R.
$$

Choose independent $x\in L$ and $y\in L'$. Multiplication by $xy$ gives $c\gamma xy=0$. The balanced degree-two lower gap forces $c=0$. If $L\ne L'$, the common nonzero representative would then have at least three independent linear factors, contradicting the three-plane exclusion. Thus both the representative, up to scaling, and its factor plane are unique.

Consider the projective incidence of nonzero kernels of (1) over $G$. It maps injectively to $\mathbb P(A)$ by (2). Let $\mathcal T_\gamma$ denote its image, the locus of classes with a two-factor representative. Since

$$
\dim G=2(m-2)=6q-8,
$$

the parity alternatives give the same lower bound:

* For odd $e$, every fiber over $G$ is nonempty, so the incidence dimension is at least $6q-8$.
* For even $e$, the bad locus has dimension at least $\dim G-1$, and each projective kernel fiber has dimension at least one. Its incidence dimension is again at least $6q-8$.

The injective map preserves dimension. Therefore

$$
\boxed{\dim\mathcal T_\gamma\ge6q-8\qquad(q\ge7).}
\tag{8}
$$

The nonzero representative associated with each point of this locus has exactly two independent linear factors. This proves that the three-factor exclusion is sharp, even on the same full coefficient open. In particular, extending that exclusion to every two-factor cycle is impossible.

These cycles belong to the permitted balanced cohomology, and need not solve the actual multiplier relations of the [three-term principal chain](five-variable-chain-criterion.md). The chain problem still requires those relations. The result supplies a geometric boundary for cycle exclusions, while leaving both the principal-chain condition and RC unresolved.
