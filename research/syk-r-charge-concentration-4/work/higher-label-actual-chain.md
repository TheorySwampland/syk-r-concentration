# Actual spin rows close the seven shadow three step chain

Date: 2026-11-01. Status: the two actual-net contradictions below have complete symbolic derivations. They close the remaining label-four boundary of the small-shadow three-step body analysis. The derivation uses its established body reductions as input and does not independently review them. No eta injection or generic RC conclusion is asserted here.

The [entry](../ENTRY.md) was read in full. The input is the full body reduction in [higher-label-three-space.md](higher-label-three-space.md), through its equations (7), (13), (14), (18) and (19). Those reductions use the binary null window through degree three and remain valid for every $c\ge2$. The argument here does not require injection of the fourth binary power.

## Exact body input

Let $n=2h\ge8$ and use the one actual alternating spin net

$$
\Omega_*=xF-yH-zE
\quad\text{on}\quad U=\operatorname{Sym}^n\mathbb C^2.
$$

Retain a complete body coefficient chain

$$
E_B\gamma=0,\qquad E_B\beta=\gamma,
\qquad E_B\theta=\beta,
\qquad x\gamma=0,
\qquad x\beta=a\,y\gamma,
\qquad a\ne0.
\tag{1}
$$

Assume its full quadratic shadow has dimension at most seven. The first two coefficients then have the exact six-dimensional target basis

$$
t_0=y^2\gamma,\quad t_1=yz\gamma,\quad
t_2=z^2\gamma,\quad
u_0=y^2\beta,\quad u_1=yz\beta,\quad u_2=z^2\beta.
\tag{2}
$$

In particular $u_0$ and $t_1$ are independent even though they have the same weight. Every actual equation below is read in this complete target, not in a selected quotient.

The common-null case $a=0$ was already reduced to the full binary compound gap in the input. We therefore consider exactly the remaining $a\ne0$ case, including $c=2$.

Write an actual tensor as

$$
v=P\otimes\gamma+Q\otimes\beta+R\otimes\theta.
\tag{3}
$$

A nonzero restricted raw kernel is Borel stable, so it contains a highest tensor. Its coefficients satisfy

$$
\mathsf E R=0,\qquad
\mathsf E Q=-R,\qquad
\mathsf E P=-Q,
\qquad\mathsf E=E_1+E_2.
\tag{4}
$$

If $R=0$, the accepted same-net rank-two theorem removes the tensor. Hence $R\ne0$ throughout the following argument.

## Affine auxiliary formula

On the chart $u_1=u_2=1$, put $t_i=v_i/u_i$, $d=t_2-t_1$, $\tau=t_1+t_2$, and $p=t_1t_2$. The actual operators are

$$
E_i=\partial_{t_i},\qquad
F_i=nt_i-t_i^2\partial_{t_i},\qquad
H_i=n-2t_i\partial_{t_i}.
\tag{5}
$$

The auxiliary highest vectors in $\Lambda^2U$ are $d^k$, where $k$ is odd and $1\le k\le n-1$. Their spin is $J=n-k\ge1$. Rescale $R=d^k$. The missing intervening even auxiliary highest spin makes the second equation in (4) unique:

$$
Q=-\frac1{2J}F_{\mathrm{tot}}R
=-\frac12\tau d^k.
\tag{6}
$$

Two exact identities are

$$
\begin{aligned}
HH(\tau d^k)
&=n(n-2k-2)\tau d^k
-4k(k-1)p\tau d^{k-2},\\
FH(d^k)
&=n(n-k)\tau d^k
-2k(k-1)p\tau d^{k-2}.
\end{aligned}
\tag{7}
$$

The terms containing $k(k-1)$ vanish at $k=1$; all expressions are polynomial.

## A vanishing last square

Suppose $z^2\theta=0$. Repeated body raising gives the retained identity

$$
xy\theta=-y^2\beta-\frac{a+1}{2}yz\gamma.
\tag{8}
$$

The only possible additional target vector beyond (2) is at the weight of $\Delta\theta$, two below the weight of $u_0$. Therefore the $u_0=y^2\beta$ row of the actual compound is always the literal equation

$$
HH Q+FH R=0.
\tag{9}
$$

This remains true whether $\Delta\theta$ lies in the six-dimensional target or adds a seventh dimension. It does not use any invariant-pairing rank assumption.

Substituting (6) and (7) gives complete cancellation of the terms involving $p$ and yields

$$
\boxed{
HH Q+FH R=\frac{n(n+2)}2\tau d^k\ne0.
}
\tag{10}
$$

Thus the entire $z^2\theta=0$ branch is excluded. No use of $a=-2/3$, the further cubic body relation, or the fourth-power null-window injection is needed.

## A nonzero last square

Now suppose $z^2\theta\ne0$. It adds a seventh independent target vector to (2). The body reduction gives a scalar $C$ and the full table

$$
\begin{aligned}
x^2\theta&=A_0 t_0,
&A_0&=3(a+1)C+1-a,\\
xy\theta&=B_0 t_1+C u_0,
&B_0&=\frac{(a+2)C+1}{2},\\
xz\theta&=D_0 t_2+C u_1,
&D_0&=\frac{C+a+1}{4},\\
y^2\theta&=F_0 t_2+(C+\tfrac12)u_1,
&F_0&=\frac{2C+1-a}{8},\\
yz\theta&=G_0u_2,
&G_0&=\frac{3C+2}{4},
\end{aligned}
\tag{11}
$$

together with the degree-three compatibility

$$
\boxed{(2a+3)C=a-1.}
\tag{12}
$$

The independent seven raw rows are

$$
\begin{aligned}
HH P-aFH Q+A_0FF R&=0,\\
HE P-aFE Q-B_0FH R&=0,\\
EE P-D_0FE R+F_0HH R&=0,\\
HH Q-CFH R&=0,\\
HE Q-CFE R+(C+\tfrac12)HH R&=0,\\
EE Q+G_0HE R&=0,\\
EE R&=0.
\end{aligned}
\tag{13}
$$

The last row and the actual highest-vector formula force $k=1$, so $R=d$ and $Q=-\tau d/2$. The complete solution of the remaining raising equation in (4) is

$$
P=\frac18\tau^2d+L d^3
\tag{14}
$$

for some scalar $L$. This keeps the homogeneous auxiliary highest component of spin $n-3$; it has not been deleted.

The fourth row of (13) gives

$$
-\frac{n(n-4)}2\tau d-Cn(n-1)\tau d=0,
\qquad
\boxed{C=-\frac{n-4}{2(n-1)}.}
\tag{15}
$$

Compatibility (12), whose denominator $1-2C=(2n-5)/(n-1)$ is nonzero, then forces

$$
\boxed{a=\frac{10-n}{2(2n-5)}.}
\tag{16}
$$

At $n=10$ this already contradicts $a\ne0$. The calculation below excludes the remaining values without a separate case analysis.

The third row of (13), using $FE d=-nd$ and $HHd=n(n-2)d$, fixes the retained homogeneous component:

$$
\boxed{
L=\frac{2Cn^2-2Cn-an^2+4an+n^2+2}{48}.
}
\tag{17}
$$

Substitute (14)–(17) into the first raw row. Direct application of the literal operators (5) gives

$$
\boxed{
HH P-aFH Q+A_0FF R
=\frac{n^2(n-4)(n-2)(n+2)}{96(2n-5)}d^3\ne0
\qquad(n\ge8).
}
\tag{18}
$$

For traceability, before imposing (15), the second row after substituting (17) equals

$$
-\frac{n(a+1)}4\tau d\,
\bigl(2C(n-1)+n-4\bigr),
$$

so it introduces no unretained condition into (18). The nonzero remainder is an actual first-row component and is unaffected by the remaining raw rows. Equation (18) contradicts the kernel assumption.

## Consequence for label four

Both alternatives for $z^2\theta$ have been excluded using only the complete body reductions through the degree-three null window. These reductions hold at $c=2$, so the fourth-power boundary does not leave a label-four raw source.

The argument is uniform in depth and in every retained multiplicity: it acts on the full coefficient chain and the same three actual matrix entries. Combined with the input's common-null reduction and the separately established raising-type exclusions, it supplies the missing $b=4$ part of the coefficient-rank-at-most-three, quadratic-shadow-at-most-seven actual-net theorem. It does not exclude higher shadows, replace the eta evaluation rank by the quadratic shadow, or remove any later corrected differential.
