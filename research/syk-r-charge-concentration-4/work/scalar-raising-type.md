# Scalar highest tensors with trivial raising or one chain and one line

Date: 2026-11-01. Status: a new uniform actual-witness restriction, pending independent review. At every scalar depth \(s\ge3\), the reducible spin witness excludes all highest raw tensors whose coefficient space has trivial raising action, and excludes the three-dimensional raising type \(2+1\). The regular three-step chain is treated separately in [scalar-three-chain.md](scalar-three-chain.md).

The unit [entry](../ENTRY.md) was reread in full. The fixed witness and complete quotient are those in the [scalar rank-two note](pencil-geometry.md). No finite physical-parameter calculation is used.

## Complete source and actual witness

Put \(d=s-1\), so the scalar source and target are

\[
(A_s)_{s-1}=S_d,
\qquad (A_s)_{s+1}=S_{d+2}/\mathcal H_{d+2},
\qquad S=\mathbb C[x,y,z],\quad \Delta=xz-y^2.
\]

The highest source lines are

\[
\mathbb C\gamma_i,
\qquad \gamma_i=\Delta^i x^{d-2i}.
\tag{1}
\]

Their weights differ by four. The line \(\gamma_0\) has quadratic rank three and exact annihilator \(\langle x^2,xy,xz+2sy^2\rangle\); every \(\gamma_i\), \(i\ge1\), has quadratic rank six. All products divisible by \(\Delta\) survive injectively in the target, by harmonic decomposition.

For \(q=2h+1\), use the actual orthogonal representation

\[
U=R_j\oplus(T\otimes L),
\qquad R_j=\operatorname{Sym}^{2j}\mathbb C^2,
\quad T=\operatorname{Sym}^1\mathbb C^2,
\]

with \(j=2\) for even \(h\), \(j=3\) for odd \(h\), and \(\dim L=h-j\), as in [pencil-geometry.md](pencil-geometry.md). Its invariant form makes

\[
\Omega_*=xF-yH-zE
\tag{2}
\]

an actual alternating net. All blocks of its exterior square are of the types \(\Lambda^2R_j\), \(R_j\otimes T\), and restrictions of \(T\otimes T\), with their complete multiplicities.

The compound coefficients at \(x^2,xy,xz,y^2,yz,z^2\) are

\[
FF,\ -FH,\ -FE,\ HH,\ HE,\ EE.
\tag{3}
\]

Mixed letters denote the symmetric sum on the two factors.

## Trivial raising action in every coefficient rank

Suppose a highest raw tensor has a coefficient space consisting of highest body vectors. In one scalar module these vectors have distinct weights, by (1).

The two highest weights of \(R_j\otimes T\) are \(2j+1,2j-1\); those of \(T\otimes T\) are \(2,0\). Neither representation contains two highest weights differing by a nonzero multiple of four. Thus a nonzero such tensor in either block has coefficient rank one.

For a rank-one coefficient on \(\gamma_i\), \(i\ge1\), all six quadratic outputs are independent, so the auxiliary vector would belong to the common kernel of all coefficients of (2). This common kernel is zero, by the argument in [pencil-geometry.md](pencil-geometry.md). On \(\gamma_0\), the relevant actual rows are

\[
(HH+2sFE)A=HE A=EE A=0.
\tag{4}
\]

On \(R_j\otimes T\), its highest vectors are \(1\) and \(\delta=t_2-t_1\). Put \(n=2j\). The first has \((HH+2sFE)1=n\ne0\); the second has \(HE\delta=n-1\ne0\). On \(T\otimes T\), the highest vectors are again \(1,\delta\), and \((HH+2sFE)1=1\), \((HH+2sFE)\delta=-(2s+1)\delta\ne0\). This excludes their rank-one cases.

On \(\Lambda^2R_j\), the highest vectors are

\[
w_k=\delta^k,
\qquad k=1,3,\ldots,n-1,
\quad n=2j\in\{4,6\},
\]

on the standard chart. Put \(p=t_1t_2\). Exact differentiation gives

\[
\begin{aligned}
FEw_k&=-k(n-k+1)\delta^k+2k(k-1)p\delta^{k-2},\\
(HH+2sFE)w_k
&=D_{n,k,s}\delta^k+4k(k-1)(s-1)p\delta^{k-2},\\
D_{n,k,s}&=n(n-2k)-2sk(n-k+1).
\end{aligned}
\tag{5}
\]

Choose the largest body weight among the tensor's nonzero coefficients. If it is \(\gamma_i\), \(i\ge1\), its exclusive highest output forces \(FFw_k=0\), impossible. Therefore the leading body coefficient is \(\gamma_0=x^d\), with auxiliary coefficient \(aw_k\), \(a\ne0\).

At its highest surviving target weight, the only possible other contribution comes from \(\gamma_1=\Delta x^{d-2}\), with auxiliary highest vector proportional to \(w_{k-2}\). Its operator is \(FF\), and

\[
FFw_m=n(n-m)p\delta^m-m(m-1)p^2\delta^{m-2}.
\tag{6}
\]

Thus every possible compensating term is divisible by \(p\). The leading term of (5) is not: for the two actual representations and all \(s\ge3\),

\[
\begin{array}{c|c|c}
n&k&D_{n,k,s}\\\hline
4&1&4(2-2s)\\
4&3&-8-12s\\
6&1&6(4-2s)\\
6&3&-24s\\
6&5&-24-20s.
\end{array}
\tag{7}
\]

Every value is nonzero. Consequently the highest body-weight raw equation cannot vanish. This excludes trivial raising action in every coefficient rank allowed by these blocks. The finite table (7) is the complete decomposition of the fixed spin-two/spin-three auxiliary representation with arbitrary multiplicities, not a list of physical \((q,N)\) rank computations.

## The scalar raising type two plus one

Let a Borel-stable coefficient three-space have one raising chain and an independent highest line. Write a highest tensor as

\[
a=A\otimes\gamma+B\otimes\beta+C\otimes\eta,
\]

\[
E_B\gamma=0,\qquad E_B\beta=\gamma,
\qquad E_B\eta=0,
\tag{8}
\]

with three independent body coefficients. Then \(R B=R C=0\), \(R A=-B\), where \(R=E_1+E_2\).

If \(\gamma=\gamma_i\), its successor is uniquely

\[
\beta=\Delta^i x^{d-2i-1}y,
\]

because there is no highest scalar line at weight two below \(\gamma_i\). The independent highest line is \(\eta=\gamma_l\), \(l\ne i\). The auxiliary highest weight difference is

\[
\operatorname{wt}(C)-\operatorname{wt}(B)=4(l-i)-2.
\tag{9}
\]

On \(\Lambda^2R_j\), all highest weight differences are divisible by four, so (9) is impossible. On \(R_j\otimes T\), (9) forces \(l=i+1\), with \(B\) in the lower highest line and \(C\) in the upper one. The actual coefficient equations are therefore

\[
B=b(t_2-t_1),\qquad
A=-b t_1(t_2-t_1),\qquad C=c,
\quad b,c\ne0.
\tag{10}
\]

On \(T\otimes T\), the same weight constraint would make \(B\) its invariant highest vector \(t_2-t_1\). That vector has no raising preimage, so \(R A=-B\) is impossible.

In the remaining mixed block, if \(i\ge1\), the highest body output \(x^2\gamma_i\) survives and is exclusive. Its coefficient is \(FF A\), but (10) gives

\[
FF A=b(n-2)t_1^3t_2\ne0,
\qquad n=2j\in\{4,6\}.
\]

Thus only \(i=0\) remains. Its complete body three-space is

\[
\alpha=x^{s-1},\qquad
\beta=x^{s-2}y,\qquad
\eta=\Delta x^{s-3}.
\tag{11}
\]

All six outputs of \(\eta\) are independent. From the full harmonic relations, as already derived in [pencil-geometry.md](pencil-geometry.md), set

\[
a_s=\frac{4(s-1)(s+1)}{4s^2-1},
\qquad b_s=\frac{4(s-1)(s-2)}{4s^2-1}.
\]

Then

\[
z^2\alpha=a_s xz\eta+b_s y^2\eta,
\qquad yz\beta=(a_s-1)xz\eta+b_s y^2\eta.
\tag{12}
\]

All other \(\alpha,\beta\) outputs lie at different target weights from \(xz\eta,y^2\eta\). The output \(z^2\beta\) also has a different weight, whether it is independent of \(S_2\eta\) or lies in it at \(s=3\).

For (10),

\[
EE A=-b,\qquad HE B=b(n-1),\qquad FE C=0.
\]

The coefficient of the independent target vector \(xz\eta\) in the actual raw equation is therefore

\[
\begin{aligned}
a_s EE A+(a_s-1)HE B-FE C
&=b\bigl((n-2)a_s-(n-1)\bigr)\\
&=\boxed{-b\left(1+\frac{3(n-2)}{4s^2-1}\right)\ne0.}
\end{aligned}
\tag{13}
\]

This excludes the last scalar raising type \(2+1\), uniformly for every \(s\ge3\).

## Projection and remaining condition

All calculations use blocks of one actual reducible net, and include every auxiliary multiplicity. Applying the argument to each block retains the full source tensor, with coefficient-rank drops included. The conclusions here concern the indicated highest raising types; they do not alone prove emptiness of the complete rank-at-most-three kernel incidence.

That complete incidence also includes one- and two-dimensional coefficient spaces and the regular three-step chain. The [companion three-chain note](scalar-three-chain.md) treats those remaining cases, including polynomial kernels when a common \(\Delta\) factor is present. Only after all these types are excluded at one actual witness can proper projection give the desired generic scalar rank-three exclusion.

The scalar channel is still a raw body decomposition. No eta-cycle projection or full RC conclusion is implicit in these raising-type restrictions.
