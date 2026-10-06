# Two-variable common-kernel review

Date: 2026-10-06. Reviewer: Lacia (`conormal_pencil_review`), initially uninvolved in the source's construction. Verdict: **PASS for the complete frozen source, without correction.**

The exact common-kernel and evaluation-rank formulas use literal products of cycle representatives and retain all incoming quotients. The hyperplane restriction criterion is an equivalence. Its critical-pairing consequences prove the universal cubic odd-action obstruction and the weighted six-variable linear-factor obstruction at precisely the stated parameters. The mixed weighted coefficient gives an actual injective odd action for every $r\ge2$, including the target's incoming line, and therefore advances that individual block by two auxiliary variables.

These conclusions do not prove a simultaneous all-block induction, universal vanishing of the common odd kernel, or RC. In particular, the linear-factor obstruction does not apply to every weighted odd coefficient; the explicit mixed witness proves this distinction.

## Complete source binding

The following three complete files were read in full, and their SHA-256 values were checked against the requested bindings before review. Paths are relative to the research unit.

| Source or dependency | SHA-256 |
| --- | --- |
| [Complete common-kernel source](two-variable-common-kernel-progress.md) | `a7a94314d08960a19d7ab8ea8302f8718f2b565167f6180614658251209ac345` |
| [Complete two-variable criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| [Complete even-auxiliary review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |

The accepted dependency supplies weighted Frobenius duality, the exact two-variable bottom criterion with all incoming boundaries, and the common-coefficient openness argument. Its complete review also supplies the symmetric unimodal good-block index profile in positive even auxiliary dimension. Those statements are used within their reviewed scopes; none supplies the missing nonemptiness of every mixed-action open.

This reviewer independently checked the complete new source. Two initially uninvolved delegated reviewers also read it and both complete dependencies: `restriction_parity_check` checked the restriction criterion, both cubic parity proofs, and the weighted obstruction; `chain_product_witness_check` checked the actual product/rank formulas and the weighted positive witness. Both returned PASS without correction. The source's author, parent, and other contributors are not counted as uninvolved reviewers.

No differential matrix, numerical rank, determinant trial, arithmetic experiment, or certificate replay was performed. The Markdown style skill was applied to this report. Only this review was written; no frozen source, aggregate, immutable input, or earlier review was changed, and no commit was made.

## Actual product and evaluation

Let $M=\mathbf C[t]/(t^r)\otimes\Lambda X$, with $|t|=2$, $\dim X=s=2k$, and the source's actual odd multiplier $\delta$ of degree $q=2h+3$. Its top degree is

$$
\nu=s+2r-2=2\ell+q-1.
$$

The coefficient of $t^{r-1}\operatorname{vol}_X$ gives the perfect chain pairing and the accepted nondegenerate cohomology pairing. Throughout, $Z^p=\ker\mu_\delta$ and $D^p=\delta M^{p-q}$, with $U^p=Z^p/D^p$.

If $b$ is any cycle, then

$$
(\delta c)b=\pm c(\delta b)=0
$$

literally in $M$. Consequently products of two cycles are unchanged on replacing either representative by a boundary. This proves that the chain-product maps used in the source descend from the indicated cohomology factors to $M$ itself. It also proves directly that the numerator spaces in formulas (2) and (3) contain $D^\ell$, including when $\ell\ge q$.

For a fixed $[a]\in U^\ell$, the target of an even coefficient $B\in M^{q-1}$ pairs perfectly with $U^\ell$. Thus $[Ba]=0$ for every $B$ if and only if $\lambda(Bab)=0$ for every $B$ and every $b\in Z^\ell$. The chain pairing

$$
M^{q-1}\times M^{2\ell}\longrightarrow\mathbf C
$$

is perfect, so the condition is exactly $aZ^\ell=0$ in $M$. Likewise the odd-action target $U^{\ell+q-2}$ pairs with $U^{\ell+1}$, and the complementary chain pairing is

$$
M^{q-2}\times M^{2\ell+1}\longrightarrow\mathbf C.
$$

This proves the exact common-kernel formulas (2) and (3). A product that is only a boundary need not vanish under the latter chain pairing, so replacing literal zero by cohomological zero would be unjustified; the source makes no such replacement.

The same identifications prove formula (5a): the transpose of parameter evaluation is, up to the fixed degree sign, $[b]\mapsto ab$. Its image is precisely $aZ^\ell$ for even evaluation and $aZ^{\ell+1}$ for odd evaluation. Therefore its rank is the stated dimension of a literal product subspace. Representative independence was already established above. If $\ell$ is odd, the nonzero class $[a]$ lies in the kernel of the first transpose because $a^2=0$, proving $\rho(a)\le\dim U^\ell-1$.

For every surviving monomial of $M^{q-1}$, its exterior degree is at least

$$
q-1-2(r-1)=q+1-2r\ge2.
$$

Removing one exterior generator proves $M^{q-1}=X M^{q-2}$. Thus a class killed by every odd coefficient is killed by every even coefficient, proving (5). The source's alternative chain argument is also correct: $XZ^\ell\subseteq Z^{\ell+1}$, while $2\ell\le s-2$. The annihilator of every exterior generator in $M$ is $\mathbf C[t]/(t^r)\otimes\Lambda^sX$, whose least weighted degree is $s$, so a degree-$2\ell$ element in that annihilator is zero.

Under old goodness, the cohomology dimensions in the length-$q$ window are its residue indices. The accepted positive-even-dimensional symmetric unimodal profile therefore gives $\dim U^{\ell+1}\ge\dim U^\ell$, and duality identifies the first dimension with $\dim U^{\ell+q-2}$. If $s=0$, then $\ell\le-1$ and $U^\ell=0$, so there is no omitted dimension-shortfall exception. The odd-action pairing is between two different degrees; it is not asserted to be a square alternating form on the old bottom.

## Hyperplane restriction

For $\delta=\sigma+xP$ on $M=N\otimes\Lambda(x)$, the ordinary cone sequence has exactly the source's indices:

$$
0\longrightarrow\operatorname{coker}(P:V^{p-q}\to V^{p-1})
\longrightarrow U^p
\longrightarrow\ker(P:V^p\to V^{p+q-1})
\longrightarrow0,
$$

where $V=H(N,\mu_\sigma)$. The left injection is represented by multiplication by $x$.

For $p<\ell$, the left cokernel is zero. Writing $d=p-1$ gives $V^d=P V^{d-q+1}$ for every $d\le\ell-2$. Since $q-1>0$, induction from negative degrees gives $V^d=0$ throughout that range. At $p=\ell$, the incoming space $V^{\ell-q}$ is already zero, so the left term is exactly $V^{\ell-1}$. Its injected image is killed by $x$.

If $\mu_x$ is injective on $U^\ell$, this forces $V^{\ell-1}=0$. The top degree of $N$ is $2\ell+q-2$, and Frobenius duality then gives support in $[\ell,\ell+q-2]$. Conversely, this support makes the projection $U^\ell\to V^\ell$ an isomorphism: both its left term and the target of the right-hand $P$ map vanish. At degree $\ell+1$, the left cone injection is $xV^\ell$, since $V^{\ell+1-q}=0$. Multiplication by $x$ identifies $U^\ell$ with that injected space. This proves both directions of (7), without dropping an incoming quotient.

If $E=xQ$ with $Q$ even, its induced action factors through $\mu_x$, so injectivity requires the stated restricted support. Likewise a factor $t^d$ requires injectivity of that first factor on the old bottom. Neither necessary condition is asserted to be sufficient.

## Cubic critical quotient

For $q=3,r=1,s=2n+2$, one has $\ell=n$. Every odd coefficient is linear. By the restriction equivalence, an injective nonzero coefficient would give a cubic on dimension $2n+1$ with support in $[n,n+1]$.

Set $p=n-1$. Since $2p+3=2n+1$, multiplication by the restricted cubic has a critical pairing on $\Lambda^pY$ with symmetry $(-1)^p$. Its radical is its outgoing kernel. The incoming space $I=\sigma\Lambda^{p-3}Y$ lies in that radical because $\sigma^2=0$. Required exactness through degree $p$ would identify the radical with $I$, giving a nondegenerate quotient pairing.

Lower exactness recursively determines every incoming rank, so the dimension of this quotient is the full sum

$$
\tau_n=\binom{2n+1}{n-1}-\binom{2n+1}{n-4}+\binom{2n+1}{n-7}-\cdots.
$$

It is not merely the first binomial coefficient. This is the appropriate quotient dimension even once $p\ge3$.

Both proofs that $\tau_n$ is odd pass. Over $\mathbf F_2$, cancellation of the factor $1+z$ gives

$$
\tau_n=[z^{n-1}]\frac{(1+z)^{2n}}{1+z+z^2}.
$$

Expanding the reciprocal of $(1+z)^2+z$ as a formal geometric series gives the sum of central binomial coefficients $\sum_{k=0}^{n-1}\binom{2k}{k}$. The term $k=0$ is one and every other term is even. No problematic negative exponent contributes: only geometric terms $j\le n-1$ can reach the requested coefficient, and their numerator exponents are nonnegative.

For the independent recurrence, write $D(z)=1+z+z^2$. In characteristic two, $D(z)^{-1}=D(z)/D(z^2)$. In $H(2b)$ only the odd numerator term $z$ contributes, giving $H(b)$. In $H(2b+1)$ the even terms $1+z^2$ combine with the numerator to give $H(b+1)$. These reduce every positive argument to $H(1)=1$.

When $n$ is even, $p$ is odd, so the required quotient pairing would be alternating and nondegenerate on an odd-dimensional space. This is impossible. Since $s=2n+2$, the obstruction is exactly the stated class $s\equiv2\pmod4$, $s\ge6$, for every good old cubic tuple. The argument forces a nonzero kernel for every nonzero $x$, so the old bottom is nonzero and the zero coefficient also fails.

This obstruction concerns the odd-action-only route. It does not remove the two independently available primary actions or their secondary correction.

## Weighted linear factor

At $q=2r+1,s=6$, the source correctly obtains $\ell=2$. Restriction by any nonzero exterior vector has top degree $2r+3=2+q$. Thus its degree-one differential is the self-dual critical map, with an alternating pairing on the five-dimensional space $X/\langle x\rangle$. Its incoming degree-one space is zero. The pairing cannot be injective, so restricted degree-one cohomology is nonzero.

This contradicts the support $[2,q]$ required by (7). Consequently every $\mu_x:U^2\to U^3$ has a nonzero kernel, and every coefficient with an exterior linear factor fails. The proof includes $r=1$ and all weighted $r>1$; it does not exclude coefficients without such a factor.

## Mixed weighted witness

For $r\ge2$, let $\sigma=\operatorname{vol}_A+\operatorname{vol}_B$ on two three-dimensional summands and $\delta=t^{r-1}\sigma$. This multiplier is nonzero in degree zero. Its degree-one action is injective because the images of the $A$ and $B$ components lie in distinct exterior bidegrees $(1,3)$ and $(3,1)$, and each component map is injective. Thus $U^0=U^1=0$. The Frobenius top is $q+3$, proving good support $[2,q+1]$.

On $M^2=\Lambda^2X\oplus\mathbf Ct$, the $t$ summand is killed by truncation. The cross space $A\otimes B$ is killed by both volumes. The maps on $\Lambda^2A$ and $\Lambda^2B$ are injective into distinct bidegrees $(2,3)$ and $(3,2)$. There is no incoming degree-two boundary. Hence

$$
U^2=(A\otimes B)\oplus\mathbf Ct
$$

exactly, not just as an exhibited subspace.

The two terms of $E=t^{r-2}\eta+t^{r-1}v$, with $\eta=a_2a_3b_2$ and $v=a_1+b_1$, both have the required weighted degree $q-2$. Since $2q>q+3$ for $r\ge2$, all target degree-$q$ elements are closed. Its complete incoming image is $\mathbf Ct^{r-1}\sigma$, coming from degree zero. The distinct powers $t^{r-2}$ and $t^{r-1}$ therefore give exactly the source's zero-class conditions

$$
\eta\omega=0,\qquad c\eta+v\omega=\lambda\sigma.
$$

The ideal $(a_1,b_1)$ contains every monomial of $v\omega$ and $\sigma$ but does not contain $\eta$, so $c=0$. Wedging the remaining equation with $v$ gives $\lambda=0$, since $v\sigma$ has two nonzero components of different exterior bidegrees. The equation $v\omega=0$ then splits into $a_1\omega=b_1\omega=0$, whose common kernel in $A\otimes B$ is $\mathbf Ca_1b_1$. Finally $\eta a_1b_1\ne0$, so $\omega=0$. This proves injectivity in the actual target cohomology quotient.

Setting both primary coefficients to zero in the accepted exact criterion makes the secondary action precisely $E$. Therefore this individual block advances from $s=6$ to $s=8$ with support $[3,q+2]$. The highest-power term alone kills the nonzero class $t$, so the lower-power term is necessary for this displayed witness. The weighted linear-factor obstruction also proves that the successful $E$ has no exterior linear factor.

The displayed old tuple need not satisfy the shorter-block conditions. The common-space open argument permits its individual new-block witness to intersect a separately established full old good locus, but it does not supply that locus or witnesses for the other required blocks. The source preserves this limitation explicitly.

## Disposition

**PASS at the complete source hash above.** Every new formula, obstruction, witness, and scope statement is analytically justified. No source correction or additional computational premise is required. The remaining questions are the vanishing and finite-choice behavior of the common kernels in further ranges and, ultimately, nonemptiness of every required actual mixed-action open.
