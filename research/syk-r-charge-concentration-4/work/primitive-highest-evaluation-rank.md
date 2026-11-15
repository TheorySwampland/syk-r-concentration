# The exact primitive evaluation rank at every highest source

Date: 2026-11-15. Status: the complete branching rank, its collapsed binomial formula, and the exact uniform minimum below have algebraic derivations, pending independent review. They sharpen the evaluation estimate used by the symplectic-power seed without enlarging its coefficient or target space. No new concentration range is asserted here.

The [entry](../ENTRY.md) was read in full. The actual primitive quotient and evaluation map are those in [the symplectic-power seed](symplectic-power-seed.md). The calculation retains every primitive component of its adjoint, rather than only the component containing all selected isotropic vectors. No finite physical parameter enumeration or numerical rank is used. The Markdown style skill is applied to this note.

## The actual adjoint at a highest source

Let $a\ge2$, $n\ge a+1$, and let $Z$ be symplectic of dimension $2n$, with Lefschetz raising and contraction operators $L,\Lambda$. Put

$$
R=a-1,\qquad k=n-a+1=n-R.
$$

The coefficient evaluation at a nonzero source of the seed has target $L^RP^kZ$. At a symplectic highest line its source is

$$
b=L^j e_1\cdots e_s,\qquad
s=a+1-2j\quad\text{or}\quad s=a-2j,
\tag{1}
$$

in the first or second summand of the literal source $\Lambda^{a+1}Z\oplus\Lambda^aZ$. Every occurring $j$ satisfies $0\le j\le R$. If $I_s$ extracts the coefficient of $e_1\cdots e_s$, its adjoint evaluation on $L^R\phi$, $\phi\in P^kZ$, is a nonzero scalar multiple of

$$
\boxed{\mathcal A_{j,s}\phi=I_s L^{R-j}\phi.}
\tag{2}
$$

Indeed $\Lambda^jL^R\phi=j!R!/(R-j)!\,L^{R-j}\phi$. The output degrees in (2) are exactly $n-2$ and $n-1$ for the two alternatives in (1), respectively. Thus the rank in (2) is the rank of the original evaluation map, with its original coefficient space.

## Complete branching before contraction

Split

$$
Z=(E\oplus F)\oplus X,\qquad
E=\langle e_1,\ldots,e_s\rangle,\quad
F=\langle f_1,\ldots,f_s\rangle,\quad
\dim X=2M,\quad M=n-s.
$$

The pairs $(e_i,f_i)$ are symplectic, and $L=L_E+L_X$. Write $r=R-j$.

The primitive branching under $\operatorname{Sp}(E\oplus F)\times\operatorname{Sp}(X)$ follows by tensoring the two Lefschetz strings. A pair of primitive degrees $p,q$ contributes to $P^kZ$ precisely when

$$
k=p+q+2v,\qquad
0\le v\le\min(s-p,M-q).
\tag{3}
$$

Its multiplicity is one. This is the ordinary tensor-product decomposition of the two finite Lefschetz $\mathfrak{sl}_2$ modules; the primitive vector is displayed explicitly below.

The contraction $I_s$ has a further exact selection rule. A target with $F$-degree $A$ transforms under $\operatorname{GL}(E)$, after its determinant twist, as

$$
\det E\otimes\Lambda^A F\simeq\Lambda^{s-A}E.
$$

Only $p=s-A$ in (3) can supply that representation. To see this without discarding another branch, decompose

$$
\Lambda^p(E\oplus F)
=\bigoplus_{i+f=p}\Lambda^iE\otimes\Lambda^fE^*.
$$

The type $\Lambda^wE$ occurs once exactly when $p-w$ is a nonnegative even integer: it is the full contraction of $f=(p-w)/2$ dual factors. This multiplicity is also obtained from the unique exterior product map $\Lambda^wE\otimes\Lambda^fE\to\Lambda^{w+f}E$. Since $p\le s$, the degree bounds introduce no extra occurrence. Passing from $\Lambda^p$ to its primitive summand subtracts the identical occurrence in $L_E\Lambda^{p-2}$ unless $p=w$. Consequently

$$
\boxed{\operatorname{Hom}_{\operatorname{GL}(E)}
(\Lambda^wE,P^p(E\oplus F))=
\begin{cases}\mathbb C,&p=w,\\0,&p\ne w.\end{cases}}
\tag{4}
$$

Every other $\operatorname{GL}(E)$ type is killed by the extraction map. This is a selection in the full domain, not a chosen smaller test subspace.

Fix $A=0,\ldots,s$, set $p=s-A$, and let $\psi_E=e_I$ be a basis vector of $\Lambda^pE$, with $\psi_X\in P^qX$. The associated Lefschetz lengths are

$$
A=s-p,\qquad B=M-q.
$$

Equation (3) gives

$$
\boxed{q=M+A-R-2v,\qquad B=R-A+2v.}
\tag{5}
$$

The full primitive vector in this component is

$$
\phi_v=\sum_{i=0}^v c_i
L_E^i\psi_E\otimes L_X^{v-i}\psi_X,
\qquad
c_i=(-1)^i\binom vi
\frac{(B-v+1)_i}{A_{\underline i}}.
\tag{6}
$$

The rising and falling factorial conventions are indicated by the notation. The recurrence

$$
c_{i+1}(i+1)(A-i)
+c_i(v-i)(B-v+i+1)=0
$$

proves directly that $(\Lambda_E+\Lambda_X)\phi_v=0$. The inequalities in (3) make every denominator in (6) nonzero.

## Exact coefficient of the surviving top string

After applying $L^r$ to (6), extraction of every $e_i$ keeps only the term with $E$-string power $A$. Its scalar coefficient is

$$
C_{A,v}(r)=\sum_{i=0}^v c_i\binom r{A-i}.
$$

The complete finite sum is

$$
\boxed{
C_{A,v}(r)
=\frac{(-1)^v}{A!}\,
r_{\underline{A-v}}\,(R-r+1)_v.
}
\tag{7}
$$

For a direct evaluation, first take an integer $r\ge A$ and factor $\binom rA$ from the sum. The remaining expression is

$$
{}_2F_1\!\left(
\begin{matrix}-v,B-v+1\\r-A+1\end{matrix};1
\right)
=\frac{(r-A-B+v)_v}{(r-A+1)_v}.
$$

The finite Vandermonde identity follows by coefficient extraction from binomial expansions. Using $A+B-2v=R$ gives (7). Both sides are polynomials in $r$ of degree at most $A$, so the identity holds at every nonnegative integer $r$, including the actual $r=R-j$.

Since $0\le r\le R$, the last factor in (7) is positive and nonzero. Thus the coefficient is nonzero exactly when

$$
\boxed{v+r\ge A.}
\tag{8}
$$

The corresponding output is a nonzero scalar multiple of

$$
f_{I^c}\otimes L_X^{r+v-A}\psi_X.
\tag{9}
$$

Its $X$-string power is nonnegative by (8) and at most $B$, since $B-(r+v-A)=j+v\ge0$. Hence (9) is injective on the full primitive factor $P^qX$. The $\binom sA$ choices of $I$ remain independent. Different $A$ or different $q$ give different exterior or primitive output components, so their ranks add without overlap.

## Full rank and its binomial collapse

Write

$$
p_M(q)=\binom{2M}{q}-\binom{2M}{q-2}
\qquad(0\le q\le M),
$$

with the usual zero convention outside the exterior-degree range. Combining (3), (5), and (8) gives the exact rank

$$
\boxed{
\operatorname{rank}\mathcal A_{j,s}
=\sum_{A=0}^s\binom sA
\sum_{v=\max(0,A-R+j)}^{\min(A,\lfloor(M+A-R)/2\rfloor)}
p_M(M+A-R-2v).
}
\tag{10}
$$

An empty inner sum is zero. Every summand in (10) is an actual independent adjoint image, and (4) shows that no other domain type can contribute.

The inner primitive sum telescopes. In particular

$$
\boxed{
\operatorname{rank}\mathcal A_{j,s}
=\sum_{A=0}^s\binom sA
\left[
\binom{2M}{M-j-|A-(R-j)|}
-\binom{2M}{M-A-R-2}
\right].
}
\tag{11}
$$

The binomial convention makes (11) valid at all boundary values, including absent primitive factors.

Define

$$
\boxed{\rho_s(n,k)=
\binom{2n-s}{k}-\binom{2n-s}{k-s-2}.}
\tag{12}
$$

For $j=0$, the absolute value in (11) can be removed by $\binom{2M}{M+t}=\binom{2M}{M-t}$. Vandermonde summation then gives $\operatorname{rank}\mathcal A_{0,s}=\rho_s(n,k)$.

For the first family in (1), $s=a+1-2j=R+2-2j$. If $j\ge2$, then $R-j\ge s$, so the absolute value never changes sign on $0\le A\le s$. The same Vandermonde sum again gives $\rho_s(n,k)$. For the second family, $s=R+1-2j$, and the same argument works whenever $j\ge1$.

There is exactly one exception: the first family at $j=1$, $s=a-1=R$. Here only the last term $A=s$ crosses the fold. Since $M=n-s=k$, its loss is

$$
p_k(k)=\dim P^k(\mathbb C^{2k})
=\binom{2k}{k}-\binom{2k}{k-2}.
$$

Thus every highest-line evaluation rank is explicitly

$$
\boxed{
\operatorname{rank}\mathcal A_{j,s}
=
\begin{cases}
\rho_{a-1}(n,k)-p_k(k),&
\text{first family},\ j=1,\ s=a-1,\\
\rho_s(n,k),&\text{all other highest lines}.
\end{cases}}
\tag{13}
$$

The exceptional loss is a genuine complete branch effect, rather than a failure of the rank construction.

## The exact uniform minimum

For fixed $n,k$, the rank $\rho_s(n,k)$ is nonincreasing with $s$. Indeed it is the rank of $I_sL^{n-k}:P^kZ\to\Lambda Z$, and $I_{s+1}$ is one further coefficient contraction after $I_s$. All nonexceptional ranks in (13) are therefore at least $\rho_{a+1}(n,k)$.

The exceptional rank has the same lower bound. Here write $s=a-1$, $n=k+s$, and let

$$
F_s(k)=\rho_s(k+s,k)-\rho_{s+2}(k+s,k).
$$

Putting $N=2k+s-2$, Pascal's identity gives

$$
F_s(k)=2\binom N{k-1}+\binom N{k-2}
-\binom N{k-s-2}-2\binom N{k-s-3}.
\tag{14}
$$

Expanding $F_{s+1}$ to the same upper index $N$ yields

$$
\begin{aligned}
F_{s+1}(k)-F_s(k)
={}&2\binom N{k-2}+\binom N{k-3}
+\binom N{k-s-2}+\binom N{k-s-3}\\
&-3\binom N{k-s-4}-2\binom N{k-s-5}\ge0.
\end{aligned}
\tag{15}
$$

Every one of the five positive terms, counted with multiplicity, has a lower index at least that of every negative term, and all these indices lie below the binomial midpoint. Terms with negative lower index are zero. This proves the inequality in (15) for every $s\ge1$.

At the symbolic base $s=1$,

$$
F_1(k)-p_k(k)
=2\left[
\binom{2k-1}{k-2}-\binom{2k-1}{k-4}
\right]\ge0.
\tag{16}
$$

Equations (15)–(16) give $F_s(k)\ge p_k(k)$, exactly the exceptional comparison required in (13). This minimum argument was developed jointly with the parent seed branch; it uses no finite parameter checks.

The coefficient-evaluation rank loci are closed and symplectic invariant in the projective source. The multiplicity-free highest-line reduction in the seed note therefore applies to the exact ranks (13). The first-family line with $j=0$, $s=a+1$ attains the minimum, so the result is sharp:

$$
\boxed{
\min_{0\ne b\in\Lambda^{a+1}Z\oplus\Lambda^aZ}
\operatorname{rank}\bigl[(c_0,c_1)\mapsto
\pi(c_1b_0-c_0b_1)\bigr]
=\rho_{a+1}(n,n-a+1).
}
\tag{17}
$$

Equivalently, the exact uniform minimum is

$$
\boxed{
\binom{2n-a-1}{n-2}
-\binom{2n-a-1}{n-2a-2}.
}
\tag{18}
$$

This replaces the earlier lower bound obtained by retaining only $\phi=e_1\cdots e_s\psi$. Passage from (18) to a stronger generic seed still requires comparing it with the full projective source dimension, or using a sharper source-stratum argument when that direct comparison is insufficient. No such incidence conclusion is substituted for the rank computation here.
