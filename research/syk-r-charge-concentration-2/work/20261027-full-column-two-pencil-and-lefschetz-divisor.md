# Full column two-pencil transfer and Lefschetz divisor

Date: 2026-10-27. Author: Lacia.

Status: an exact polynomial transfer for an unrestricted even column, the degree and local equation of its hyperplane Lefschetz divisor, and the exact first variation of that divisor at a symplectic power. These results await independent review. They retain the low-degree residual rather than proving its disappearance under column variation.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used. The [fixed-column transfer](actual-fixed-column-low-kernel-and-restricted-torsion-20261027.md) supplies the balanced polynomial exactness and lower principal injection used below.

## Unrestricted even column

Let $q\ge5$ be odd and put

$$
\dim R=3q-2,\qquad R=W\oplus\mathbb Cz,
\qquad \dim W=n=3q-3.
$$

Write the actual coefficients and the universal vector as

$$
D=D_0+z\varepsilon\in\Lambda^{q-3}R,
\qquad \gamma=\beta+z\alpha\in\Lambda^qR,
\qquad x=v+\tau z.
\tag{1}
$$

Here $D_0$ has even degree $q-3$ and $\varepsilon$ has odd degree $q-4$. Assume that $\gamma$ is balanced and that

$$
D_0:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W.
\tag{2}
$$

These conditions hold on a nonempty open of the full pair space: a symplectic power supplies (2), while the established balanced coefficient open supplies the first condition. Define the two actual homogeneous pencils

$$
\boxed{
D_h=\tau D_0-v\varepsilon,
\qquad \beta_h=\tau\beta-v\alpha.
}
\tag{3}
$$

The first pencil is even and the second is odd in exterior degree. In particular, they commute and $\beta_h^2=0$. Let $S=\operatorname{Sym}(R^*)$.

For $m\ge1$, let $\mathcal P_m(D,\gamma)$ be the space of pairs

$$
(h,\xi)\in
(S_m\otimes\Lambda^qW)\oplus
(S_m\otimes\Lambda^{q-3}W)
$$

satisfying all four conditions

$$
\boxed{
D_hh+\beta_h\xi=0,
\qquad \beta_hh=0,
\qquad vh(0,v)=0,
\qquad v\xi(0,v)=0.
}
\tag{4}
$$

The scalar gauge is the actual subspace

$$
\mathcal G_m
=\{(\beta_h f,-D_h f):f\in S_{m-1}\}
\subseteq\mathcal P_m.
\tag{5}
$$

All of (4) is preserved by (5), including both infinity conditions.

## Polynomial transfer

Put $A=H_\gamma^q$, and retain the actual cohomological pencil

$$
\mathcal T_{D,e}
=\ker[S_e\otimes A\xrightarrow{Dx}S_{e+1}\otimes H_\gamma^{2q-2}],
\qquad
(\mathscr K_\gamma)_e
=\ker[S_e\otimes A\xrightarrow{x}S_{e+1}\otimes H_\gamma^{q+1}].
$$

**Theorem.** For every $e\ge1$, there is a canonical isomorphism

$$
\boxed{
\mathcal T_{D,e}/(\mathscr K_\gamma)_e
\cong \mathcal P_{e+1}(D,\gamma)/\mathcal G_{e+1}.
}
\tag{6}
$$

This uses the complete even column (1); no support assumption on $D$ is imposed.

Choose a literal cycle $a\in S_e\otimes\operatorname{Ann}(\gamma)^q$ representing a pencil kernel. The lower principal injection gives a unique

$$
p\in S_{e+1}\otimes\Lambda^{q-2}R,
\qquad Dxa=\gamma p.
$$

Multiplication by $x$, followed by the lower injection, gives $xp=0$. Polynomial vector-Koszul exactness gives $p=xu$ with $u\in S_e\otimes\Lambda^{q-3}R$. Split

$$
a=a_0+za_1,\qquad u=u_0+zu_1,
\qquad h=\tau a_0-va_1,\qquad \xi=\tau u_0-vu_1.
\tag{7}
$$

The last two conditions of (4) are immediate. Since

$$
xa=va_0+zh,\qquad xu=vu_0+z\xi,
$$

the $z$-component of $Dxa=\gamma xu$ is

$$
D_0h+\varepsilon va_0=-\beta\xi+v\alpha u_0.
$$

Multiply by $\tau$ and use $\tau va_0=vh$ and $\tau vu_0=v\xi$. This gives the first equation in (4), with the sign $\varepsilon v=-v\varepsilon$ retained. The literal cycle equation $\gamma a=0$ similarly gives $\beta_hh=0$.

The choice of $u$ modulo an $x$-multiple does not change $\xi$. Replacing $a$ by the incoming boundary $a+\gamma f$ replaces $u$ by $u-Df$, and hence changes the pair by exactly (5).

Conversely, both infinity conditions in (4) give degree-$e$ lifts $a,u$ satisfying (7). Let

$$
F=Dxa-\gamma xu.
$$

The calculation just made gives

$$
\tau F_z=D_hh+\beta_h\xi=0.
$$

Thus $F_z=0$. Also $xF=0$, identically. A form with no $z$-component killed by $v+\tau z$ is zero, since its $z$-component after multiplication is $\tau F$. Therefore $F=0$.

Likewise, $\beta_hh=0$ makes the $z$-component of $\gamma xa$ zero, and $x\gamma xa=0$ then gives $\gamma xa=0$. Hence $x\gamma a=0$. Polynomial Koszul exactness writes

$$
\gamma a=xr,
\qquad r\in S_{e-1}\otimes\Lambda^{2q-1}R.
$$

The balanced inverse $\Gamma^{-1}:\Lambda^{2q-1}R\to\Lambda^{q-1}R$ corrects $a$ to $a+x\Gamma^{-1}r$. The corrected lift is a literal cycle and has the same $xa$ and the same pair (7). This proves surjectivity in (6).

Finally, if the pair is zero after the scalar gauge, then $h=0$ and hence $xa=0$ literally: its $z$-component is zero, and $x(xa)=0$. Conversely, a class in $(\mathscr K_\gamma)_e$ has a representative with $xa=0$ literally, by the established lower injection and scalar correction; then $p=0$ and both entries of (7) vanish. This proves the kernel assertion in (6).

When $\varepsilon=0$, equation (4) gives

$$
h=-\frac{D_0^{-1}(\beta_h\xi)}{\tau}.
$$

Thus (6) recovers the earlier raw homogeneous secondary matrix and its two compatibility conditions. For general $\varepsilon$, inversion must instead use the actual linear pencil $D_h$. Its degeneracy cannot be discarded.

On a further nonempty open of the full pair space, the established symplectic-power witness also promotes the finite-degree statements

$$
D:H_\gamma^{q+1}\twoheadrightarrow(H_\gamma^q)^*,
\qquad H_\gamma^{q+2}=R\ker(D|_{H_\gamma^{q+1}}),
\qquad \mathcal T_{D,1}=0.
$$

Indeed, these are maximal-rank conditions on finite matrices after restricting to the balanced open and trivializing the cohomology pieces and column kernel. Their known simultaneous witness makes their intersection nonempty. This does not assert that every unrestricted $D$ works. On that full open the first remaining vector kernel is

$$
\mathcal U_{D,3}
\cong\mathcal P_3(D,\gamma)/\mathcal G_3,
\qquad \mathcal P_2(D,\gamma)=\mathcal G_2,
$$

by (6) and interior polynomial exactness. Thus the two-pencil presentation retains the same first unresolved degree while enlarging the coefficient family.

## Hyperplane Lefschetz divisor

Let $\mathbb P(R)$ parametrize lines $[x]$ and let

$$
0\longrightarrow\mathcal O(-1)\longrightarrow
R\otimes\mathcal O\longrightarrow\mathcal Q\longrightarrow0
$$

be the universal quotient bundle. The image of $D$ in $\Lambda^{q-3}\mathcal Q$ gives an alternating pairing

$$
\mathcal B_D:
\Lambda^q\mathcal Q\otimes\Lambda^q\mathcal Q
\longrightarrow\det\mathcal Q\cong\mathcal O(1).
\tag{8}
$$

Alternation follows because $q$ is odd. Put

$$
r=\binom nq,
\qquad a=\binom{n-1}{q-1},
\qquad
\mu=\frac r2-a
=\frac{q-3}{6q-6}\binom{3q-3}{q}.
\tag{9}
$$

Here $r$ is even: the symplectic-power witness gives a nondegenerate alternating form on a fiber. The Pfaffian of (8) is a section of

$$
\det(\Lambda^q\mathcal Q)^*\otimes\mathcal O(r/2)
\cong\mathcal O(\mu),
$$

because $\det(\Lambda^q\mathcal Q)=(\det\mathcal Q)^a$. After fixing a volume convention, denote this homogeneous polynomial by $\ell_D(x)$.

**Proposition.** If one quotient $R/\langle x\rangle$ has invertible multiplication by $D$, then $\ell_D$ is a nonzero polynomial of degree $\mu>0$, and

$$
\boxed{
\ell_D(x)=0
\quad\Longleftrightarrow\quad
D:\Lambda^q(R/\langle x\rangle)
\longrightarrow\Lambda^{2q-3}(R/\langle x\rangle)
\text{ is singular}.
}
\tag{10}
$$

In the splitting (1), the exact polynomial identity is

$$
\boxed{
\operatorname{Pf}\!igl(D_h:\Lambda^qW\to\Lambda^{2q-3}W\bigr)
=c\,\tau^a\ell_D(v+\tau z),
}
\tag{11}
$$

where $c\ne0$ depends only on the fixed volume and Pfaffian conventions.

To see the exponent directly, work at a nonzero $v$ and split $W=\mathbb Cv\oplus U$. The alternating matrix of $D_h$ on

$$
\Lambda^qW=(v\Lambda^{q-1}U)\oplus\Lambda^qU
$$

has the form

$$
\begin{pmatrix}
0&\tau C\\
-\tau C^t&B(\tau,v)
\end{pmatrix}.
\tag{12}
$$

The first summand has dimension $a$. Each nonzero Pfaffian matching must pair all of its $a$ indices with the second summand, contributing $\tau^a$. The remaining factor has degree $r/2-a=\mu$. On the chart $\tau\ne0$, the quotient identifies $z$ with $-v/\tau$ and the column with $D_h/\tau$; the determinant-line change is exactly the one in (8)--(9). Hence the remaining factor is $\ell_D$, proving (11). Equivalently, the identity follows by comparing these two local trivializations of the Pfaffian line and then extending the polynomial equality.

For $D=\Omega^{(q-3)/2}$ supported on a symplectic hyperplane $W$, every quotient with $\tau\ne0$ has invertible central multiplication, whereas every quotient with $\tau=0$ is singular. Therefore

$$
\boxed{\ell_D(v+\tau z)=c_D\tau^\mu.}
\tag{13}
$$

The large factor at infinity in the fixed-power description is thus a genuine divisor with a fixed positive class. Allowing full column variation can move or split it, but cannot make this divisor empty. No irreducibility or reducedness is asserted for a general column.

## Primitive first variation

Write $q=2s+3$ and fix a nonzero $e\in W$. Choose a symplectic decomposition

$$
W=\langle e,f\rangle\oplus U,
\qquad \Omega=ef+\omega,
\qquad \dim U=6s+4.
$$

At the quotient point $[e]$, the image of the power column is $\omega^s$ on

$$
R/\langle e\rangle=U\oplus\langle f,z\rangle.
$$

The kernel of the central alternating pairing is exactly

$$
\boxed{
K_e=P_\omega^qU,
\qquad \dim K_e
=\binom{3q-5}{q}-\binom{3q-5}{q-2}
=2\mu.
}
\tag{14}
$$

Indeed, the zero-null-vector sector of multiplication by $\omega^s$ has kernel $P_\omega^qU$, the one-null-vector sectors are central Lefschetz isomorphisms, and the two-null-vector sector is injective. The dimension identity in (14) follows directly from the binomial recurrence and (9).

Let $D(t)=\Omega^s+t\dot D$. Only the $fz$-component of the projected variation contributes to its restriction on $K_e\times K_e$. Write that component as

$$
fz\,\theta,\qquad \theta\in\Lambda^{q-5}U.
$$

Then the induced first variation is exactly

$$
\boxed{
(u,w)\longmapsto\operatorname{top}_U(\theta uw),
\qquad u,w\in P_\omega^qU,
}
\tag{15}
$$

up to the fixed order of $f,z$ in the volume. Every $\theta$ in this space is realized by an actual full column variation.

For $\theta=\omega^{s-1}$, (15) is nondegenerate by primitive Lefschetz duality, since $\frac12\dim U-q=s-1$. Consequently the Pfaffian along such a transverse parameter has order exactly $\mu$ at $[e]$, with leading coefficient a nonzero constant times the Pfaffian of (15). In general that leading coefficient is the same primitive Pfaffian and may vanish; no smaller generic order or simple-spectrum assertion follows from this calculation.

## Scope

The exact transfer (6) makes full column variation available without replacing an actual exterior coefficient by a free matrix. The original cubic obstruction becomes a degree-three solution of the two-pencil system (4), modulo the scalar gauge (5).

The hyperplane inverse now has the unavoidable divisor (10), of explicitly determined degree. Its first variation at the power witness is the actual primitive pairing (15). Neither the divisor class nor the existence of a nondegenerate transverse variation proves that the degree-three solution space vanishes: the solution can move, and pole cancellation imposes coupled conditions on both entries of (4). Controlling those conditions remains necessary before claiming a new concentration range.
