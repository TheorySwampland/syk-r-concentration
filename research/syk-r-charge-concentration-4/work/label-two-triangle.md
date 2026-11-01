# The top auxiliary triangle in positive second-label-two depth

Date: 2026-11-01. Status: the complete rank-five-head exclusion below has a uniform derivation, pending independent review. Together with the null-head classification in [spin-top-label-two-resonance.md](spin-top-label-two-resonance.md), it excludes the top auxiliary triangle in every $M_{s,2}$ with $s\ge1$ and $n\ge8$. The proof uses actual quotient rows and treats the short-depth source boundaries separately. It does not extend a binary null window beyond its established range.

The unit [entry](../ENTRY.md) was reread in full. The full module and highest-line classification from [body-label-two.md](body-label-two.md) are accepted inputs. The auxiliary row system is the literal system (4)–(5) of [spin-top-body.md](spin-top-body.md), specialized to its triangle parameter zero. All parameters remain symbolic; no finite physical-parameter enumeration or numerical rank computation is used.

## Complete necessary triangle row

Write $M=M_{s,2}$, $s\ge1$. The critical source is $M_s=S_s\otimes V_2$, with no source relation, and the target is the full quotient of $S_{s+2}\otimes V_2$ by the image of $S_1\otimes V_{2s+4}$. Let

$$
(x+2ty+t^2z)^{s+1}(e+tf)^2=\sum_jt^jR_j.
\tag{1}
$$

Every target relation is a linear combination of $xR_j,yR_j,zR_j$.

Let the body coefficients of a highest triangle source be $\gamma,\beta,\chi$, with

$$
E\gamma=0,\qquad E\beta=\gamma,\qquad E\chi=\beta.
$$

The complete actual row system includes

$$
\begin{aligned}
x^2\gamma&=0,\\
x^2\beta&=-\frac{n-2}{n}xy\gamma,\\
xy\beta&=\frac1n xz\gamma,\\
x^2\chi&=-\frac{n-2}{2n(n-1)}
\bigl(3xz\gamma+(n-4)y^2\gamma\bigr),\\
xy\chi&=\frac{n-4}{2n(n-1)}yz\gamma
-\frac{n-4}{2(n-1)}y^2\beta.
\end{aligned}
\tag{2}
$$

Its final row is $xz\chi+(n-2)y^2\chi=yz\beta-z^2\gamma/n$. It is retained as part of the complete system but is not needed for the contradictions below.

The equation $x^2\gamma=0$ and the accepted highest-line classification leave the null head $\alpha_s=x^se^2$, and the two rank-five heads

$$
\theta_s=x^{s-1}(ye^2-xef),
\tag{3}
$$

$$
\zeta_s=(1+C_s)x^{s-1}ze^2-C_sx^{s-2}y^2e^2
-2x^{s-1}yef+x^sf^2,
\qquad C_s=2(s+1)(s+3),
\tag{4}
$$

where (4) is present for $s\ge2$. This note treats (3)–(4). Their distinct highest weights prevent mixing them inside a fixed highest line.

## Three exact quotient functionals

For polynomial degree $D$, index a weight basis by

$$
\mathcal B_j(D)=
\left\{x^{D-b-c}y^bz^ce^{2-\ell}f^\ell:
b+2c+\ell=j,\quad0\le\ell\le2\right\},
\tag{5}
$$

omitting every monomial with a negative $x$ exponent. Within each basis order first by $\ell$, then by $c$.

For the relevant target weight indices, the full relation matrices have columns $xR_j,yR_{j-1},zR_{j-2}$. In the ordered target bases $\mathcal B_j(s+2)$, they are

$$
\mathcal R_2=
\begin{pmatrix}
2s(s+1)&2(s+1)&0\\
s+1&0&1\\
4(s+1)&2&0\\
1&0&0
\end{pmatrix},
\tag{6}
$$

$$
\mathcal R_3=
\begin{pmatrix}
\frac43s(s-1)(s+1)&2s(s+1)&0\\
2s(s+1)&s+1&2(s+1)\\
4s(s+1)&4(s+1)&0\\
2(s+1)&0&2\\
2(s+1)&1&0
\end{pmatrix},
\tag{7}
$$

$$
\mathcal R_4=
\begin{pmatrix}
\frac23s(s-1)(s-2)(s+1)&\frac43s(s-1)(s+1)&0\\
2s(s-1)(s+1)&2s(s+1)&2s(s+1)\\
\frac12s(s+1)&0&s+1\\
\frac83s(s-1)(s+1)&4s(s+1)&0\\
4s(s+1)&2(s+1)&4(s+1)\\
2s(s+1)&2(s+1)&0\\
s+1&0&1
\end{pmatrix}.
\tag{8}
$$

The following row vectors annihilate all three columns of the corresponding full matrix:

$$
\begin{aligned}
q_2&=\left(\frac1{2(s+1)(s+2)},0,-\frac1{2(s+2)},1\right),\\
q_3&=\left(\frac3{2s(s+1)},-\frac1{s+1},-\frac1{2(s+1)},1,0\right),\\
q_4&=\left(\frac3{4s(s-1)},-\frac1{2s},1,0,0,0,0\right).
\end{aligned}
\tag{9}
$$

Thus each defines a functional on the actual quotient. The first two apply for $s\ge1$; the third is used only for $s\ge2$. A nonzero value of $q_j$ proves that the corresponding actual target vector is nonzero. No complement to the relation space is assumed independently of (1).

## The head $\theta_s$

First take $s\ge2$ and $\gamma=\theta_s$. Write $\beta$ in the complete source basis

$$
\mathcal B_2(s)=
\left(x^{s-2}y^2e^2,
x^{s-1}ze^2,
x^{s-1}yef,
x^sf^2\right)
$$

with coefficients $(a,b,c,d)$. The raising equation gives

$$
2a+2b+c=1,\qquad c+2d=-1.
\tag{10}
$$

Apply $q_2$ to the second row of (2) and $q_3$ to the third. Together with (10), these four necessary equations are nonsingular; their determinant in the displayed order is

$$
-\frac{(s+3)(2s+3)}{s(s+1)(s+2)}.
$$

They force

$$
\boxed{
\begin{aligned}
a&=\frac{s(n-2s-4)}{n(2s+3)},\\
c&=-\frac{2ns^2+5ns+6s+12}{n(s+3)(2s+3)},\\
b&=\frac{1-2a-c}{2},\qquad d=-\frac{1+c}{2}.
\end{aligned}}
\tag{11}
$$

Now suppose $s\ge3$ and write $\chi$ in

$$
\mathcal B_3(s)=
\left(x^{s-3}y^3e^2,
x^{s-2}yze^2,
x^{s-2}y^2ef,
x^{s-1}zef,
x^{s-1}yf^2\right).
$$

The four coefficient equations $E\chi=\beta$, followed by $q_3$ applied to the fourth row of (2), form a nonsingular system with determinant $-3(2s+3)/s$. Put

$$
z_0=\frac{5n-8}{2n(n-1)}.
$$

The unique necessary coefficient vector is the compact expression

$$
\boxed{\chi\longleftrightarrow
(a+z_0-\tfrac12,\ b-z_0,\ c+\tfrac12-z_0,\ z_0,\ d).}
\tag{12}
$$

Apply $q_4$ to the fifth row of (2), moved to the left side. Direct substitution of (11)–(12) gives

$$
\boxed{
-\frac{3(n-2)
\left[ns(2s^2+5s+1)+2(s+1)^2(2s^2+3s-6)\right]}
{8ns(n-1)(s-1)(s+3)(2s+3)}.}
\tag{13}
$$

Every factor in the denominator is positive for $n\ge8,s\ge3$. The bracket is positive: $2s^2+3s-6>0$ already for $s\ge2$. Hence (13) cannot vanish. This excludes the head $\theta_s$ at every $s\ge3$ without using the last raw row.

The two shorter source boundaries are equally decisive.

* At $s=1$, the first monomial in $\mathcal B_2(s)$ is absent. Adjoining a formal coordinate for it only enlarges the necessary linear system. Its unique solution (11) would require the absent coordinate to be

    $$
    a=\frac{n-6}{5n}\ne0.
    $$

    The selected determinant is regular at $s=1$, and both target functionals $q_2,q_3$ remain valid there. Thus no actual middle coefficient exists.

* At $s=2$, the first monomial in $\mathcal B_3(s)$ is absent. The selected system defining (12) is regular, but it forces that coordinate to equal

    $$
    -\frac{3(n^2-2n+8)}{14n(n-1)}\ne0.
    $$

    Thus no actual last coefficient exists.

These are structural source-boundary identities with arbitrary $n$, not separate physical-parameter rank tests. The head $\theta_s$ is excluded for every $s\ge1$.

## The head $\zeta_s$

Take $s\ge3$ and $\gamma=\zeta_s$ from (4). Write $\beta$ in $\mathcal B_3(s)$. Set

$$
z_1=\frac{4(n-1)(s+3)}n,
\qquad v=1+C_s-z_1.
$$

The four raising equations $E\beta=\gamma$, followed by $q_3$ applied to the second row of (2), again have determinant $-3(2s+3)/s$. Their unique necessary solution is

$$
\boxed{\beta\longleftrightarrow
(1-v,\ v,\ -2-z_1,\ z_1,\ 1).}
\tag{14}
$$

Apply $q_4$ to $xy\beta-xz\gamma/n$. The resulting exact residual is

$$
\boxed{
-\frac{
n(s-1)(2s^2+7s+4)+2s(2s^3+7s^2+4s-1)
}{2ns(s-1)}.}
\tag{15}
$$

Both terms of its numerator are positive for $n\ge8,s\ge3$. Therefore the third row of (2) fails before a last coefficient $\chi$ can be chosen.

At $s=2$, the first monomial in $\mathcal B_3(s)$ is absent, while the selected necessary system remains regular. Its forced value from (14) is

$$
1-v=-\frac{2(s+3)(n(s-1)+2)}n\bigg|_{s=2}
=-\frac{10(n+2)}n\ne0.
\tag{16}
$$

Hence this boundary also has no actual middle coefficient. The head $\zeta_s$ is absent at $s=1$ and excluded at every depth where it exists.

## Complete triangle conclusion

**Theorem.** For every $n\ge8$ and every $s\ge1$, the top auxiliary triangle admits no nonzero highest raw three-chain in the full body module $M_{s,2}$.

The rank-five possibilities are excluded by (13)–(16). The remaining null head $\alpha_s$ is covered by the complete coefficient system and final target compatibility in [spin-top-label-two-resonance.md](spin-top-label-two-resonance.md): those equations force $n=4s+8$ and the nonzero auxiliary parameter $(2s+3)/2$, so in particular they exclude the triangle value zero. The accepted highest-line classification exhausts the possible heads once $x^2\gamma=0$ is imposed.

The argument never infers $x\theta_s=0$ from $y^2x\theta_s=0$. In fact $x\theta_s=(s+2)y\alpha_s$, and the latter second product vanishes in the short label-two null window. The quotient functionals above retain precisely the equations that survive this boundary.

The same physical spin/body family still has the separately recorded nontriangle resonances. No generic actual-net rank-three exclusion or generic RC conclusion follows from the triangle theorem alone.
