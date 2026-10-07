# Pure exterior residual degree-three incidence

Date: 2026-10-07. Author: Lacia, `/root/generic_obstruction/higher_residual_incidence`. Contributor check: `residual_three_structure`. Status: complete analytic derivation, **not independently reviewed**. No numerical rank trial, differential matrix, finite enumeration, certificate replay, aggregate edit, input edit, or commit was performed. The Markdown style skill is applied.

For odd $q\ge5$, the bottom classes whose maximal vector-annihilator quotient has residual degree three, has at least thirteen exterior variables, and is represented by a pure exterior cubic satisfy the sufficient moving-base incidence inequality. This complements the separately derived nonzero-$t$ branch. The argument retains the literal cycle equation and the actual incoming target boundaries. Pure cubic representatives on quotients of dimension at most twelve remain outside this theorem.

## Setting and actual incidence

Let

$$
A=\mathbb C[t]/(t^r)\otimes\Lambda X,
\quad |t|=2,
\quad \dim X=s\text{ even},
\quad q=2h+3\ge5,
\quad 1\le r\le h+1,
\quad \ell=\frac s2-h+r-2.
\tag{1}
$$

Let $\Omega\subset A^q$ be a nonempty open of old coefficients with $H_D^{<\ell}=0$, and put $d=\dim A^q$. For a nonzero bottom class $a$, let $L$ be its entire vector annihilator, $k=\dim L$, and $Y=X/L$ with $n=\dim Y$. Suppose that

$$
\ell-k=3,
\qquad n\ge13,
\qquad 0\ne b\in\Lambda^3Y
\tag{2}
$$

is the representative furnished by the accepted restriction isomorphism $\det(L)\otimes H_{D_L}^3\simeq\bigcap_{v\in L}\ker\mu_v$. Since $q\ge5$, residual degrees three and four have no incoming boundaries. Hence $b$ is a unique chain representative up to scale, satisfies $D_Lb=0$ literally, and has zero literal vector annihilator. The dimension of its projective representative parameter is at most $\binom n3-1$. The Grassmann parameter for $L$ has dimension $kn$.

The Frobenius top-degree identity gives

$$
\boxed{\ k=n+2r-q-7,\qquad 0\le k\le n-8,\qquad k\equiv n\pmod2.\ }
\tag{3}
$$

For $r=1$, the stronger $q\ge5$ gives $k\le n-10$.

Write

$$
R_b(p)=\operatorname{rank}\bigl(b:A_L^p\to A_L^{p+3}\bigr),
\qquad A_L=\mathbb C[t]/(t^r)\otimes\Lambda Y.
\tag{4}
$$

For fixed $(L,[b])$, the restriction $A^q\to A_L^q$ is surjective and $D_Lb=0$ cuts the old-coefficient space in codimension exactly $R_b(q)$. Thus an actual class stratum with fixed $R_b(q)$ has relative dimension at most

$$
\dim\Sigma-d\le kn+\binom n3-1-R_b(q).
\tag{5}
$$

The reduced odd products lie in

$$
H_{D_L}^{q+1}
=\ker(D_L:A_L^{q+1}\to A_L^{2q+1})/D_LA_L^1.
\tag{6}
$$

Because $A_L^1=Y$, quotienting the literal product image by this actual boundary space loses at most $n$ dimensions. The accepted restriction theorem's next-degree injection, applied at old degree $\ell+q-3$, injects (6), with its determinant factor, into $H_D^{\ell+q-2}$. Actual odd coefficients restrict surjectively to $A_L^{q-2}$. Consequently

$$
\epsilon_D(a)\ge R_b(q-2)-n.
\tag{7}
$$

For every old tuple and actual primary pair, the secondary map is fixed and an odd coefficient solving its cancellation equation has an affine fiber of codimension $\epsilon_D(a)$, if it exists. Thus (5)--(7) give the sufficient moving-base criterion

$$
\boxed{\ R_b(q)+R_b(q-2)>kn+\binom n3+n-1.\ }
\tag{8}
$$

No primary rank or extra secondary codimension is used. The criterion concerns classes actually satisfying the old differential equation, not arbitrary elements of a fixed module.

## Monomial degeneration

Choose a nonzero monomial $xyz$ of $b$ and normalize its coefficient. Give its three basis vectors weight zero and every other exterior basis vector weight one. The diagonal specialization at zero sends $b$ to $xyz$. It follows that multiplication by $b$ in every degree has rank at least multiplication by $xyz$. The latter rank polynomial is exactly

$$
\mathcal P_r(z)=\left(\sum_{i=0}^{r-1}z^{2i}\right)(1+z)^{n-3}.
\tag{9}
$$

Indeed, the surviving independent source monomials contain none of $x,y,z$, and each surviving $t$ power is allowed. This is a direct monomial basis calculation, not a numerical matrix test.

Frobenius duality gives $R_b(p)=R_b(n+2r-5-p)$. Combining it with (3) and (9) gives

$$
R_b(q)+R_b(q-2)
\ge\mathcal P_r(k+2)+\mathcal P_r(k+4),
\tag{10}
$$

where $\mathcal P_r(j)=[z^j]\mathcal P_r(z)$. We prove that this lower bound satisfies (8).

## Positive binomial comparison

Put $N=n-3$. First suppose $k\ge1$.

For $r=1$, the sum in (10) is the coefficient at $k+4$ of

$$
(1+z^2)(1+z)^N.
\tag{11}
$$

The index lies between $5$ and $N-3$, using $k\le n-10=N-7$. Polynomial (11) has degree $N+2$ and is symmetric unimodal. For example, $(1+z)^2(1+z^2)=1+2z+2z^2+2z^3+z^4$ is symmetric unimodal, and multiplication by $1+z$ preserves that property. Therefore the minimum over this index interval is its degree-five coefficient,

$$
\mathcal P_1(k+2)+\mathcal P_1(k+4)
\ge\binom N3+\binom N5.
\tag{12}
$$

For $r\ge2$, coefficientwise $\mathcal P_r\ge(1+z^2)(1+z)^N$. Hence the sum in (10) is at least the coefficient at $k+4$ of

$$
(1+z^2)^2(1+z)^N.
\tag{13}
$$

Its index lies between $5$ and $N-1$, using $k\le n-8=N-5$. Polynomial (13) has degree $N+4$ and is symmetric unimodal: its initial factor $(1+z)^2(1+z^2)^2$ has coefficients $1,2,3,4,3,2,1$. The same endpoint argument gives the stronger lower bound $\binom N5+2\binom N3+N$, and in particular (12) still holds.

The right side of (8) is at most $n(n-8)+\binom n3+n-1$. For $u=n-13\ge0$, Vandermonde's identity gives exactly

$$
\begin{aligned}
&\binom{n-3}{3}+\binom{n-3}{5}
-\left[n(n-8)+\binom n3+n-1\right]\\
&\qquad=\binom u5+10\binom u4+45\binom u3
+115\binom u2+157u+9>0.
\end{aligned}
\tag{14}
$$

Every binomial coefficient with lower index exceeding $u$ is zero. This proves (8) for all $k\ge1$.

Now let $k=0$. By (3), $n$ is even, so $n\ge13$ implies $n\ge14$. The constant term of the $t$ factor in (9) already gives

$$
\mathcal P_r(2)+\mathcal P_r(4)
\ge\binom{n-3}{2}+\binom{n-3}{4}.
\tag{15}
$$

For $u=n-14\ge0$, the remaining difference is

$$
\begin{aligned}
&\binom{n-3}{2}+\binom{n-3}{4}
-\left[\binom n3+n-1\right]\\
&\qquad=\binom u4+10\binom u3+42\binom u2+84u+8>0.
\end{aligned}
\tag{16}
$$

Equations (14) and (16) prove (8) throughout the stated range, without enumerating parameter values.

## Conclusion and scope

For every block satisfying (1), a nonempty open of the full old-and-extension coefficient space avoids bad bottom classes in the branch (2). On finite rank charts, (5)--(8) make the relevant bad incidence smaller than the total coefficient space, so its image has proper closure. The secondary map remains the actual operation determined by the old tuple and chosen primaries throughout this argument.

This theorem does not cover pure cubic representatives when $n\le12$, or any residual degree at least four. The separately frozen [nonzero-t source](residual-three-leading-t-incidence.md) gives its own complete proof for the complementary residual-three branch; it is not a premise of the proof above. Both sources require fresh whole-source review. No new concentration range or universal concentration theorem is asserted.

## Source binding

The following complete source/review pairs were read and their hashes recomputed. The only imported scopes are the weighted coefficient and top-degree conventions, exact bottom obstruction, multivector restriction and next-degree injection, and actual moving-base incidence. No finite cubic endpoint, componentwise projection-fiber correction, or unreviewed handoff is a premise. The contributor independently checked the polynomial indices, unimodality argument, and both Vandermonde identities; that is a developmental check, not fresh acceptance.

| Source or review | SHA-256 |
| --- | --- |
| [Multivector restriction](multi-vector-restriction-and-cubic-twelve-repair.md) | `b5c0c8568a19aeba047ca8da6c5906d1d4d4f86a84db2e438c4a04fe8c399214` |
| [Complete restriction review](two-variable-kernel-fiber-and-restriction-review.md) | `b09150ed15933bc6f6ea90efa34bb19da62c09852f1b84822237e789c2079370` |
| [Mixed incidence](two-variable-mixed-incidence.md) | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| [Complete mixed-incidence review](two-variable-mixed-incidence-review.md) | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| [Exact weighted criterion](two-variable-auxiliary-induction-criterion.md) | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| [Complete weighted-criterion review](even-auxiliary-induction-review.md) | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
