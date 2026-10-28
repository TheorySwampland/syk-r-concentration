# Euler obstruction in the actual line base quotient

Date: 2026-10-28. Status: an exact Hilbert-function and homology theorem on the inherited base-injection open. It identifies which inherited Cartan hypotheses fail for the second-jet target; it does not decide levelness or RC.

For the actual quotient $R_0=\Lambda W/(L_W^s,g_0)$ appearing in [the second compatibility obstruction](second-jet-compatibility.md), the universal-vector homology lies in its last two exterior degrees. Its Euler characteristic is negative for every $s\ge8$. Therefore its penultimate polynomial homology has positive rank, and its dual annihilator cannot have a full linear resolution. The earlier Cartan theorem requiring lower universal-vector exactness cannot be transferred to this quotient.

## Setup

Let $s\ge2$, $N=6s+2$, $E=\Lambda W$, and $D=L_W^s$, with $W$ symplectic. Put

$$
F=E/(D),\qquad T=F_{4s},
$$

and let the independent base coefficients have degrees

$$
\deg(a_0,b_0,c_0,d_0)=(2s+1,2s+2,2s+2,2s+3).
$$

The actual base theorem gives a nonempty coefficient open on which

$$
C:E_{2s-1}\oplus E_{2s-2}^{\oplus2}\oplus E_{2s-3}
\longrightarrow F_{4s}
$$

is injective. Its fixed signs do not affect the ideal

$$
I=(a_0,b_0,c_0,d_0)F,\qquad R_0=F/I,
\qquad J=\operatorname{Ann}_E(D,a_0,b_0,c_0,d_0).
$$

All statements below retain these same actual coefficients.

## Exact coefficient ideal

The quotient $F$ has top degree $4s$. Since every coefficient source degree is below $\deg D=2s$, the full ideal map factors through

$$
\mathcal B=
(E/E_{\ge2s})(-2s-1)
\oplus(E/E_{\ge2s-1})(-2s-2)^{\oplus2}
\oplus(E/E_{\ge2s-2})(-2s-3).
$$

Each summand has its whole socle in total degree $4s$. A nonzero kernel of $\mathcal B\to I$ would contain a nonzero socle element, contradicting injectivity of the degree-$4s$ map $C$. Consequently

$$
\boxed{I\simeq\mathcal B.}
\tag{1}
$$

Lefschetz injection gives $\dim F_j=\binom Nj-\binom N{j-2s}$ for $0\le j\le4s$. Hence

$$
\boxed{
\dim(R_0)_j=
\binom Nj-\binom N{j-2s}-\binom N{j-2s-1}
-2\binom N{j-2s-2}-\binom N{j-2s-3}
\quad(0\le j\le4s).}
\tag{2}
$$

Binomial coefficients outside their ordinary degree range are zero. Above degree $4s$, the quotient is zero.

## Two possible homology layers

Let $S_W=\operatorname{Sym}(W^*)$, let $v$ be its universal vector, and use multiplication $\delta=v\wedge-$. For every polynomial degree, $F$ has zero universal-vector homology below exterior degree $4s$.

For completeness, lift a cycle in exterior degree $j<4s$ to $u\in S_W\otimes E_j$, and write $vu=DB$. Then $D(vB)=0$. The exterior degree of $vB$ is $j+2-2s\le2s+1$, where multiplication by $D$ is injective, including the central isomorphism in degree $2s+1$. Thus $vB=0$. Ambient Koszul exactness supplies $B=vH$ and then $u-DH=vK$. This proves the claimed exactness. Negative polynomial degrees are interpreted as zero.

Every truncated free module in (1) similarly has universal-vector homology only in its top degree. The long exact sequence for $0\to I\to F\to R_0\to0$ therefore gives

$$
\boxed{\mathsf H^j(R_0)=0\qquad(j<4s-1).}
\tag{3}
$$

The same lifting argument applies to multiplication by each fixed nonzero vector. In particular, the only possible lower socle of $R_0$ is in exterior degree $4s-1$.

## Exact Euler characteristic

The alternating partial-binomial identity applied to (2) yields

$$
\begin{aligned}
\chi(R_0)
&=\binom{N-1}{4s}-\binom{N-1}{2s}
-\binom{N-1}{2s-1}
-2\binom{N-1}{2s-2}-\binom{N-1}{2s-3}\\
&=\binom{6s+1}{2s+1}-\binom{6s+1}{2s}
-\binom{6s+3}{2s-1}.
\end{aligned}
$$

Writing $K_s=\binom{6s+2}{2s}$ and simplifying consecutive-binomial ratios gives

$$
\boxed{
\chi(R_0)=
-\frac{s(2s^2-13s-9)}{2(s+1)(3s+1)(4s+3)}K_s.}
\tag{4}
$$

For $s\ge8$, set $z=s-8\ge0$. Then

$$
2s^2-13s-9=2z^2+19z+15>0,
$$

so $\chi(R_0)<0$ throughout this range. This is an all-parameter inequality, not a finite rank calculation.

For every fixed nonzero $v\in W$, equation (3) and the even top degree imply

$$
\dim H_v^{4s}(R_0)-\dim H_v^{4s-1}(R_0)=\chi(R_0).
$$

Thus, for every $s\ge8$,

$$
\boxed{
\dim H_v^{4s-1}(R_0)\ge
\frac{s(2s^2-13s-9)}{2(s+1)(3s+1)(4s+3)}K_s>0.}
\tag{5}
$$

Localizing the universal polynomial complex gives the same positive lower bound for the $S_W$-rank of its penultimate homology module.

## Exterior resolution consequence

Exterior Frobenius duality and the Cartan resolution identify

$$
\operatorname{Tor}_i^E(J,\mathbb C)_j^*
\simeq\mathsf H^{N-j+i}(R_0)_i.
$$

Equations (2)--(3) therefore confine the Betti table to the two diagonals

$$
\boxed{j-i=2s+2\quad\text{or}\quad j-i=2s+3.}
\tag{6}
$$

For $s\ge8$, the second diagonal is nonzero in some homological degree by (5). Hence $J$ cannot have a full $(2s+2)$-linear resolution in that range.

This does not force a generator of $J$ in degree $2s+3$. It also does not force a nonzero degree-zero socle class in $(R_0)_{4s-1}$. Positive rank of a polynomial homology module and nonvanishing of its degree-zero piece remain different assertions.

## Dimension of the exact second target

The second compatibility obstruction takes values in

$$
C_1(R_0)_{4s-1}=
\frac{W^*\otimes(R_0)_{4s-1}}{v(R_0)_{4s-2}}.
$$

Equation (3) in polynomial degree zero makes $v:(R_0)_{4s-2}\to W^*\otimes(R_0)_{4s-1}$ injective. Consequently its dimension is fixed on the same coefficient open:

$$
\boxed{
\dim C_1(R_0)_{4s-1}
=N\dim(R_0)_{4s-1}-\dim(R_0)_{4s-2},}
\tag{7}
$$

with both Hilbert values given exactly by (2). No unproved penultimate levelness is needed for this formula.

## Applicability boundary

The inherited [Cartan quotient levelness criterion](../../syk-r-charge-concentration-2/work/20261027-symplectic-quotient-cartan-level.md) assumes lower universal-vector exactness and a full linear dual annihilator resolution. Equations (5)--(6) show that these hypotheses fail for the actual $R_0$ whenever $s\ge8$. Its conclusion therefore cannot be imported into the second-jet argument uniformly in $s$.

This is not a disproof of levelness of $R_0$ or of a particular Cartan quotient, and it does not decide the actual class $[Q]\in C_1(R_0)_{4s-1}$. The second compatibility problem must retain that specific placed class and its coefficient dependence. The exact two-jet reduction supplies such a class; its nonvanishing on every nonzero first-compatible line kernel remains the open separation step.
