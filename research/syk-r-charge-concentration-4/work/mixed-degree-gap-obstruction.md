# A mixed-degree gap obstruction to the volume construction

Date: 2026-11-15. Status: the complete-transfer support bound, exact index deficit, and uniform family exclusions below have complete derivations, pending independent review. They assume existence of a concentrated body in the stated predecessor dimension. Under that hypothesis, semicontinuity extends the resulting lower bound to every body coefficient in the structured family. They exclude a proposed induction architecture and do not refute generic RC.

The [entry](../ENTRY.md) was reread in full. Inputs are the complete [body transfer](odd-volume-interior-relation.md), the finite index recurrence in [central-component-obstruction.md](central-component-obstruction.md), and exterior dimensions. No finite physical instance, numerical rank, or independently positioned replacement matrix is used.

## Full family above a mixed-degree gap

Let

$$
q=2h+1\ge7,\qquad p\ge q+1,\qquad
V=L\oplus W,\quad\dim L=q,\quad\dim W=2p+1,
$$

and let $c\in\Lambda^qW$ have cohomology supported in $[p-h,p+h+1]$. Fix an integer $d$ with $2\le d\le h+1$. Retain every mixed coefficient of $L$-degree at least $d$:

$$
\boxed{C=c+\sum_{j=d}^{q-1}C_j+f\nu,
\qquad C_j\in\Lambda^jL\otimes\Lambda^{q-j}W.}
\tag{1}
$$

All tensors in (1) and the scalar $f$ are arbitrary. In particular the theorem includes adding $C_{h-1}$ to the former central-component family, together with all still higher mixed components.

Contract the body complex to $H_c$ as in the complete transfer. Every nonzero transferred mixed term is a product of actual perturbations and body contractions. Body contractions preserve $L$-degree, and every perturbation increases it by at least $d$. Consequently the transferred differential has no component of $L$-degree increment between one and $d-1$, including at every higher transfer order. The volume term has increment $q$ and kills every source of positive $L$-degree.

Consider the full source layer

$$
S_{h-1}=\Lambda^{h-1}L\otimes H_c^{p-h+1}
$$

in total physical degree $p$. Its image lies entirely in target $L$-degrees

$$
t\ge h-1+d.
\tag{2}
$$

This statement retains all higher transfer terms. It does not require them to vanish individually, and it remains valid when some of them repair other source layers.

There is no incoming transferred degree-$p-q$ source: the smallest total degree of $\Lambda L\otimes H_c$ is $p-h>p-q$. Therefore every kernel vector of the full differential restricted to $S_{h-1}$ gives an actual nonboundary class in $H_C^p$.

## Exact index deficit

Use the dimension sequence

$$
b_j(p)=\sum_{k\in\mathbb Z}(-1)^k
\binom{2p+1}{p-j+kq},\qquad0\le j<h.
$$

Body concentration gives

$$
\dim H_c^{p-j}=\dim H_c^{p+1+j}=b_j(p).
$$

These are nonzero-index degrees. The possibly undetermined two endpoint dimensions of the odd body are not used below.

Set

$$
\alpha=\binom q{h-1},\qquad s=h+2-d.
$$

The source has dimension $\alpha b_{h-1}$. Reindexing the permitted target rows by $k=q-t$, condition (2) gives $0\le k\le s$. Their total dimension is

$$
(q+1)b_0(p)+\sum_{j=1}^{s-1}\binom q{j+1}b_j(p).
$$

The restriction $d\ge2$ ensures $s\le h$, so all these body degrees have the known nonzero-index dimensions. The case $d=h+1$ has an empty sum. Rank cannot exceed the entire allowed target dimension, hence

$$
\boxed{h_C^p\ge\max\{0,\Delta_{q,d}(p)\},}
\tag{3}
$$

where

$$
\Delta_{q,d}(p)=\alpha b_{h-1}(p)
-(q+1)b_0(p)
-\sum_{j=1}^{h+1-d}\binom q{j+1}b_j(p).
\tag{4}
$$

The ambient dimension is $N=2p+q+1$, which is even. Degree $p$ is the first integer below the closed concentration window, since $2p-N=-q-1$. Its residue has nonzero index. Thus a positive value of (4) violates the displayed RC profile for every coefficient in (1), with the indicated body hypothesis.

The fixed source layer alone supplies this lower bound. Additional source layers can add images to the same target, but cannot remove a literal kernel of the restriction; incoming boundaries have already been ruled out.

## A uniform positivity criterion

Let $\theta=\pi/q$ and

$$
S_{q,d}=\sum_{k=0}^{h+2-d}\binom qk.
$$

The accepted exact recurrence has eigenvalues $\lambda_j=2+2\cos((2j+1)\pi/q)$ and gives

$$
b_j(p)=\frac4q\sum_{k=0}^{h-1}
\cos(\theta_k/2)\cos((j+\tfrac12)\theta_k)\lambda_k^p,
\quad\theta_k=\frac{(2k+1)\pi}{q}.
\tag{5}
$$

In particular the dominant coefficient of (4), after removing $4\lambda_0^p/q$, is

$$
G=\cos(\theta/2)\left[
\alpha\sin\theta-(q+1)\cos(\theta/2)
-\sum_{j=1}^{s-1}\binom q{j+1}\cos((j+\tfrac12)\theta)
\right].
$$

For $q\ge7$, concavity of sine on $[0,\pi/6]$ gives $\sin(\pi/q)>3/q$. Every target cosine is at most one. Therefore

$$
\boxed{\frac{3\alpha}{q}>S_{q,d}
\quad\Longrightarrow\quad
\Delta_{q,d}(p)>0\text{ for all sufficiently large }p.}
\tag{6}
$$

There is also an explicit sufficient dimension threshold. Put $\delta=3\alpha/q-S_{q,d}>0$. Then $G\ge\delta/2$, whereas the total absolute coefficient of the other $h-1$ spectral terms is at most $(h-1)(\alpha+S_{q,d})$. The same elementary sine bounds as in the index recurrence give

$$
\frac{\lambda_1}{\lambda_0}\le e^{-8/q^2}.
$$

Thus it is sufficient that

$$
\boxed{p\ge q+1,\qquad
p>\frac{q^2}{8}\log\!\left(
\frac{2(h-1)(\alpha+S_{q,d})}{\delta}
\right).}
\tag{7}
$$

Equations (6) and (7) are symbolic family bounds, not finite rank checks.

## Adjacent and upper-half consequence

Criterion (6) excludes every family with all mixed degrees at least $h$ when $h\ge5$, equivalently odd $q\ge11$. Here $S_{q,h}=1+q+\binom q2$. At the base of the symbolic induction, $h=5$ gives $3\alpha/q=90>67=S_{q,h}$. Under $h\mapsto h+1$, one has

$$
\frac{\alpha_{h+1}}{\alpha_h}
=\frac{(2h+3)(2h+2)}{h(h+3)}>3,
$$

while $qS_{q,h}=(q^3+q^2+2q)/2$ increases by a factor at most $((q+2)/q)^3<2$ for $q\ge11$. The strict inequality therefore propagates.

More strongly, every family with all mixed degrees at least $h-1$ is excluded when $h\ge7$, equivalently odd $q\ge15$. Now

$$
S_{q,h-1}=1+q+\binom q2+\binom q3
=\frac{q^3+5q+6}{6}.
$$

At $h=7$, $3\alpha/q=1001>576=S_{q,h-1}$. The same numerator growth exceeds three, whereas $qS_{q,h-1}=(q^4+5q^2+6q)/6$ increases by a factor at most $((q+2)/q)^4<2$ for $q\ge15$. This proves the inequality for the whole range. The induction bases concern exact binomial inequalities and involve no exterior-multiplication rank calculation.

Thus adding the neighboring component $C_{h-1}$, even together with all higher components, does not supply a general induction witness. Its new coupling increases the target available to the old $r=h-1$ source, but that entire target still has insufficient dimension in the stated range.

## A growing gap exclusion

The same mechanism reaches much farther below the middle. Since the maximum binomial coefficient in row $q$ is $\binom qh$ and

$$
\frac{\binom q{h-1}}{\binom qh}=\frac h{h+2}\ge\frac12,
$$

one has

$$
\alpha\ge\frac{2^{q-1}}{q+1}.
\tag{8}
$$

Put $a=d-3/2>0$. The upper summation index in $S_{q,d}$ is $q/2-a$. A direct binomial tail estimate gives

$$
S_{q,d}\le2^q\exp\!\left(-\frac{2a^2}{q}\right).
\tag{9}
$$

For completeness, if $X$ is binomial with parameters $(q,1/2)$, then
$\mathbb E e^{-t(X-q/2)}=\cosh(t/2)^q\le e^{qt^2/8}$. The inequality follows from $\log\cosh u\le u^2/2$, whose derivative bound is $\tanh u\le u$. Markov's inequality and the choice $t=4a/q$ prove (9).

Combining (8) and (9) supplies the uniform sufficient gap condition

$$
\boxed{d>\frac32+
\sqrt{\frac q2\log\!\left(\frac{2q(q+1)}3\right)},
\qquad2\le d\le h+1.}
\tag{10}
$$

Whenever (10) holds, (6) and the explicit threshold (7) apply. In particular a family that omits every mixed degree below a gap of this order, approximately $\sqrt{q\log q}$, cannot provide a concentrated-body induction witness for every large odd $q$ and every sufficiently large ambient dimension. The statement is about the complete family above that gap; it is not based on discarding higher corrections or checking a selected sparse tensor.

## Extension to every body coefficient

Suppose at least one coefficient in $\Lambda^qW$ has the closed-window concentration assumed above. Upper semicontinuity in the finite collection of degrees then gives a nonempty Zariski-open dense body locus with that concentration. On this locus, (3) holds for every independent choice of all the higher components in (1), with the same integer $\max(0,\Delta_{q,d}(p))$.

The locus where $h_C^p$ is at least this integer is closed in the entire affine structured family (1). Indeed $h_C^p=\binom Np-\operatorname{rank}d_C^p-\operatorname{rank}d_C^{p-q}$, and both matrix ranks are lower semicontinuous. The closed locus contains the dense product of the concentrated body open with the whole higher-coefficient space, and hence contains the whole family.

Consequently

$$
\boxed{\begin{gathered}
\text{existence of a closed-window concentrated body in dimension }2p+1\\
\Longrightarrow\quad
h_C^p\ge\max(0,\Delta_{q,d}(p))
\text{ for every coefficient in the full family (1).}
\end{gathered}}
\tag{11}
$$

This includes nongeneric and nonconcentrated choices of $c$. At a possible first generic failure, the predecessor existence hypothesis is already available. A special body coefficient therefore cannot rescue the gapped construction in that induction setting.

## Scope of the obstruction

The earlier central-component theorem had an unconditional direct-summand index argument. The adjacent components destroy that direct-summand decomposition. The present stronger family exclusion uses predecessor concentration to locate the bottom source and remove all incoming boundaries, then applies (11) to the whole structured family. Existence of a concentrated predecessor remains a hypothesis; it is not proved here for every dimension.

A viable volume induction must therefore use sufficiently low mixed degrees, or a different body architecture. Including those degrees can enlarge the accessible target and invalidate this dimension obstruction; no injection result for the remaining lower-degree families is inferred.
