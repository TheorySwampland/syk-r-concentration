# Exact normalized multipliers in the depth-zero Lefschetz basis

Date: 2026-11-01. Status: the full reduced-action formulas below have complete uniform derivations; independent review is pending. They give every matrix coefficient of the actual normalized multipliers $A,B$ on every $M_{0,2c}$, with the inherited metric and every Lefschetz depth retained. They supply a finite block recurrence for the axial compound, but no all-depth Schur induction or injection is asserted.

The [entry](../ENTRY.md) was read in full. The actual polynomial action and all primitive norms are those of [the primitive conic model](depth-zero-primitive-conic.md). This continues that model into the critical source; it does not replace a body relation or an actual inverse by an independently chosen matrix.

## Complete critical basis

Retain the standard coordinates and operators from the conic note, with
\[
p=u_1v_1-u_2v_2,\qquad
w_{J,\mu}=u_1^{J+\mu}u_2^{J-\mu}p^{c-J},
\qquad -J\le\mu\le J,\quad0\le J\le c.
\tag{1}
\]
The vector $w_{J,\mu}$ is the top of its Lefschetz spin-$J$ string and has flavor weight $2\mu$.

For $J\ge1$ put
\[
n_J=J(J+1)(2J)!,
\qquad
b_{J,\mu}=\frac{f^{J+1}w_{J,\mu}}{n_J}.
\tag{2}
\]
Then $e^{J+1}b_{J,\mu}=w_{J,\mu}$. The complete critical body source is
\[
\boxed{\mathcal B=M_{c-1}
=\bigoplus_{J=1}^{c}\operatorname{span}\{b_{J,\mu}:-J\le\mu\le J\}.}
\tag{3}
\]
In particular $\dim\mathcal B=\sum_{J=1}^{c}(2J+1)=c(c+2)$.

The basis is orthogonal in the inherited compact metric. Its norm is obtained by multiplying the primitive norm in the conic note by $4^{J+1}/n_J$; thus no unspecified Clebsch--Gordan normalization remains.

## The exact three-term action

Define the literal normalized operators
\[
A=(e^2)^{-1}ex,\qquad B=(e^2)^{-1}ez.
\]
For every allowed $J,\mu$,
\[
\boxed{
\begin{aligned}
A b_{J,\mu}
={}&2(c-J)b_{J+1,\mu+1}
+\frac{(c+1)(J-\mu)}{J(J+1)}b_{J,\mu+1}\\
&+\frac{(c+J+1)(J-\mu)(J-\mu-1)}
{2J^2(4J^2-1)}b_{J-1,\mu+1},
\\[2mm]
B b_{J,\mu}
={}&-2(c-J)b_{J+1,\mu-1}
+\frac{(c+1)(J+\mu)}{J(J+1)}b_{J,\mu-1}\\
&-\frac{(c+J+1)(J+\mu)(J+\mu-1)}
{2J^2(4J^2-1)}b_{J-1,\mu-1}.
\end{aligned}}
\tag{4}
\]
The entire $J=0$ output is omitted: it is the primitive component removed by the definition of $A,B$. All other nonexistent terms have zero displayed coefficient, including $J=c$ and the extreme flavor weights.

These formulas are uniform in $c,J,\mu$. They are not a collection of physical-parameter matrices.

## Derivation with the primitive projection retained

The top multiplication and flavor action are
\[
xw_{J,\mu}=2(c-J)w_{J+1,\mu+1},
\]
\[
Ew_{J,\mu}
=\frac{(c+1)(J-\mu)}{J+1}w_{J,\mu+1}
-\frac{c-J}{J+1}f w_{J+1,\mu+1}.
\tag{5}
\]
The second identity follows by comparing the two coefficients of $u_1v_1$ and $u_2v_2$ in the actual polynomial formula.

For $U_x=[f,E]=2v_2\partial_{u_2}$, its full top-string decomposition is
\[
\begin{aligned}
U_xw_{J,\mu}
={}&-\frac{(c+J+1)(J-\mu)(J-\mu-1)}
{J(2J+1)}w_{J-1,\mu+1}\\
&+\frac{(c+1)(J-\mu)}{J(J+1)}f w_{J,\mu+1}\\
&-\frac{c-J}{(J+1)(2J+1)}f^2w_{J+1,\mu+1}.
\end{aligned}
\tag{6}
\]
One can obtain the last two coefficients by applying $e$ and using $[e,U_x]=2E$ together with (5). The remaining coefficient follows by comparing the coefficient of $(u_1v_1)^2$ in the explicit polynomial action.

Because the third iterated $f$ commutator of $x$ vanishes,
\[
x f^n=f^n x+2n f^{n-1}E-n(n-1)f^{n-2}U_x.
\tag{7}
\]
Substituting (5)–(6) into (7), with $n=J+1$, gives
\[
\begin{aligned}
x b_{J,\mu}=\frac1{n_J}\biggl[
&\frac{(J+1)(c+J+1)(J-\mu)(J-\mu-1)}
{2J+1}f^{J-1}w_{J-1,\mu+1}\\
&+(c+1)(J-\mu)f^Jw_{J,\mu+1}\\
&+\frac{J(c-J)}{2J+1}f^{J+1}w_{J+1,\mu+1}
\biggr].
\end{aligned}
\tag{8}
\]

The exact primitive identity is $eA=(1-\Pi_0)x$, where $\Pi_0$ is the middle spin-zero projector. For $J'\ge1$,
\[
e b_{J',\nu}=\frac{f^{J'}w_{J',\nu}}{(2J')!}.
\]
Taking the inverse of this map on the nonprimitive terms of (8) proves the first formula in (4), and removes precisely its potential $J'=0$ term.

Exchanging $u_1,u_2$ and $v_1,v_2$ sends $x$ to $z$, preserves $e,f$, and sends $w_{J,\mu}$ to $(-1)^{c-J}w_{J,-\mu}$. This proves the second formula, including the opposite signs on both depth-changing terms.

## The complete primitive columns and rows

Use the generator $P=p^c$. The middle primitive maps are especially simple:
\[
\boxed{
R_xP=2c\,b_{1,1},\qquad
R_zP=-2c\,b_{1,-1}.}
\tag{9}
\]
The rows vanish on every other basis vector and obey
\[
\boxed{
L_xb_{1,-1}=\frac{c+2}{3}P,\qquad
L_zb_{1,1}=-\frac{c+2}{3}P.}
\tag{10}
\]

For example, the actual compact adjoint relation is $R_z^\dagger=-2L_x$. The norms in the conic note give
$\|b_{1,-1}\|^2/\|P\|^2=(c+2)/(3c)$, which proves the first row in (10); the other is identical with the stated sign.

Consequently all normalized quadratic body operators are explicitly determined as well:
\[
R_{ij}=T_iT_j+R_iL_j,
\qquad i,j\in\{x,z\},\quad T_x=A,\ T_z=B.
\tag{11}
\]
Equations (4), (9), and (10) therefore retain every entry in the actual quadratic axial compound at every $c$.

As a consistency consequence of these uniform formulas,
\[
[A,B]b_{1,\pm1}
=\pm\frac{2c(c+2)}3b_{1,\pm1},
\qquad [A,B]b_{1,0}=0,
\]
and the commutator kills every $J\ge2$ component, as already proved by the universal projector identity. Also
\[
WP=-4c(c+1)b_{1,0},
\qquad
Nb_{1,0}=\frac{(c+1)(c+2)}3P,
\]
so
\[
NW=-\frac43c(c+1)^2(c+2),
\]
agreeing with the independent quadratic-tensor metric theorem.

## The remaining transfer problem

Formula (4) turns the complete depth-zero axial family into a finite recurrence in Lefschetz depth and flavor weight, with exact boundary coefficients and compact norms. In particular it retains both depth-raising and depth-lowering terms. A proof of injection must still control the coupled auxiliary star and these body-depth transitions after every moving-kernel repair.

The formulas alone do not identify the later effective Schur coefficient with the deeper normalized commutator, a smaller $M_{0,2c}$, or a scalar polynomial. Those identifications require further work. This note makes that remaining transfer problem explicit without claiming a complete recursion from the nonvanishing of individual coefficients.
