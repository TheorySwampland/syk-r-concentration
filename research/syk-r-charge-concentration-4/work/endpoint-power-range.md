# Exact endpoint rank and a full centered-power strip

Date: 2026-11-15. Status: the exact endpoint evaluation minimum, improved seed, and simultaneous centered-power region below have complete derivations, pending independent review. They sharpen the earlier endpoint seed while retaining its full target-boundary space. They do not establish endpoint injection in unrestricted dimension or RC.

The [entry](../ENTRY.md) was reread in full. Inputs are the complete branching calculation in [primitive-highest-evaluation-rank.md](primitive-highest-evaluation-rank.md), the earlier [endpoint preimage argument](endpoint-power-response.md), and the widened [target-boundary extension](target-boundary-extension.md). No finite physical instance or numerical rank calculation is used.

## Actual endpoint quotient

Let

$$
q=2h+1,\qquad 1\le b\le h,\qquad
\dim W=q+2b=2n+1,\qquad n=h+b.
$$

Fix a maximal-rank quadratic $\beta$, and split $W=\mathbb Cz\oplus Z$ with $Z$ symplectic of dimension $2n$ and $\beta=\omega$. Write $L=\omega\wedge-$ and put

$$
R=h-1,\qquad k=b+1=n-R.
$$

The ambient map $\beta^h:\Lambda^bW\to\Lambda^{b+q-1}W$ is injective. Its actual quotient is

$$
\boxed{
\Lambda^{b+q-1}W/(\beta^h\Lambda^bW)
\simeq z\,L^R P^kZ.
}
\tag{1}
$$

Indeed the nonradical symplectic component is a middle Lefschetz isomorphism. The radical component misses exactly the highest primitive string shown in (1).

Write $c=c_0+zc_1$, with coefficient degrees $q,q-1$, and write a possible incoming boundary coefficient as $u=u_0+zu_1$, with degrees $b-1,b-2$. After removing $z$, its quotient evaluation is

$$
F_c(u_0,u_1)=\pi(c_1u_0-c_0u_1)
\in L^R P^kZ,
\tag{2}
$$

where $\pi$ is the actual Lefschetz projection in degree $b+q-2$. Its full source dimension is

$$
D=\binom{q+2b}{b-1}.
$$

Thus the source is the complete incoming degree-$b-1$ exterior space, not a cohomology projection or a selected source type.

## Exact evaluation minimum

The symplectic decomposition of the source in (2) is multiplicity free. Its highest lines have the form

$$
L^je_1\cdots e_s,\qquad
s=b-1-2j\quad\text{or}\quad s=b-2-2j.
\tag{3}
$$

The adjoint evaluation on $L^R\phi$, $\phi\in P^kZ$, is a nonzero scalar multiple of

$$
I_sL^{R-j}\phi.
\tag{4}
$$

Its output degree is $q-1$ in the first family and $q$ in the second:

$$
k+2(R-j)-s=q-1\quad\text{or}\quad q.
$$

These are exactly the original coefficient degrees in (2).

Since $b\le h$,

$$
R-j-s=h-b+j\ge0
$$

in the first family, and is one larger in the second. Thus the complete branching sum from the cited rank theorem has no fold in either family. To display the collapse explicitly, set $M=n-s$. Its formula becomes

$$
\begin{aligned}
\operatorname{rank}(I_sL^{R-j}|_{P^kZ})
&=\sum_{A=0}^s\binom sA
\left[
\binom{2M}{k-s+A}
-\binom{2M}{k-s-A-2}
\right]\\
&=\binom{2n-s}{k}-\binom{2n-s}{k-s-2}
=:\rho_s.
\end{aligned}
\tag{5}
$$

The final equality is Vandermonde summation. The complete branching proof applies here because its derivation depends on $n,k,R=n-k,j,s$; the particular source degrees of the earlier seed enter only when choosing its highest lines.

For fixed $n,k$, $\rho_s$ is nonincreasing in $s$: it is the rank of $I_sL^{n-k}$, and $I_{s+1}$ applies one further coefficient contraction. The largest $s$ in (3) is $b-1$, attained at the first-family decomposable isotropic line. The closed symplectic-invariant evaluation-rank loci therefore give the exact uniform minimum

$$
\boxed{
\rho=
\min_{u\ne0}\operatorname{rank}[c\mapsto F_c(u)]
=\binom{q+b}{b+1}-1.
}
\tag{6}
$$

For $b=1$ the source is one-dimensional, and the same formula follows directly from the nonzero projection onto $P^2Z$; it does not need the higher-power branching argument.

## Sharp fixed-source incidence criterion

Projective source incidence now proves

$$
\boxed{
1\le b\le h,\qquad
\binom{q+b}{b+1}-1\ge\binom{q+2b}{b-1}
\quad\Longrightarrow\quad
\beta^h:H_c^b\hookrightarrow H_c^{b+q-1}
}
\tag{7}
$$

for full generic $c$, with the maximal-rank $\beta$ fixed. Indeed the left side is the coefficient codimension at every nonzero source, and the projective source dimension is $D-1$.

The complete target-boundary argument is unchanged: (7) makes (2) injective. If a cycle $\alpha\in\Lambda^bW$ has $\beta^h\alpha=cu$, its image under (2) vanishes, so $u=0$. Ambient Lefschetz injection then gives $\alpha=0$. Since $b<q$, there is no incoming source boundary. Thus (7) concerns actual cohomological injection, not only the ambient multiplication block.

This exact criterion improves the earlier estimate obtained by subtracting the entire target image from the unprojected evaluation rank.

## The range \(q\ge b^2\)

For $b\ge2$ and odd $q\ge b^2$, the hypothesis $b\le h$ holds: it is immediate for $b\ge3$, and oddness gives $q\ge5$ when $b=2$. Put

$$
A=\rho+1=\binom{q+b}{b+1}.
$$

The exact product identity is

$$
\frac AD=
\frac{q(q+1)}{b(b+1)}
\prod_{j=2}^b\frac{q+j}{q+b+j}.
$$

Since $\log(1+x)<x$ for positive $x$,

$$
\begin{aligned}
\frac AD
&>
\frac{q(q+1)}{b(b+1)}
\exp\!\left(-\frac{b(b-1)}{q+2}\right)\\
&>
\frac{b(b^2+1)}{3(b+1)}
\ge\frac{10}{9}.
\end{aligned}
\tag{8}
$$

The exponent magnitude is less than one, and $e^{-1}>1/3$. The last inequality is exactly
$(b-2)(3b^2+6b+5)\ge0$ after clearing positive denominators.

Also $q+2b$ is odd and at least eight, hence at least nine. Every nontrivial binomial coefficient in that row is at least its row index, so $D\ge9$. Therefore $A>10D/9\ge D+1$, and in fact $\rho>D$. This proves the uniform positive seed

$$
\boxed{
q\ge b^2,\quad b\ge2,\quad q\text{ odd}
\quad\Longrightarrow\quad
\beta^{(q-1)/2}:H_c^b\hookrightarrow H_c^{b+q-1}
\text{ for generic }c\text{ on }\dim W=q+2b.
}
\tag{9}
$$

The case $b=1$ holds for every odd $q\ge3$ by the direct seed. This improves the previous sufficient condition $q+1\ge4b^2$. Strictness in (8) includes the equality $q=b^2$ whenever it is allowed.

## A simultaneous full-power strip

Fix odd $q=2h+1\ge5$ and put

$$
B=\lfloor\sqrt q\rfloor,\qquad p=h+b.
$$

For every $1\le b\le B$, the endpoint seed (9) and the direct $b=1$ case provide power $a=h$. The widened three-neighbor extension then proves, on one nonempty full coefficient open for a fixed maximal-rank quadratic,

$$
\boxed{
\begin{array}{ll}
1\le b\le B:&
\beta^a:H_c^{h+b-a}\hookrightarrow H_c^{h+b+a}
\quad(1\le a\le h),\\[2pt]
b=B+1:&
\beta^a:H_c^{h+b-a}\hookrightarrow H_c^{h+b+a}
\quad(1\le a\le h-1),
\end{array}}
\tag{10}
$$

where $\dim W=q+2b$.

Here is the induction with its actual hypotheses. At $b=1$, each lower power $1\le a\le h-1$ is ambient Lefschetz injection, and its target degree is at most $q-1$, so it has no incoming $c$ boundary. Power $h$ is the endpoint seed. At the next $b$, quotient by the added two-plane. For every $1\le a\le h-1$, the previous value of $b$ supplies one common quadratic with all three centered powers $a-1,a,a+1$ injective; power zero is the identity. The target-boundary extension applies through $a=h-1$. If the new $b\le B$, intersect its open with the new endpoint seed to recover all powers up to $h$.

All quadratics can be required to have maximal exterior rank. The finite conditions are nonempty opens in the same actual coefficient spaces; after conjugating a maximal quadratic to any one fixed standard form, their intersections remain nonempty. Thus the induction does not use different favorable coefficient choices for the three lower powers.

The quotient concentration used by the extension is already available before the first possible failure. In particular $q+2(B+1)<3q+3$ for $q\ge5$, and the inherited [first-failure theorem](../../syk-r-charge-concentration-3/output/RESULT.md#first-failure-and-actual-induction) excludes any generic RC failure below $3q+3$. No unrestricted RC hypothesis is being inserted into (10).

One may continue down the power diagonal after $b=B+1$. The same induction gives the compact region

$$
\boxed{
a\ge1,\quad b\ge1,\quad a\le h,\quad a+b\le h+B
\quad\Longrightarrow\quad
\beta^a:H_c^{h+b-a}\hookrightarrow H_c^{h+b+a}
\text{ generically on }\dim W=q+2b.
}
\tag{11}
$$

For $b>B$, the largest allowed power is at most $h-1$, so every new step remains within the proved target-boundary range. All needed body dimensions are still at most $2q+2B-3<3q+3$.

## Remaining endpoint

The seed (9) and region (11) supply actual injections in an unbounded parameter family. They do not cover all endpoint degrees $b$. At the missing endpoint power $a=h$, the transferred target has a genuine incoming differential. Its primitive correction and the exact pure two-variable response remain those in [endpoint-power-response.md](endpoint-power-response.md). Neither the exact evaluation rank nor the improved seed removes that unrestricted boundary problem.
