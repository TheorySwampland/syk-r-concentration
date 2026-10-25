# Optimized two-block filtration

Date: 2026-10-25. Author: Lacia research team. Status: a strict analytic improvement of the two-block exclusion range, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, numerical rank, parameter enumeration, or numerical optimization was used.

The [two-block theorem](two-block-filtration-secondary-exclusion.md) fixes the generator degree near $p/2$ and obtains every thickness fraction below $1/4$. Moving that generator degree gives the following strict improvement:

$$
\boxed{\alpha=\frac9{16},\qquad \theta_* =\frac{101}{400}>\frac14.}
\tag{1}
$$

The proof supplies exact entropy exponents and rational analytic margins. The existing two-block theorem is used without alteration.

## Statement

Let

$$
q=2p+5,\qquad n=3p+6,\qquad N=2n=3q-3,
\qquad k=2p+1,
\tag{2}
$$

and define

$$
\mathcal K_{H,\eta}=\ker(\eta H^{-1}\eta),
\qquad
\mathscr F_r(U)=(U)^{k-r}\cap\Lambda^kW
\tag{3}
$$

on the middle-isomorphism open for $H\in\Lambda^{2p}W$.

**Theorem.** For every sufficiently large integer $p$, generic actual coefficients at $H=X^p$, for a fixed symplectic $X$, satisfy

$$
\boxed{
\mathcal K_{X^p,\eta}\cap
\mathscr F_{\lfloor101p/400\rfloor}(U)=0
\quad\text{for every ordinary }n\text{-plane }U\subset W.
}
\tag{4}
$$

The same statement holds on a nonempty joint open of full actual pairs $(H,\eta)$. By nesting, it also excludes every smaller filtration depth. The source family is defined using ordinary subspaces and is independent of the auxiliary symplectic form.

## General generator exponent

Let $\mathsf h(x)=-x\log x-(1-x)\log(1-x)$ and put

$$
f(t)=3\mathsf h\!\left(\frac{1+t}{3}\right)
+3\mathsf h\!\left(\frac{1-t}{3}\right),
\qquad 0\le t\le1.
\tag{5}
$$

The derivatives used below are

$$
f'(t)=\log\frac{(2-t)(1-t)}{(1+t)(2+t)},
\tag{6}
$$

$$
f''(t)
=-\frac1{2-t}-\frac1{1-t}-\frac1{1+t}-\frac1{2+t}.
\tag{7}
$$

Thus $f$ decreases strictly, is strictly concave, and $f''$ decreases strictly on $(0,1)$.

Choose fixed real numbers

$$
0<\theta<\alpha,
\qquad\alpha+\theta<1,
\qquad
i=\lfloor\alpha p\rfloor,
\qquad r=\lfloor\theta p\rfloor.
\tag{8}
$$

Use the dimensions and slopes $\lambda,\mu$ of the finite criterion in the two-block theorem. For a source layer with $h/p=s\in[0,\theta]$, their constituent exponents are

$$
\begin{aligned}
p^{-1}\log b_h&=f(1-s)+O(\log p/p),\\
p^{-1}\log d_h&=f(\alpha-s)+O(\log p/p),\\
p^{-1}\log t_h&=f(\alpha+\theta-s)+O(\log p/p),\\
p^{-1}\log c_i&=f(1-\alpha)+O(\log p/p),\\
p^{-1}\log c_f&=f(\theta)+O(\log p/p).
\end{aligned}
\tag{9}
$$

The errors are uniform in the source layer for fixed admissible $\alpha,\theta$, and include all bounded shifts and floors. Concavity makes the source/target ratio in $\lambda$ largest at $s=\theta$. Consequently

$$
\boxed{
\frac1p\log\lambda
=\ell(\alpha,\theta)+O(\log p/p),
\quad
\ell=f(1-\theta)-f\bigl(\max\{1-\alpha,\alpha-\theta\}\bigr).
}
\tag{10}
$$

For the second slope, the two candidate exponents are

$$
f(\alpha-\theta)-f(\theta),
\qquad
f(\alpha)-f(\alpha+\theta).
\tag{11}
$$

The second always dominates throughout (8). Indeed strict concavity and $\alpha>\theta$ give

$$
f(\alpha-\theta)-f(\theta)
\le f(0)-f(\theta)
<f(\theta)-f(2\theta)
<f(\alpha)-f(\alpha+\theta).
\tag{12}
$$

All arguments lie in $[0,1)$ because $2\theta<\alpha+\theta<1$. Hence

$$
\boxed{
\frac1p\log\mu
=m(\alpha,\theta)+O(\log p/p),
\qquad
m=f(\alpha)-f(\alpha+\theta)>0.
}
\tag{13}
$$

In particular, $\mu>1$ eventually. The exact exponent controlling $\lambda\mu$ is

$$
\boxed{
E(\alpha,\theta)
=f(1-\theta)
-f\bigl(\max\{1-\alpha,\alpha-\theta\}\bigr)
+f(\alpha)-f(\alpha+\theta).
}
\tag{14}
$$

The first branch, used below, is

$$
\alpha\le\frac{1+\theta}{2},
\qquad
E=f(1-\theta)-f(1-\alpha)+f(\alpha)-f(\alpha+\theta).
\tag{15}
$$

For $\alpha\ge(1+\theta)/2$, replace $f(1-\alpha)$ by $f(\alpha-\theta)$ in (15). These branch formulas make the generator dependence explicit rather than presupposing $\alpha=1/2$.

## Strict rational improvement

The whole rectangle

$$
\frac12\le\alpha\le\frac9{16},
\qquad
\frac14\le\theta\le\frac{101}{400}
\tag{16}
$$

lies in the first branch (15). At its lower left corner,

$$
E(1/2,1/4)=0,
\qquad
E_\alpha(1/2,1/4)
=2f'(1/2)-f'(3/4)
=\log\frac{77}{125}<0.
\tag{17}
$$

This already proves that moving the generator to the right gives a strict margin at thickness $1/4$. The following explicit bounds quantify a larger rational thickness.

For $x>1$, $\log x>2(x-1)/(x+1)$. Thus

$$
E_\alpha(1/2,1/4)<-\frac{48}{101}.
\tag{18}
$$

Along $\theta=1/4$, the second derivative is

$$
E_{\alpha\alpha}
=-f''(1-\alpha)+f''(\alpha)-f''(\alpha+1/4).
$$

Since $\alpha\ge1/2$ and $f''$ decreases, its first two terms have nonpositive sum. Therefore, throughout the horizontal segment in (16),

$$
\begin{aligned}
E_{\alpha\alpha}
&\le-f''(13/16)\\
&=\frac{16}{19}+\frac{16}{3}+\frac{16}{29}+\frac{16}{45}
<\frac{36}{5}.
\end{aligned}
\tag{19}
$$

Taylor's integral bound with $\alpha-1/2=1/16$ now gives

$$
\begin{aligned}
E(9/16,1/4)
&< -\frac{48}{101}\frac1{16}
+\frac12\frac{36}{5}\frac1{16^2}\\
&=-\frac{1011}{64640}.
\end{aligned}
\tag{20}
$$

Next fix $\alpha=9/16$. On the vertical segment of (16),

$$
E_\theta=-f'(1-\theta)-f'(9/16+\theta)
\le-f'(3/4)-f'(163/200).
$$

The resulting exact logarithmic bound is

$$
E_\theta
\le\log\frac{15\,736\,413}{43\,845}<6.
\tag{21}
$$

For the last strict inequality, the fraction is less than $359$, while $359<(8/3)^6<e^6$; the elementary bound $e>8/3$ follows from its first four series terms and the positive remainder.

Since $101/400-1/4=1/400$, equations (20)--(21) yield

$$
\boxed{
E(9/16,101/400)
<-\frac{1011}{64640}+\frac6{400}
=-\frac{207}{323200}<0.
}
\tag{22}
$$

This is an exact analytic margin, with no numerical evaluation of the entropy function.

## Remaining incidence margin

Negativity of (22) gives $\lambda\mu\to0$ exponentially. To apply the finite theorem, its codimension must also absorb the moving-carrier cost $n^2$.

The uniform generator-slice rank in that theorem is

$$
u_{p,r,i}
=\binom{p+5}{i}\binom{3p+6-r}{2p+5-i}.
\tag{23}
$$

Its entropy exponent for general (8) is

$$
v(\alpha,\theta)
=\mathsf h(\alpha)
+(3-\theta)\mathsf h\!\left(\frac{2-\alpha}{3-\theta}\right).
\tag{24}
$$

At the pair in (1), $3-\theta>5/2$ and $2-\alpha=23/16$. The function $a\mapsto a\mathsf h(b/a)$ increases for fixed $0<b<a$. Moreover $9/16$ and $23/40$ both lie between $1/2$ and $3/5$, where binary entropy decreases. Therefore

$$
v(9/16,101/400)
\ge\frac72\mathsf h(3/5).
\tag{25}
$$

On the other hand,

$$
m(\alpha,\theta)
\le f(0)-f(1)=\log(27/4).
$$

Subtracting gives the strictly positive lower bound

$$
\boxed{
v-m\ge
\frac1{10}\log\frac{2^6 5^{35}}{3^{51}}>0.
}
\tag{26}
$$

Its positivity follows from $5^5>3^7$ and $2^6>3^2$. Hence $u_{p,r,i}/\mu$ grows exponentially.

For all sufficiently large $p$, one has $\mu>1$ and $\lambda\mu<1/2$, so

$$
\kappa=\mu^{-1}-\lambda\ge\frac1{2\mu},
\qquad
\kappa u_{p,r,i}+1>n^2.
\tag{27}
$$

Also $i+r\le p-1$ eventually because $9/16+101/400=163/200<1$. Thus every hypothesis of the finite two-block criterion is met, proving (4), its ordinary-carrier uniformity, and its full-coefficient promotion.

## Scope

The improvement comes from an asymmetric choice of the actual generator coefficient block. It retains the same two-block incidence, including the zero-output branch and every affine contribution from the remaining coefficient blocks.

The rational fraction $101/400$ is a proved endpoint for this choice, not a claimed optimal threshold. Equations (10), (13), and (14) give the reusable general exponents. Near-maximal source thickness and the full secondary kernel remain unresolved.
