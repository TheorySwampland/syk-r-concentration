# A polynomial certificate for the finite-spin helicity contraction

Date: 2026-11-15. Status: the source polynomial recurrence, exact cancellation of auxiliary ladder denominators, and obstruction to one simple Jacobi-cofactor identification below have uniform derivations. They do not prove the finite-spin higher-label scalar signs or disprove a more general Darboux recurrence. Independent review is pending.

The [entry](../ENTRY.md) was reread in full. The complete actual source and constrained scalar sum are those of [the helicity transfer](higher-label-helicity-transfer.md); the electric/magnetic Gaunt relation is the one in [the label-two telescope](label-two-vector-telescope.md). No finite physical-parameter enumeration or numerical rank certificate is used.

## Removing the auxiliary ladder radicals

Fix $s,c,h,a$ in the physical range, and write

$$
j=h+s-2a,\quad H=h(h+1),\quad J=j(j+1),\quad A=H-J,
\quad C=C_{h,s,a}.
$$

For $\mu\ge0$, define

$$
J_{[\mu]}=\prod_{r=0}^{\mu-1}[J-r(r+1)]
=\frac{(j+\mu)!}{(j-\mu)!},\qquad J_{[0]}=1.
$$

All factors used below are nonzero, because $j\ge2c-1\ge c$. The complete rank-$r$ source amplitudes admit the exact normalization

$$
\boxed{
z^{(r)}_\mu
=C\,2^{r/2}\sqrt{\frac{J_{[\mu]}}{\binom{2r}{r+\mu}}}
\,P_{r,\mu}(A,J;s),\qquad0\le\mu\le r.
}
\tag{1}
$$

The negative helicities have the same amplitudes in the fixed source convention. No new source map is introduced by (1).

Put $P_{0,0}=1$ and set an unavailable source index to zero. For the step $r\to r+1$, let $l=s+2r+2$. Cancellation of the binomial and auxiliary ladder factors in the exact raising matrix gives

$$
\boxed{
P_{r+1,0}
=[A-l(l+1)]P_{r,0}+2(l+1)J P_{r,1},
}
\tag{2}
$$

and, for $1\le\mu\le r+1$,

$$
\boxed{
\begin{aligned}
P_{r+1,\mu}={}&[A-l(l+1)+2\mu^2]P_{r,\mu}\\
&+(l-\mu+1)P_{r,\mu-1}\\
&+(l+\mu+1)[J-\mu(\mu+1)]P_{r,\mu+1}.
\end{aligned}}
\tag{3}
$$

The factor two in (2) retains both input helicities $1$ and $-1$. The new endpoint in (3) is likewise retained. Thus every $P_{r,\mu}$ is a polynomial in $\mathbb Z[s,A,J]$; no auxiliary-spin square root or factorial remains in this source recurrence.

Assign weighted degrees $\deg A=1$ and $\deg J=2$. Equations (2)–(3) prove

$$
\deg P_{r,\mu}\le r-\mu.
$$

The highest power of $A$ has the exact nonzero coefficient

$$
\boxed{
[A^{r-\mu}]P_{r,\mu}
=\binom r\mu(s+r+2-\mu)_\mu.
}
\tag{4}
$$

Indeed its recurrence is
$c_{r+1,\mu}=c_{r,\mu}+(s+2r+3-\mu)c_{r,\mu-1}$,
which the right side of (4) satisfies by the binomial identity. This gives both a degree bound and a fixed normalization for every polynomial.

## The two magnetic polynomial families

Fix a total body spin $L$ and put $B=L(L+1)$. Permute the three angular momenta so that the relevant magnetic coordinates are

$$
r_\mu=\langle j,\mu;L,-\mu\mid h,0\rangle.
$$

They form a Casimir eigenvector on the magnetic-zero block of $R_j\otimes R_L$. Its reflection sign is $(-1)^{s+L}$. The literal recurrence is

$$
[A-B+2\mu^2]r_\mu
=\sqrt{[J-\mu(\mu+1)][B-\mu(\mu+1)]}\,r_{\mu+1}
+\sqrt{[J-\mu(\mu-1)][B-\mu(\mu-1)]}\,r_{\mu-1}.
\tag{5}
$$

For $0\le\mu\le L$, put $B_{[\mu]}=\prod_{r=0}^{\mu-1}[B-r(r+1)]$. Introduce polynomial sequences $E_\mu,O_\mu$ by

$$
E_0=1,\qquad E_1=\frac{A-B}{2},
\qquad O_0=0,\qquad O_1=1,
$$

and the common recurrence

$$
\boxed{
T_{\mu+1}
=[A-B+2\mu^2]T_\mu
-[J-\mu(\mu-1)][B-\mu(\mu-1)]T_{\mu-1}.
}
\tag{6}
$$

Here $T$ is either $E$ or $O$. The exact solutions of (5) are

$$
\boxed{
r_\mu=\frac{r_0 E_\mu}{\sqrt{J_{[\mu]}B_{[\mu]}}}
\quad(s+L\text{ even}),
}
\tag{7}
$$

and

$$
\boxed{
r_\mu=\frac{r_1\sqrt{JB}\,O_\mu}
{\sqrt{J_{[\mu]}B_{[\mu]}}}
\quad(s+L\text{ odd},\ \mu\ge1).
}
\tag{8}
$$

The odd case has $r_0=0$. Its $L=0$ case is absent. Equations (7)–(8) follow directly by inserting the products of adjacent coefficients into (5); they retain the reflection boundary at zero.

## Exact ladder cancellation in the actual weights

Let $\nu_\mu=\lambda_\mu(s,c)^{-1}$ be the complete signed reciprocal body weight. Write the scalar and Poisson Gaunt weights as

$$
\begin{aligned}
\mathsf A_L&=(2h+1)(2L+1)
\begin{pmatrix}h&j&L\\0&0&0\end{pmatrix}^{\!2},\\
\mathsf B_L&=(2h+1)HJ(2L+1)
\begin{pmatrix}h&j&L\\1&-1&0\end{pmatrix}^{\!2}.
\end{aligned}
$$

Define, with the literal cutoff $\mu\le\min(c,L)$,

$$
\boxed{
\mathcal E_c(L)
=\sum_{\mu=0}^{\min(c,L)}
\frac{(2-\delta_{\mu0})\nu_\mu P_{c,\mu}^2E_\mu^2}
{\binom{2c}{c+\mu}B_{[\mu]}},
}
\tag{9}
$$

$$
\boxed{
\mathcal O_c(L)
=\sum_{\mu=1}^{\min(c,L)}
\frac{2\nu_\mu P_{c,\mu}^2O_\mu^2}
{\binom{2c}{c+\mu}B_{[\mu]}}.
}
\tag{10}
$$

For $0\le L\le m=s+c$, the complete actual signed body-spin weights are then

$$
\boxed{
w_L=C^2 2^c\begin{cases}
\mathsf A_L\mathcal E_c(L),&s+L\text{ even},\\
\mathsf B_L\mathcal O_c(L),&s+L\text{ odd}.
\end{cases}}
\tag{11}
$$

Every factor $J_{[\mu]}$ in the source square (1) cancels the same factor in the magnetic coordinates (7)–(8). Thus the rational coefficients (9)–(10) have denominators depending only on body indices and labels; their remaining auxiliary dependence is polynomial in $A,J$.

For the even case, the scalar prefactor follows from $(2L+1)r_0^2=\mathsf A_L$. For the odd case, invariance of the three-spin tensor under one raising generator gives

$$
J B\,r_1^2=\frac{\mathsf B_L}{2L+1}.
$$

For example the required squared relation between the two magnetic rows is
$B\,\left(\begin{smallmatrix}h&j&L\\0&1&-1\end{smallmatrix}\right)^2
=H\,\left(\begin{smallmatrix}h&j&L\\1&-1&0\end{smallmatrix}\right)^2$;
the odd reversal sign cancels after squaring. Substitution into the exact helicity sum proves (11).

The cutoff in (9)–(10) is essential. Terms with $\mu>L$ are absent angular-momentum states; they must not be interpreted by inserting a zero denominator into $B_{[\mu]}$. The low-spin band $L<c$ is therefore retained separately from the stable rational expression valid at $L\ge c$.

## A scalar rational telescoping target

Put $S=H+J$ and

$$
F(x)=-x^4+(2S+1)x^2-A^2.
$$

The exact magnetic-to-electric link and electric ratio are

$$
\mathsf B_{L+1}
=\frac{(2L+3)F(L+1)}{4(2L+1)}\mathsf A_L,
\qquad
\frac{\mathsf A_{L+2}}{\mathsf A_L}
=\frac{(2L+5)F(L+1)}{(2L+1)F(L+2)}.
\tag{12}
$$

Thus pairing an electric index $L$ with the next magnetic one reduces the scalar Gram summand to $C^22^c\mathsf A_L$ times

$$
\mathcal E_c(L)
+\frac{(2L+3)F(L+1)}{4(2L+1)}\mathcal O_c(L+1),
$$

and the $2J\gamma_a$ summand to the same factor times

$$
\begin{aligned}
&[S-L(L+1)]\mathcal E_c(L)\\
&\quad+[S-(L+1)(L+2)]
\frac{(2L+3)F(L+1)}{4(2L+1)}\mathcal O_c(L+1).
\end{aligned}
\tag{13}
$$

If $c$ is odd, the final pair ends at magnetic $L+1=m=s+c$. If $c$ is even, the final electric index $L=m$ is unmatched and its literal term from (11) remains. The lower triangle endpoint and the changing inner cutoff in (9)–(10) also remain.

Equations (2)–(13) turn the higher-label contraction into a rational scalar telescoping problem with specified polynomial coefficients. They remove every auxiliary ladder radical and every nonzero-magnetic Wigner symbol. The remaining ordinary Gaunt weights are explicit factorials, or are propagated exactly by (12). This is an algebraic certificate target rather than a sign theorem: the rational expression (13) has not yet been shown to be a flux with a definite boundary value at general $c$.

## A failed simple cofactor identification

The last two source polynomials can be evaluated uniformly from (2)–(3):

$$
\boxed{
P_{c,c}=(s+2)_c,
\qquad
P_{c,c-1}
=c(s+3)_{c-1}
[A-(s+2)(s+2c+1)].
}
\tag{14}
$$

The first is the unique endpoint path. For the second, insert the preceding two polynomials into the row $\mu=c-1$ of (3); the resulting linear-polynomial identity proves (14) inductively. The normalization also agrees with the leading coefficient (4).

A proposed shortcut identifies this source column, up to diagonal rescaling independent of $A$, with ordinary Jacobi cofactors for the spin pair $(j,l)$, $l=s+2c$, compressed to magnetic indices $0,\ldots,c-1$. Its final diagonal would be

$$
A-l(l+1)+2(c-1)^2.
$$

The zero of that diagonal differs from the actual degree-one zero in (14) by

$$
\boxed{
[l(l+1)-2(c-1)^2]-(s+2)(s+2c+1)
=2(c-1)(s+c+2)\ne0
\qquad(c\ge2).
}
\tag{15}
$$

A diagonal rescaling independent of $A$ cannot move that zero. Hence this particular unshifted Jacobi-cofactor identification fails as a polynomial identity throughout the symbolic range $c\ge2$. This obstruction does not exclude an identity requiring an additional specialization of the parameter, a differently shifted Jacobi family, a nontrivial Darboux transformation, or a scalar product formula after the full actual contraction.

The finite-spin common-sign problem remains open beyond the completed scalar, label-two, depth-zero, and eventual fixed-body ranges. The exact next target is a source-specific flux or positivity certificate for (13), retaining its low-body-spin and final-parity boundary terms. No unrestricted-adjoint identity is substituted for that constrained target.
