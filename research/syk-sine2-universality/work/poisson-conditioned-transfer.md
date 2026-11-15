# Transfer under polynomial endpoint conditioning

Date: 2026-11-15. The entry was reread in full. This note keeps an endpoint resolvent unexpanded while summing transfer moments. It improves the previous logarithmic endpoint conditioning to polynomial windows. All measures below use the actual adaptive field $W$.

## Result

Let $\pi_N^W$ be the pair measure from coherent-transfer.md. Write $E_1,E_2$ for its endpoints and $T=\sqrt N(E_2-E_1)$. For $z=e+i\eta$, define

\[
P_z(x)=\frac{\eta}{(x-e)^2+\eta^2},\qquad
I_N(z)=\mathbb E_{\pi_N^W}P_z(E_1)=\operatorname{Im}m_N^W(z).
\]

The symmetric Poisson-conditioned transfer probability is

\[
\omega_{N,z}^{P}(B)
=\frac{\mathbb E_{\pi_N^W}\left[
P_z(E_1)\frac{\mathbf1_B(T)+\mathbf1_B(-T)}2\right]}{I_N(z)}.
\tag{1}
\]

Symmetrization changes no event depending only on $|T|$. Fix $L<\infty$ and $0<\delta<1/3$. Uniformly for $|e|\le L$ and $N^{-\delta}\le\eta\le1$,

\[
\boxed{\qquad
d_{\rm K}(\omega_{N,z}^{P},\mu_4)
\le C_{L,\delta}(\log\log N)^{-1/2}.
\qquad}
\tag{2}
\]

Here $\mu_4$ is the quartic transfer limit already identified for adaptive $W$. In particular,

\[
\mathbb E_{\pi_N^W}[P_z(E_1)\mathbf1_{|T|\le s}]
\le C_{L,\delta}\left(\sqrt s+(\log\log N)^{-1/2}\right).
\tag{3}
\]

For sharp central energy windows this gives, uniformly for $N^{-\delta}\le h\le h_0$ and $0<s\le1$,

\[
\boxed{\quad
\pi_N^W\{|E_1|\le h,\ |T|\le s\}
\le C_\delta h\left(\sqrt s+(\log\log N)^{-1/2}\right).
\quad}
\tag{4}
\]

Since the actual endpoint mass in such windows is bounded below by $ch$, the same bound without the factor $h$ holds conditionally on $|E_1|\le h$. Thus conditional short-transfer weight vanishes in every fixed polynomial central window $h=N^{-\delta}$ with $\delta<1/3$. A microscopic transfer window $|E_1-E_2|\le C/D$ is allowed in (4). The endpoint window itself is not microscopic.

At the central source $e=0$, symmetrization is redundant: $J\mapsto-J$ reverses the transfer and leaves the even Poisson endpoint weight unchanged. Thus (2) also concerns the actual, unsymmetrized central Poisson-conditioned transfer law.

## Endpoint resolvent and even transfer insertion

Put $G(z)=(H-z)^{-1}$ and use $B_4=P_4(H^2)$, $y=\mathbb E\tau B_4^2$, $W=B_4-aH$, and $X=\tau W^2$. Define

\[
\mathcal F_N(z,t)
=\mathbb E_{\pi_N^W}\frac{\cos(tT)}{E_1-z}.
\]

The central estimate is the following: for a fixed sufficiently small complex disk $|t|\le t_0$, and every fixed $\delta<1/2$,

\[
\boxed{\quad
|\mathcal F_N(z,t)-m_N(z)\phi_4(t)|
\le\frac C{N\eta^3},
\qquad \eta\ge N^{-\delta},\quad 0<\eta\le1.
\quad}
\tag{5}
\]

The estimate is useful as a vanishing error when $\delta<1/3$. The disk radius is independent of $N,\eta$, and the real part of $z$. Its proof does not expand the endpoint resolvent into high powers of the energy.

First work with the $B_4/y$ pair measure from adaptive-joint-transfer.md. Its even-transfer insertion has series coefficients

\[
F_n(z)=\frac{N^n}{y}\mathbb E\tau\left[G(z)B_4\operatorname{ad}_H^{2n}(B_4)\right],
\qquad n\ge0.
\tag{6}
\]

Let $\overline m_{N,2n}$ be the corresponding transfer moment. Complete Gaussian pairings in (6) give exactly

\[
m_N(z)\overline m_{N,2n}.
\tag{7}
\]

Indeed every quartic coupling label then occurs twice in the Clifford word outside $G$. That word is a scalar multiple of the identity, so its trace with $G$ is the same scalar times $\tau G$. All other terms come from partial pairings whose remaining couplings differentiate $G$.

## Partial Wick pairing estimate

There are $2n+4$ Gaussian factors in the two seeds and the commutator word. A partial pairing leaves $2l$ factors unpaired, with $1\le l\le n+2$. Generalized Gaussian Wick integration by parts differentiates $G$ in those $2l$ coupling directions. Its derivative has at most $(2l)!$ words, each with $2l+1$ resolvents, and contributes $M^{-l}\eta^{-2l-1}$ in normalized trace norm.

Assign the right seed first, with $M\ell$ choices. There are $n+l$ further pair or singleton labels to assign. Let $p_L$ be the number of unpaired left-seed labels. A count of commutator occurrences shows that exactly

\[
c=n+l-p_L
\tag{8}
\]

new labels are first assigned in commutators. Each has at least one known index. Assign the remaining $p_L$ labels afterwards.

More explicitly, if $j$ is the number of cross-seed pairs and $p_R,p_C$ are the numbers of unpaired right-seed and commutator positions, the left-seed/commutator and right-seed/commutator pair counts are $2-j-p_L$ and $2-j-p_R$. Together with $p_L+p_R+p_C=2l$, counting the $2n$ commutator positions gives $c=n+(p_R-p_L+p_C)/2=n+l-p_L$. Invalid partial pairings contribute zero.

The seed constraint provides the additional cost needed when $p_L>0$. If $p_L=1$, that label must meet its already assigned left-seed partner in two indices, costing two old indices. If $p_L=2$, assign the first freely and charge the second for its required intersection of size two. In all cases, the total index cost is at least $n+l$: for $p_L=0$ it is already $c$, for $p_L=1$ it is at least $c+2$, and for $p_L=2$ it is $c+2$.

The known union has size at most $L_n=8(n+2)$. A one-old-index choice is bounded by $4L_nM/N$, a forced two-old-index choice by $8L_n^2M/N^2$, and an unrestricted left-seed choice by $M$. Thus, when $L_n/N$ is small, the total label count for a fixed partial pairing is at most

\[
M\ell\left(\frac{CL_nM}{N}\right)^{n+l}.
\tag{9}
\]

Coincident physical labels satisfy these bounds as well. The commutator constraints are those of the original polynomial word and remain necessary after the resolvent is differentiated.

The number of partial pairings leaving $2l$ unpaired positions is

\[
\frac{(2n+4)!}{(2l)!\,2^{n+2-l}(n+2-l)!}.
\]

The normalization can be checked before summing: the original coefficient factor is $N^n/(yM^{n+2})$, the resolvent derivatives add $M^{-l}$, and (9) contributes $M\ell M^{n+l}(CL_n/N)^{n+l}$. Their product is $\tfrac12(CL_n)^{n+l}N^{-l}$ because $\ell/(yM)=1/2$. The remaining commutator factor is $4^n$.

The factor $(2l)!$ cancels against the derivative-word bound. Combining the seed normalization, commutator factors, and (9), the remainder $R_n(z)=F_n(z)-m_N(z)\overline m_{N,2n}$ obeys

\[
|R_n(z)|
\le\sum_{l=1}^{n+2}
\frac{(2n+4)!}{(n+2-l)!}
\frac{C^{n+l+1}(n+2)^{n+l}}{N^l\eta^{2l+1}}.
\tag{10}
\]

Constants absorb fixed powers from commutators and pair counts. To expose the useful scale, use $(n+2)!/(n+2-l)!\le(n+2)^l$ and the factorial lower bound for $(n+2)!$. If

\[
\frac{C(n+2)^2}{N\eta^2}\le\frac12,
\]

then the geometric sum in $l$ gives

\[
\boxed{\quad
\frac{|R_n(z)|}{(2n)!}
\le\frac{C^{n+1}(n+2)^4}{N\eta^3}.
\quad}
\tag{11}
\]

This is the extra information obtained by leaving the endpoint resolvent intact. A partial contraction with $2l$ unpaired factors pays $N^{-l}$ before the corresponding resolvent derivatives are bounded.

## Summing at a fixed small transfer time

Take $K_N=A\log N$ for a sufficiently large fixed $A$. If $\eta\ge N^{-\delta}$ with fixed $\delta<1/2$, condition (11) holds uniformly for $n\le K_N$ at large $N$. Sum it against $|t|^{2n}$ on a sufficiently small disk.

The terms beyond $K_N$ require no further IBP. In the eigenbasis,

\[
\left|\tau G B_4\operatorname{ad}_H^{2n}(B_4)\right|
\le\eta^{-1}\tau\left|\operatorname{ad}_H^n(B_4)\right|^2,
\]

because the diagonal of $B_4\operatorname{ad}_H^{2n}(B_4)$ is nonnegative. The uniform seeded moment bound in adaptive-transfer-rate.md then bounds the Taylor tail by $C\eta^{-1}e^{-cK_N}$. Increasing $A$ makes this smaller than the right side of (5).

The complete-pairing term (7) sums to $m_N(z)\phi_N^B(t)$. The existing uniform moment comparison gives $|\phi_N^B(t)-\phi_4(t)|\le C/N$ on the small disk. Its contribution is at most $C/(N\eta)$.

Finally replace the $B_4/y$ pair measure by $W/X$. As in adaptive-joint-transfer.md, random normalization costs $O(M^{-1/2})$ against an exponentially bounded transfer test, and radial subtraction changes only diagonal pair weights. The additional endpoint resolvent costs at most $\eta^{-1}$, so the total replacement error is $O(M^{-1/2}\eta^{-1})$. It is absorbed in (5). This proves (5) without exchanging an infinite sequence of Gaussian integrations by parts.

## Positivity supplies the conditioned analytic strip

Fix $\delta<1/3$. The endpoint profile and the ordinary mean local law give, uniformly for $|e|\le L$ and $N^{-\delta}\le\eta\le1$,

\[
0<c_L\le I_N(z)\le C_L.
\tag{12}
\]

The characteristic function of (1) is analytic on a small disk and equals

\[
\psi_{N,z}(t)
=\frac{\mathcal F_N(z,t)-\mathcal F_N(\bar z,t)}{2iI_N(z)}.
\tag{13}
\]

For real $t$ this is simply the Poisson-weighted cosine transform. Subtract its exact value at $t=0$ when applying (5). Evenness and Cauchy estimates then give, on a smaller fixed disk,

\[
|\psi_{N,z}(t)-\phi_4(t)|
\le\frac{C_L}{N\eta^3}|t|^2.
\tag{14}
\]

Now evaluate (13) at $t=ih$ for a fixed small $h>0$. It is the nonnegative expectation of $\cosh(hT)$ under the probability measure (1). Equations (12)–(14) imply

\[
\sup_{|e|\le L,\ N^{-\delta}\le\eta\le1}
\int e^{h|T|}\,\omega_{N,z}^{P}(dT)\le C_{L,\delta}.
\tag{15}
\]

This positivity step prevents the analytic-strip bound from losing a power of $\eta^{-1}$. Merely bounding an endpoint resolvent in operator norm would not give the same propagation range.

The small-disk error in (14) is at most $C_LN^{-(1-3\delta)}$. The common strip (15), the three-circle propagation, and the Hölder-limit Fourier smoothing argument of quantitative-transfer.md therefore give (2), uniformly over the stated physical endpoint regulators. The limiting square-root interval bound gives (3).

## From Poisson to sharp endpoint conditioning

For the central interval,

\[
\mathbf1_{|E_1|\le h}\le2h\frac{h}{E_1^2+h^2}.
\]

Apply (3) at $z=ih$ to obtain (4). This is an inequality between nonnegative observables; no endpoint indicator has been inserted into the Gaussian IBP step.

For $N^{-\delta}\le h\le h_0$ with fixed $\delta<1/3$, coherent-endpoint.md gives a lower bound $\mu_N^W([-h,h])\ge ch$ for large $N$. One may use a fixed nonnegative smooth function supported inside $[-1,1]$, the endpoint insertion error $O(yh^{-4})$, and the ordinary mesoscopic Gaussian profile. Since $yh^{-5}=o(1)$ throughout this range, the bound is uniform. Dividing (4) by it proves the claimed conditioned upper estimate.

## Scope

The polynomial improvement comes from a new use of the actual adaptive structure: partial Gaussian contractions differentiate an endpoint resolvent and incur an index penalty. Positivity then controls the transfer exponential moment under that endpoint weight. Independence of endpoint energy and transfer was a conclusion of the estimate, not an assumption.

The present useful threshold is $N\eta^3\to\infty$, hence fixed exponents below $1/3$. The later [conjugated-resolvent expansion](conjugated-resolvent-expansion.md) extracts the leading derivative contractions and uses the supplied higher-order mean law to reach every fixed exponent below $1/2$. Both remain vastly above the mean-spacing endpoint scale. The resulting conditional short-transfer error is logarithmic and does not determine the exponentially small mobility or the residual contact term required for Sine$_2$ universality.
