# A seven-class septic endpoint suffices for dimension 24

Date: 2026-10-06. Exact specialization of accepted upstream conditional theorems; no old rank certificate was rerun. No endpoint bound is supplied by this note itself.

## Sufficient target

Let $h_8(n)$ denote generic degree-eight cohomology for seven-forms on $n$ variables. The accepted stronger cone theorem applies at
\[
q=7,\qquad p=8,\qquad N_{\rm base}=23,
\]
and gives
\[
\boxed{h_8(24)\le\max(0,h_8(23)-7).}
\]
Consequently $h_8(23)\le7$ suffices for GCW, hence RC, at dimension 24. The weaker bound six also applies but is unnecessary.

## Verification of every input

Use the accepted [top-domain rank-$q$ source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md), recorded in RESULTS71, with its [passing source-bound review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md). Its variables specialize to
\[
t=q-1=6,\qquad r=p-1=7,\qquad m=\lfloor r/q\rfloor=1.
\]

* Its dimension condition is $23\ge8+7+1=16$.
* Its numerical boundary condition is $q\ge m+3$, namely $7\ge4$; equivalently $p=8\le q(q-2)=35$.
* Global $H_B^7=0$ holds on a nonempty full coefficient open by accepted septic GCW23. The same lower gap also follows from the GCW22 input and a one-variable quotient cone.
* A generic line quotient of a generic $B$ on 23 variables is a generic seven-form on 22 variables. Accepted GCW22 gives $H_{B\bmod v}^7=0$ on a nonempty open set of quotient lines. This hypothesis requires only a nonempty open, not every line.
* The boundary-resolution condition concerns only degree $r-q=0$. Thus it is exactly $H_{B\bmod v}^0=0$, equivalently $B\bmod v\ne0$, on an open whose complement has codimension at least $m+3=4$. A generic $B$ has no linear factor, so every line quotient is nonzero and one may take the entire $\mathbb P^{22}$.

For the last assertion, at a fixed line $v$, the condition $B\bmod v=0$ is $B\in v\Lambda^6(V/\mathbb Cv)$, of dimension $\binom{22}{6}=74613$. Since $\dim\Lambda^7V=\binom{23}{7}=245157$, its codimension is $\binom{22}{7}=170544$. Allowing all 22 projective parameters for the line leaves codimension at least
\[
170544-22=170522>0.
\]
The line incidence is projective, so its complement is a nonempty coefficient open.

In the older first-critical interface, the boundary source degree is indeed $a=p-q-1=0$ and its starting dimension is $d_0=2p-q-1=8$. The bad degree-zero locus there is only the zero form, of codimension $\delta_0=\binom87=8$. Its exact 14-step shadow propagation gives $\binom{22}{7}=170544$, which far exceeds both the weaker cutoff $m+2=3$ and the stronger cutoff four. The direct factor argument above avoids needing any propagation estimate.

All these opens intersect in the full irreducible seven-form coefficient space on 23 variables. On their intersection, every nonzero class of $H_B^8$ has actual degree-six coefficient evaluation rank at least seven. The cone sequence for $F=B+za_6$ then gives the displayed seven-class decrease, retaining incoming boundaries.

The old lower gap through degree seven persists in the cone. If the degree-eight endpoint is removed, duality on 24 variables removes degrees at least 16. The remaining support is exactly within the required integer window $[9,15]$.

## Translation to a middle-matrix certificate

The degree-eight middle pairing has dimension
\[
\binom{23}{8}=490314.
\]
Suppose one legal seven-form coefficient produces a nonzero minor of size $490314-s$ in its actual middle matrix, where $s$ is the number of omitted vertices for a principal minor. Then generic middle rank is at least $490314-s$.

Independently, generic incoming multiplication $B:\Lambda^1V\to\Lambda^8V$ has rank 23 by the accepted lower-gap theorem. The minor-open and incoming-rank-open intersect; the certificate itself need not lie in the latter open. Therefore
\[
h_8(23)=490314-r_8-r_1\le s-23.
\]
It follows that
\[
\boxed{s\le30\quad\Longrightarrow\quad h_8(23)\le7
\quad\Longrightarrow\quad\mathrm{GCW}_{24,7}.}
\]
Thus omitted counts 29 or fewer certainly suffice, and 30 also suffices by the stronger accepted theorem. A determinant certificate must prove nonvanishing for the actual shared exterior coefficients; a merely structural matching or deficient modular rank is not such a certificate.

The rank-seven bound is the strongest accepted higher-layer bound identified for this exact first-step pair. The separate rank-$q+1$ theorem concerns the degree-$q$ first boundary and cannot be applied to $p=8$ without a new proof. The Grassmannian first step only gives $q-1=6$ here.
