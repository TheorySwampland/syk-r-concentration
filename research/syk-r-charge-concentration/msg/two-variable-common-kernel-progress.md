# Actual common kernel and odd-action obstruction

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). Status: analytic contributor result. The parent requested common-kernel criteria for all actual primary and odd coefficient actions, then requested universal obstructions to the odd-action-only subroute, including weighted blocks. The parent contributed the direct factorization argument for inclusion of the two common kernels and independently obtained the cubic restriction and parity arguments. This contributor derived the chain-product characterization, the weighted restriction criterion, and the explicit weighted positive example below. No differential matrix, numerical rank, determinant trial, certificate replay, or new child agent was used.

The complete [two-variable criterion](two-variable-auxiliary-induction-criterion.md), SHA-256 `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb`, and its complete [even-auxiliary review](even-auxiliary-induction-review.md), SHA-256 `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1`, were read and their hashes checked. Their exact cone criterion and Frobenius duality are accepted premises. This note does not repeat the archived bottom-stack construction or assert a general induction.

## Product criterion

Fix the actual graded algebra and multiplier

\[
M=\mathbf C[t]/(t^r)\otimes\Lambda X,\qquad |t|=2,
\qquad \dim X=s=2k,
\]

\[
q=2h+3,\quad 1\le r\le h+1,\qquad
\delta=\sum_{j<r}t^j A_{q-2j}.
\]

Write

\[
\ell=k-h+r-2,\qquad \nu=s+2r-2=2\ell+q-1,
\]

and assume the old good condition $\operatorname{supp}U\subseteq[\ell,\ell+q-1]$, where $U=H(M,\mu_\delta)$. Let

\[
Z^p=\ker(\mu_\delta:M^p\to M^{p+q}),\qquad
D^p=\delta M^{p-q},\qquad U^p=Z^p/D^p.
\tag{1}
\]

Negative homogeneous spaces are zero. In particular, no incoming image is omitted when $\ell\ge q$.

Let $\lambda$ extract $t^{r-1}\operatorname{vol}_X$. For all actual even coefficients $B\in M^{q-1}$, the common primary kernel is

\[
\boxed{
\mathcal K_B
=\bigcap_{B\in M^{q-1}}\ker(\mu_B:U^\ell\to U^{\ell+q-1})
=\frac{\{a\in Z^\ell:aZ^\ell=0\text{ in }M\}}{D^\ell}.
}
\tag{2}
\]

Indeed, Frobenius duality on $U$ tests $[Ba]=0$ against every $b\in Z^\ell$. Allowing every $B$ then gives $\lambda(Bab)=0$ for every element of $M^{q-1}$. The perfect pairing $M^{q-1}\times M^{2\ell}\to\mathbf C$ makes this equivalent to the literal identity $ab=0$.

For all actual odd coefficients $E\in M^{q-2}$, the corresponding common kernel is

\[
\boxed{
\mathcal K_E
=\bigcap_{E\in M^{q-2}}\ker(\mu_E:U^\ell\to U^{\ell+q-2})
=\frac{\{a\in Z^\ell:aZ^{\ell+1}=0\text{ in }M\}}{D^\ell}.
}
\tag{3}
\]

Here the target pairs with $U^{\ell+1}$, and $M^{q-2}$ pairs perfectly with $M^{2\ell+1}$. The sign caused by moving the odd $E$ does not affect vanishing.

These are actual chain-product tests. Replacing a cycle by a boundary does not alter its product with any cycle: if $b\in Z$, then $(\delta c)b=0$. Consequently the bilinear product of cycle representatives defines a canonical map to $M$, not just to $U$. A product that is merely a boundary need not satisfy (2) or (3); it must be zero in $M$. This distinction is essential in large bottom degree.

Every monomial of $M^{q-1}$ has positive exterior degree, since

\[
q-1-2j\ge q+1-2r\ge2\qquad(j<r).
\]

Removing one exterior generator therefore gives

\[
M^{q-1}=X\cdot M^{q-2}.
\tag{4}
\]

The potentially exceptional pure power $t^{(q-1)/2}=t^{h+1}$ is zero in every allowed $R_r$. It follows directly on cohomology that

\[
\boxed{\mathcal K_E\subseteq\mathcal K_B,
\qquad \mathcal K_B\cap\mathcal K_E=\mathcal K_E.}
\tag{5}
\]

There is also a chain-level check: $XZ^\ell\subseteq Z^{\ell+1}$, while $2\ell=s+2r-q-1\le s-2$. Thus a product $ab\in M^{2\ell}$ annihilated by every exterior generator must be zero; the exterior socle begins at degree $s$.

For a fixed class $[a]\in U^\ell$, there are also exact evaluation-rank formulas. The dual of the parameter-evaluation map $B\mapsto[Ba]$ is, up to a harmless overall sign, the chain-product map $[b]\mapsto ab$. The same statement holds for $E\mapsto[Ea]$ with the next cohomological degree. Consequently

\[
\boxed{
\begin{aligned}
\rho(a)
&:=\operatorname{rank}\bigl(M^{q-1}\longrightarrow U^{\ell+q-1},\ B\longmapsto[Ba]\bigr)
=\dim(aZ^\ell),\\
\varepsilon(a)
&:=\operatorname{rank}\bigl(M^{q-2}\longrightarrow U^{\ell+q-2},\ E\longmapsto[Ea]\bigr)
=\dim(aZ^{\ell+1}).
\end{aligned}}
\tag{5a}
\]

These dimensions are independent of the chosen cycle representative. They are ranks of actual coefficient evaluation, with every $t$ coefficient present; no independent-matrix approximation is involved. In particular, $\rho(a)=0$ and $\varepsilon(a)=0$ are exactly the membership conditions in (2) and (3). If $\ell$ is odd and $[a]\ne0$, the identity $a^2=0$ also gives $\rho(a)\le\dim U^\ell-1$.

Equations (2)--(5a) characterize the universal common kernels and the individual evaluation ranks. They do not themselves say that one or two coefficient choices have injective joint action. The question whether the final space in (3) vanishes in further parameter ranges is separate from the assertions proved here.

## Dimension boundary

The odd-action target satisfies

\[
\dim U^{\ell+q-2}=\dim U^{\ell+1}.
\]

The accepted review verifies the symmetric unimodal good-block index profile for positive even auxiliary dimension. Hence this target dimension is at least $\dim U^\ell$; a raw dimension shortfall does not exclude odd-action injectivity. Nor is this map a square alternating pairing on $U^\ell$: its dual source is the next cohomological degree. The obstruction below instead comes from an actual linear factor and a critical pairing on a restricted complex.

## Restriction criterion

Let $0\ne x\in X$, choose a complement $Y$, and write

\[
M=N\otimes\Lambda(x),\qquad
N=R_r\otimes\Lambda Y,\qquad
\delta=\sigma+xP,
\]

where $\sigma$ is the quotient of $\delta$ by $x=0$ and $P$ has degree $q-1$. Put $V=H(N,\mu_\sigma)$. The ordinary cone exact sequence is

\[
0\longrightarrow
\operatorname{coker}(P:V^{p-q}\to V^{p-1})
\longrightarrow U^p
\longrightarrow
\ker(P:V^p\to V^{p+q-1})
\longrightarrow0.
\tag{6}
\]

The left injection is represented by multiplication by $x$.

For $p<\ell$, old lower vanishing makes the left cokernel zero. Induction from negative degrees gives $V^d=0$ for $d\le\ell-2$: each such $V^d$ is the image of $P$ from $V^{d-q+1}$. At $p=\ell$, the left term of (6) is consequently $V^{\ell-1}$, and its injected image is killed by $x$.

If $\mu_x:U^\ell\to U^{\ell+1}$ is injective, this forces $V^{\ell-1}=0$. The Frobenius top of $N$ is $\nu-1=2\ell+q-2$, so duality gives the restricted support $[\ell,\ell+q-2]$. Conversely, that support makes the projection $U^\ell\to V^\ell$ an isomorphism, and multiplication by $x$ identifies this space with the injected $xV^\ell$ in $U^{\ell+1}$. Thus

\[
\boxed{
\mu_x:U^\ell\hookrightarrow U^{\ell+1}
\quad\Longleftrightarrow\quad
\operatorname{supp}H(R_r\otimes\Lambda(X/\langle x\rangle),\delta|_{x=0})
\subseteq[\ell,\ell+q-2].
}
\tag{7}
\]

All quotients and incoming maps in (6) are retained. In particular, this does not assume that the restricted critical chain map has no incoming image.

If an allowed odd coefficient has an actual exterior linear factor, $E=xQ$ with $Q\in M^{q-3}$ even, injectivity of $\mu_E$ requires injectivity of $\mu_x$. Hence (7) is a necessary restriction condition for every such $E$, including polynomial $Q$ with several powers of $t$. More generally, a principal factor $t^d$ requires that $\ker(t^d:U^\ell\to U^{\ell+2d})$ be zero; this elementary condition is not asserted to be sufficient.

## Universal cubic obstruction

For $q=3$, the allowed block has $r=1$ and every $E\in M^{q-2}$ is a linear form. Let the old even auxiliary dimension be

\[
s=2n+2,\qquad \ell=n.
\]

An injective $E\ne0$ would, by (7), produce a cubic on a hyperplane of dimension $N=2n+1$ with cohomology supported in $[n,n+1]$.

Set $p=n-1$. Its critical multiplication map is self-dual, with pairing

\[
\Lambda^pY\times\Lambda^pY\longrightarrow\mathbf C,
\qquad (a,b)\longmapsto[\operatorname{vol}_Y](a\sigma b),
\]

because $2p+3=N$. Its symmetry is $(-1)^p$. The incoming space $I=\sigma\Lambda^{p-3}Y$ lies in its radical. Exactness through degree $p$ would make the quotient pairing on $\Lambda^pY/I$ nondegenerate. Using all lower incoming ranks, its required dimension is

\[
\tau_n=\sum_{j\ge0}(-1)^j
\binom{2n+1}{n-1-3j}.
\tag{8}
\]

This dimension is odd for every $n\ge1$. Over $\mathbf F_2$,

\[
\tau_n=[z^{n-1}]\frac{(1+z)^{2n+1}}{1+z^3}
=[z^{n-1}]\frac{(1+z)^{2n}}{1+z+z^2}.
\]

Since $1+z+z^2=(1+z)^2+z$, formal geometric expansion gives

\[
\tau_n\equiv
\sum_{j=0}^{n-1}\binom{2n-2j-2}{n-j-1}
=\sum_{k=0}^{n-1}\binom{2k}{k}
\equiv1\pmod2.
\tag{9}
\]

Every summand except $k=0$ is even. Independently, the same parity follows by writing $H(n)=[z^{n-1}](1+z)^{2n}/(1+z+z^2)$ over $\mathbf F_2$: the identity $1/(1+z+z^2)=(1+z+z^2)/(1+z^2+z^4)$ gives $H(2b)=H(b)$ and $H(2b+1)=H(b+1)$, reducing to $H(1)=1$.

When $n$ is even, $p$ is odd. The required critical quotient is therefore alternating of odd dimension, which is impossible. Combining this with (7) proves

\[
\boxed{
q=3,\quad s\equiv2\pmod4,\quad s\ge6:
\text{every }E\in X\text{ fails to act injectively on the old bottom,}
}
\tag{10}
\]

for every good old cubic tuple. This is a universal parameter obstruction to the odd-action-only subroute, even when the old good tuple may vary. It is stronger than the archived failure for one cubic on six variables. It does not constrain the unrestricted two-primary-action stack or its secondary correction.

## Weighted linear-factor obstruction

Take any longest block

\[
r\ge1,\qquad q=2r+1,\qquad s=6,\qquad\ell=2.
\tag{11}
\]

For every good old tuple and every $0\ne x\in X$, the restricted algebra $R_r\otimes\Lambda(X/\langle x\rangle)$ has Frobenius top $2r+3$. The support required by (7) would be $[2,q]$ and would in particular require its degree-one cohomology to vanish. But its critical degree-one pairing is alternating on the five-dimensional space

\[
(R_r\otimes\Lambda(X/\langle x\rangle))^1=X/\langle x\rangle.
\]

There is no incoming map in degree one. An odd-dimensional alternating pairing cannot be injective. Therefore

\[
\boxed{
\text{at (11), every }\mu_x:U^2\to U^3\text{ has a kernel, and every }E=xQ\text{ fails.}
}
\tag{12}
\]

This applies to weighted $r>1$ as well as to the cubic case. It does not say that every weighted polynomial $E$ fails.

## Weighted positive example

For each $r\ge2$ at the same parameters (11), decompose $X=A\oplus B$ into three-dimensional spaces with bases $a_1,a_2,a_3$ and $b_1,b_2,b_3$. Put

\[
\sigma=a_1a_2a_3+b_1b_2b_3,
\qquad \delta=t^{r-1}\sigma.
\tag{13}
\]

Multiplication by $\delta$ is nonzero on degree zero and injective on degree one: the two summands of $\sigma v$ for $v\in A\oplus B$ have distinct exterior bidegrees. Consequently $U^0=U^1=0$, and Frobenius duality gives the good support $[2,q+1]$. Direct exterior multiplication, with no incoming boundary in degree two, gives

\[
U^2=(A\otimes B)\oplus\mathbf C t.
\tag{14}
\]

Choose the actual allowed odd coefficient

\[
v=a_1+b_1,\qquad \eta=a_2a_3b_2,
\qquad E=t^{r-2}\eta+t^{r-1}v.
\tag{15}
\]

Both terms have weighted degree $q-2$. The target is degree $q$, where every element is closed and the actual incoming image is the line $\mathbf C t^{r-1}\sigma$. For $c\in\mathbf C$ and $\omega\in A\otimes B$,

\[
E(ct+\omega)
=t^{r-2}\eta\omega+t^{r-1}(c\eta+v\omega).
\tag{16}
\]

Thus a zero cohomology class requires

\[
\eta\omega=0,\qquad c\eta+v\omega=\lambda\sigma
\tag{17}
\]

for some scalar $\lambda$. The second equation forces $c=0$: every monomial in $v\omega$ and $\sigma$ belongs to the exterior ideal $(a_1,b_1)$, whereas $\eta$ does not. Wedging the resulting equality $v\omega=\lambda\sigma$ with $v$ forces $\lambda=0$, since $v\sigma\ne0$.

The two bidegree components of $v\omega=0$ now give $a_1\omega=b_1\omega=0$. On $A\otimes B$ this means $\omega$ is a scalar multiple of $a_1b_1$. Finally $\eta a_1b_1\ne0$, so the first equation of (17) forces $\omega=0$. Therefore

\[
\boxed{\mu_E:U^2\hookrightarrow U^q\text{ is injective for the explicit coefficient (15).}}
\tag{18}
\]

This proof retains the incoming line in the target; it does not prove only chain-level nonvanishing. The exact two-variable criterion with primary coefficients zero now advances this individual block from $s=6$ to $s=8$, with support $[3,q+2]$.

The highest-power specialization $t^{r-1}v$ alone kills the nonzero bottom class $t$. The mixed coefficient in (15) removes that defect and, by (12), cannot have an exterior linear factor. This gives an explicit weighted distinction between the linear-factor obstruction and the full odd coefficient space.

The displayed old tuple is a witness for this one longest block. Its shorter truncations are not asserted to lie in the full old good locus. The accepted common-coefficient open argument explains how an individual block witness can be used when that locus is separately known to be nonempty; no simultaneous block closure or unbounded induction is proved here.

## Scope

The new results are the exact chain-product common-kernel formulas, their inclusion, the restriction criterion with all incoming quotients, the universal cubic odd-action-only obstruction at $s\equiv2\pmod4$, the weighted six-variable linear-factor obstruction, and the explicit weighted odd-action witness. None is a general obstruction to two primary choices and their secondary coupling. A separate argument would be needed to prove universal vanishing of (3), to select finitely many coefficients uniformly, or to close every auxiliary block.
