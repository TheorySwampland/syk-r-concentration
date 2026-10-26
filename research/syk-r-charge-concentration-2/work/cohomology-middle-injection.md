# Actual cohomology injection to the middle degree

Date: 2026-10-27. Author: Lacia research team.

## Result

For every $p\ge2$, equivalently every odd $q\ge9$, one nonempty open set of actual coefficients has the simultaneous injections on the full boundary quotients

$$
\boxed{
L^k:E^{q+1}/\eta W
\lhook\joinrel\longrightarrow
E^{q+1+2k}/\eta E^{2k+1},
\qquad 1\le k\le\left\lfloor\frac p2\right\rfloor.
}
$$

These assertions do not require the input to be a cycle. Restricting to cycles gives injection on $\mathsf H_\eta^{q+1}$. At the largest depth its target is the middle exterior degree when $p$ is even and one degree below the middle when $p$ is odd.

The proof controls all source components and uses the same actual coefficient in the row and its boundary quotient. It gives a growing cohomological constraint, beyond a fixed number of low-degree annihilator exclusions. It does not prove that the remaining middle pairing is nondegenerate. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Parameter

Let

$$
q=2p+5,\qquad N=6p+12=2n,\qquad n=3p+6,
\qquad K=\left\lfloor\frac p2\right\rfloor,
\qquad p\ge2.
\tag{1}
$$

Fix a symplectic bivector and write $L$ for exterior multiplication by it. Put $E^a=\Lambda^aW$, with $\dim W=N$, and denote primitive exterior spaces by $P^a$. The actual coefficient $\eta$ has odd degree $q$.

**Theorem.** There is a nonempty Zariski-open set in the full coefficient space $E^q$ on which, simultaneously for $1\le k\le K$,

$$
\boxed{
\eta a\in L^kE^{q+1},\quad a\in E^{2k+1}
\quad\Longleftrightarrow\quad
a\in L^kW.
}
\tag{2}
$$

The same assertion holds on a nonempty open of the actual primitive coefficient subspace $P^q$. In particular, the existence of a full-coefficient open is established by a witness inside that subspace; no theorem for generic full coefficients is specialized to a chosen structured family.

For fixed $k$, equation (2) says that the actual row

$$
\mathscr R_{k,\eta}:
E^{2k+1}/L^kW
\longrightarrow
E^{q+2k+1}/L^kE^{q+1},
\qquad [a]\longmapsto[\eta a]
\tag{3}
$$

is injective. The target quotient is fixed by $L$, while its numerator uses the same $\eta$ as in every conclusion below.

## Rank for every source

We first prove (2) at $k=K$. Since $2k\le p$, the target degree is at most the middle:

$$
q+2k+1\le n.
$$

The source and target of (3) therefore have the Lefschetz decompositions

$$
S_k=\bigoplus_{a=1}^{k}L^{k-a}P^{2a+1},
\qquad
Y_k=\bigoplus_{j=0}^{k-1}L^jP^{q+2k+1-2j}.
\tag{4}
$$

Their source dimension is

$$
\sigma_k=\dim S_k=\binom N{2k+1}-N.
\tag{5}
$$

For a fixed nonzero source $s\in S_k$, regard (3) as a linear map in the primitive coefficient:

$$
\mathscr M_s:P^q\longrightarrow Y_k,
\qquad \eta\longmapsto[\eta s].
\tag{6}
$$

We claim the uniform bound

$$
\boxed{
\operatorname{rank}\mathscr M_s\ge R_*:=\dim P_{\mathbb C^{4p+10}}^{2p+5}
\qquad(s\ne0).
}
\tag{7}
$$

For a highest source in the summand indexed by $a$, take

$$
s_a=L^{k-a}x_1\cdots x_{2a+1}.
$$

Split off those $2a+1$ symplectic pairs. Their complementary symplectic space has dimension

$$
N-2(2a+1)\ge N-2(p+1)=4p+10.
$$

Choose inside it a symplectic subspace $U$ of dimension exactly $4p+10$, and restrict the actual coefficient to $P_U^q$. Its degree $q=2p+5$ is the primitive middle degree of $U$.

For every such coefficient, $\eta x_1\cdots x_{2a+1}$ is primitive in $W$, since both factors are primitive on disjoint symplectic summands. Multiplication by the displayed monomial is injective. Its degree is $q+2a+1\le n$, and multiplication by $L^{k-a}$ stays within its Lefschetz string: $k+a\le p$. The product occupies target level $j=k-a<k$ in (4), so it survives the quotient. Thus the coefficient slice has rank $R_*$ at every highest source.

For an arbitrary nonzero $s$, let $a$ be the largest index with a nonzero primitive component. A generic symplectic translate makes its highest-weight coordinate nonzero. A regular dominant one-parameter subgroup then degenerates its projective class to the highest line in that summand: its highest weight strictly dominates every weight in the lower-degree primitive summands. The rank loci of the equivariant family (6) are closed and invariant. Rank cannot increase in this specialization, so the rank at $s$ is at least the rank at the highest source. This proves (7) for every source, including mixtures of primitive degrees.

## Uniform dimension margin

We next prove

$$
\boxed{R_*>\sigma_K\qquad(p\ge2).}
\tag{8}
$$

Put $M=4p+10$ and $t=M/2=2p+5$. At this primitive middle degree,

$$
\begin{aligned}
R_*
&=\binom Mt-\binom M{t-2}\\
&=\binom Mt\frac{2(M+1)}{(t+1)(t+2)}\\
&\ge\frac{4^t}{t^{3/2}}.
\end{aligned}
\tag{9}
$$

The last bound uses two elementary inequalities. First,
$\binom{2t}{t}\ge4^t/(2\sqrt t)$ for $t\ge1$. This follows by induction from the exact ratio $\binom{2t+2}{t+1}/\binom{2t}{t}=4(1-1/[2(t+1)])$ and $1-1/[2(t+1)]>\sqrt{t/(t+1)}$. Second,
$2(2t+1)/[(t+1)(t+2)]\ge2/t$ for $t\ge3$, since $t^2-2t-2\ge0$.

For the source, put $a=p+2$ and $\kappa=6^6/5^5=46656/3125<15$. Then $N=6a$ and $2K+1\le p+1=a-1$. We use the uniform upper bound

$$
\boxed{
\binom{6a}{a}<\frac{\kappa^a}{\sqrt a}.
}
\tag{10}
$$

Here is a self-contained bound proving (10). The ratio $\binom{6a}{a}/\kappa^a$ is the probability of $a$ successes for a binomial variable with $6a$ trials and success probability $1/6$. Fourier inversion and the triangle inequality give

$$
\frac{\binom{6a}{a}}{\kappa^a}
\le\frac1{2\pi}\int_{-\pi}^{\pi}
\left|\frac56+\frac16e^{iu}\right|^{6a}\,du
\le\frac1{2\pi}\int_{-\pi}^{\pi}
\exp\left(-\frac{5a}{3}\sin^2\frac u2\right)du.
$$

For $|u|\le\pi$, concavity of sine gives $\sin(|u|/2)\ge|u|/\pi$. Extending the resulting Gaussian integral to the real line bounds the last expression by
$\sqrt{3\pi/5}/(2\sqrt a)<1/\sqrt a$, proving (10).

Since $\binom{6a}{a-1}=a\binom{6a}{a}/(5a+1)$, binomial unimodality now yields

$$
\sigma_K<\binom N{2K+1}
\le\binom N{p+1}
<\frac{\kappa^{p+2}}{5\sqrt{p+2}}.
$$

Set $b=16/\kappa=3125/2916>16/15$. Combining this estimate with (9), and using $(p+2)/(2p+5)\ge4/9$ for $p\ge2$, gives

$$
\begin{aligned}
\frac{R_*}{\binom N{2K+1}}
&>\frac{5\cdot1024}{\kappa^2}
\frac{\sqrt{p+2}}{(2p+5)^{3/2}}\,b^p\\
&>\frac{2048}{135}\frac{b^p}{2p+5}
>\frac{15b^p}{2p+5}.
\end{aligned}
\tag{11}
$$

The last quantity exceeds one uniformly. Indeed, retaining the terms through degree two in $(1+1/15)^p$ gives

$$
\begin{aligned}
15b^p-(2p+5)
&>15\left(1+\frac p{15}+\frac{p(p-1)}{450}\right)-(2p+5)\\
&=\frac{p^2-31p+300}{30}>0.
\end{aligned}
\tag{12}
$$

The quadratic has positive leading coefficient and discriminant $31^2-4\cdot300=-239<0$. Thus (11) is greater than one for every $p\ge2$, proving (8) without a parameter threshold or any finite exterior instance.

## Incidence and simultaneous depth

Let $D=\dim P^q$. For each nonzero projective source $[s]\in\mathbb P(S_K)$, the condition $\mathscr R_{K,\eta}(s)=0$ imposes at least $R_*$ independent linear conditions on the actual primitive coefficient by (7). The incidence therefore has dimension at most

$$
D-R_*+\sigma_K-1<D.
\tag{13}
$$

Projection to the coefficient space is proper because the source direction is projective. Its image is closed and proper, proving injection at depth $K$ on a nonempty primitive-coefficient open. The same bad incidence is closed for full coefficients, and it misses this primitive witness. Hence its complement is a nonempty open in $E^q$ as well.

Depth $K$ implies every smaller depth on this same open. Suppose $1\le k\le K$ and $\eta a\in L^kE^{q+1}$. Then

$$
\eta L^{K-k}a\in L^KE^{q+1}.
$$

The depth-$K$ assertion gives $L^{K-k}a=L^Kv$ for some $v\in W$. Multiplication by $L^{K-k}$ is injective in degree $2k+1$ by the Lefschetz theorem, so $a=L^kv$. The converse in (2) follows directly by multiplying $\eta v$ by $L^k$. This completes the proof of the theorem.

## Actual cohomology injection

For the odd coefficient, write

$$
\mathsf H_\eta^a
=\ker(\eta:E^a\to E^{a+q})/\eta E^{a-q}.
\tag{14}
$$

Equation (2) gives the exact intersection

$$
\boxed{
\eta E^{2k+1}\cap L^kE^{q+1}=L^k\eta W
\qquad(1\le k\le K).
}
\tag{15}
$$

Since multiplication by $L^k$ is injective on $E^{q+1}$ in this range, it induces an injection even on the full boundary quotients:

$$
E^{q+1}/\eta W
\lhook\joinrel\longrightarrow
E^{q+1+2k}/\eta E^{2k+1}.
\tag{16}
$$

Restricting to cycles proves

$$
\boxed{
L^k:\mathsf H_\eta^{q+1}
\lhook\joinrel\longrightarrow
\mathsf H_\eta^{q+1+2k}
\qquad(1\le k\le\lfloor p/2\rfloor).
}
\tag{17}
$$

Explicitly, if a cycle $d$ satisfies $L^kd=\eta a$, then (2) gives $a=L^kv$. Exterior Lefschetz injection now gives $d=\eta v$, so its class is zero. No ordinary lower-gap assumption is needed for this argument.

At the largest depth, the target is

$$
q+1+2K=
\begin{cases}
n,&p\text{ even},\\
n-1,&p\text{ odd}.
\end{cases}
\tag{18}
$$

In particular, every nonzero extra secondary output class has nonzero successive images through all the powers in (17). This conclusion applies to generic actual coefficients at the fixed symplectic power $H=L^p$; it is not an assertion about a chosen sparse coefficient family or a leading degeneration.

## Remaining pairing

As an application, impose the ordinary lower-gap hypothesis. The exact cohomological identification recorded in [cubic-cohomology-output-injection.md](cubic-cohomology-output-injection.md) identifies the secondary radical with the kernel of

$$
\overline{L^p}:\mathsf H_\eta^{q+1}
\longrightarrow\mathsf H_\eta^{2q-4},
\qquad
\mathfrak b_{L^p}([d],[e])=\int L^pde.
\tag{19}
$$

The injection theorem itself does not require that hypothesis. If $p=2K$ is even, let $J=L^K$ be the injection into middle cohomology. Then

$$
\mathfrak b_{L^p}([d],[e])=\int (J[d])(J[e]).
\tag{20}
$$

The middle cohomology has its nondegenerate symmetric Poincaré pairing, and the remaining radical is exactly the degeneracy of its restriction to $\operatorname{im}J$. Thus the multiplication kernel has been excluded before reaching the middle, while the restricted pairing still needs to be shown nondegenerate.

If $p=2K+1$ is odd, the analogous formula on degree $n-1$ is

$$
\mathfrak b_{L^p}([d],[e])=\int L(J[d])(J[e]).
\tag{21}
$$

No nondegeneracy of this ambient $L$-pairing is asserted. Equations (20)–(21) do not imply nonsingularity merely from injection of $J$.

The theorem therefore supplies a uniform actual cohomological injection over a number of Lefschetz powers growing linearly with $p$. It does not establish the remaining pairing, unconditional residual nondegeneracy, full secondary minimality, or RC.
