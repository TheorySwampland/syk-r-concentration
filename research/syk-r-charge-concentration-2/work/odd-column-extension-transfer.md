# One-variable transfer of the column theorem

Date: 2026-10-23. Author: Lacia research team.

Status: a proved transfer in ambient degree \(q\), together with the exact obstruction to transferring the accepted even-dimensional theorem in degree \(q+1\). The obstruction is structural; the abstract block example below is not an exterior-algebra counterexample. No degree-\(q+1\) odd-column theorem is claimed.

The unit [entry](../ENTRY.md) was reread in full. This argument uses the [ambient even-dimensional four-column theorem](paired-cube-column-reduction.md), actual exterior multiplication, and the accepted lower gap. It uses no finite-instance calculation, enumeration, or numerical rank certificate.

## Setup

Let

\[
q=2s+3\ge5,\qquad \dim R=3q-2,\qquad W=R\oplus\mathbb Cz,
\]

and write

\[
\beta=\gamma+z\alpha,
\qquad
\gamma\in\Lambda^qR,
\qquad
\alpha\in\Lambda^{q-1}R.
\tag{1}
\]

All occurrences of \(z\) are placed on the left. In particular, for \(a_0+za_1\in\Lambda^kW\),

\[
\beta(a_0+za_1)
=\gamma a_0+z(\alpha a_0-\gamma a_1).
\tag{2}
\]

Assume the accepted generic lower gap

\[
H_\gamma^j=0\qquad(0\le j\le q-1).
\tag{3}
\]

The injectivity of multiplication by \(\gamma\) through degree \(q-1\) supplies (3). Exterior duality gives

\[
H_\gamma^j\cong(H_\gamma^{3q-2-j})^*,
\qquad
H_\gamma^j=0\quad(2q-1\le j\le3q-2).
\tag{4}
\]

Every even multiplier of degree \(q-3\) on \(W\) has a unique expression

\[
M_i=A_i+zB_i,
\qquad
A_i\in\Lambda^{q-3}R,
\qquad
B_i\in\Lambda^{q-4}R.
\tag{5}
\]

Thus \(A_i\) is even and \(B_i\) is odd. These are the actual restrictions and transverse coefficients of \(M_i\); they are not independent matrix entries substituted for multiplication.

## Exact cone

Equation (2) gives the cohomology exact sequence

\[
H_\gamma^{k-q}
\xrightarrow{\alpha}
H_\gamma^{k-1}
\xrightarrow{z}
H_\beta^k
\xrightarrow{p}
H_\gamma^k
\xrightarrow{\alpha}
H_\gamma^{k+q-1},
\tag{6}
\]

where \(p(a_0+za_1)=a_0\). Applying (3) and (4) at the two relevant degrees gives

\[
0\longrightarrow H_\gamma^q
\xrightarrow{z}H_\beta^{q+1}
\xrightarrow{p}H_\gamma^{q+1}
\longrightarrow0,
\tag{7}
\]

and

\[
0\longrightarrow H_\gamma^{2q-3}
\xrightarrow{z}H_\beta^{2q-2}
\xrightarrow{p}H_\gamma^{2q-2}
\longrightarrow0.
\tag{8}
\]

For example, the right-hand map in (7) is surjective because its obstruction lies in \(H_\gamma^{2q}=0\). No restriction on the actual transverse coefficient \(\alpha\) is needed.

Set

\[
X=H_\gamma^{q+1},\qquad Y=H_\gamma^q.
\tag{9}
\]

Duality identifies \(H_\gamma^{2q-2}=Y^*\) and \(H_\gamma^{2q-3}=X^*\). The desired odd-dimensional column is

\[
A_i:X\longrightarrow Y^*.
\tag{10}
\]

The same multiplier on the left terms of (7) and (8) is its transpose \(A_i^t:Y\to X^*\), with compatible duality conventions.

## Actual secondary term

Let

\[
K=\bigcap_i\ker(A_i:X\to Y^*).
\tag{11}
\]

For \([a]\in K\), choose an actual representative \(a\in\Lambda^{q+1}R\) and actual primitives satisfying

\[
\gamma a=0,
\qquad
A_i a=\gamma b_i,
\qquad b_i\in\Lambda^{q-2}R.
\tag{12}
\]

The primitives \(b_i\) are unique because multiplication by \(\gamma\) is injective in degree \(q-2\). Since \(H_\gamma^{2q}=0\), choose

\[
a_1\in\Lambda^qR,
\qquad
\gamma a_1=\alpha a.
\tag{13}
\]

Then \(a+za_1\) is an actual \(\beta\)-cycle lifting \(a\). The relevant secondary expression is

\[
\boxed{
T_i(a)=A_i a_1+B_i a-\alpha b_i
\in\Lambda^{2q-3}R.
}
\tag{14}
\]

The signs follow directly from (2):

\[
M_i(a+za_1)-\beta b_i=zT_i(a).
\tag{15}
\]

Moreover,

\[
\gamma T_i(a)
=A_i\alpha a-B_i\gamma a-\alpha\gamma b_i=0.
\tag{16}
\]

Changing \(a_1\) by a \(\gamma\)-cycle \(c\in\Lambda^qR\) changes the secondary tuple by \((A_i c)_i\). Changing \(a\) by the boundary \(\gamma v\), and simultaneously taking \(b_i\mapsto b_i+A_i v\) and \(a_1\mapsto a_1+\alpha v\), changes \(T_i(a)\) by \(B_i\gamma v=-\gamma B_i v\), a boundary. Consequently (14) defines a canonical linear map

\[
\overline T:K\longrightarrow
\frac{(X^*)^{m}}
{\operatorname{im}\bigl(Y\xrightarrow{(A_i^t)_i}(X^*)^{m}\bigr)}
\tag{17}
\]

for any number \(m\) of columns.

The extended columns \((M_i)_i\) are jointly injective on \(H_\beta^{q+1}\) if and only if both of the following hold:

* The transpose column \(Y\xrightarrow{(A_i^t)_i}(X^*)^m\) is injective.
* The actual secondary map \(\overline T\) in (17) is injective.

Indeed, a common extended kernel projects to \(K\), and (15) says that a class in \(K\) admits a lift in that kernel exactly when its image under (17) vanishes. The remaining kernel lies in the left term \(zY\) of (7).

Thus even-dimensional column injection does not eliminate \(K\) through the exact cone alone. It can instead detect \(K\) through its actual secondary map (17).

## Structural limitation

The exterior pairing makes the multiplier form on \(H_\beta^{q+1}\) symmetric, since \(q+1\) and \(q-3\) are even. Choose any splitting of (7), and use the perfect pairing between \(H_\beta^{q+1}\) and \(H_\beta^{2q-2}\) to identify the target with the dual source. Each extended multiplier has the symmetric block form

\[
\begin{pmatrix}
T_i&A_i^t\\
A_i&0
\end{pmatrix}
:X\oplus Y\longrightarrow X^*\oplus Y^*.
\tag{18}
\]

The restrictions \(T_i|_K\) represent the secondary expressions above, up to the stated choice of splitting.

As an abstract linear-algebra example, take \(X=K\oplus Y^*\) with \(\dim K=1\), let \(A_i\) vanish on \(K\) and identify \(Y^*\) isomorphically with \(Y^*\), and let \(T_i\) be nonzero on \(K\times K\) and zero on the other blocks. Each matrix (18) is then invertible, while all \(A_i\) share the nonzero kernel \(K\).

This example only shows that exactness, duality, and injectivity of the extended block matrices do not logically imply injectivity of the restricted columns. It is not an exterior-algebra construction, and it makes no claim about what the actual secondary expressions (14) can realize. A successful transfer in degree \(q+1\) needs an additional theorem about those expressions or a separate odd-dimensional witness.

## Positive ambient transfer in degree \(q\)

The stronger ambient conclusion of the [even-dimensional theorem](paired-cube-column-reduction.md) does transfer one degree lower.

**Proposition.** Let \(q=2s+3\ge5\) be odd and \(\dim R=3q-2\). For generic actual \(\gamma\in\Lambda^qR\), a generic maximal-rank quadric \(\omega\), and a generic triple \(R_1,R_2,R_3\in\Lambda^2R\), set \(R_0=\omega\). Then

\[
\boxed{
\Lambda^qR/\mathbb C\gamma
\longrightarrow
\left(\Lambda^{2q-3}R/\gamma\Lambda^{q-3}R\right)^4,
\qquad
[a]\longmapsto[\omega^{s-1}R_i a]_{i=0}^3
}
\tag{19}
\]

is injective. The source in (19) is ambient: no assumption \(\gamma a=0\) is imposed.

**Proof.** Choose a point of the nonempty joint parameter open supplied by the even-dimensional theorem, intersected with the preimage of the lower-gap open for \(\gamma=\beta|_R\). Write its actual multipliers as

\[
M_i=L^{s-1}Q_i,
\qquad Q_0=L,
\qquad
L=\omega+z\ell,
\qquad
Q_i=R_i+zm_i.
\tag{20}
\]

Their restrictions are precisely \(A_i=\omega^{s-1}R_i\). If \(a\in\Lambda^qR\) lies in the kernel of (19), take \(c_i\in\Lambda^{q-3}R\) such that \(A_i a=\gamma c_i\). Then

\[
M_i(za)=zA_i a=z\gamma c_i=\beta(-zc_i).
\tag{21}
\]

The ambient even-dimensional injection therefore gives

\[
za=\beta(v+tz)
=\gamma v+z(\alpha v-t\gamma),
\qquad v\in R,\quad t\in\mathbb C.
\tag{22}
\]

Multiplication by \(\gamma\) is injective on \(R\), so \(v=0\) and \(a=-t\gamma\). This proves (19) at the chosen restricted parameter point.

The restriction map from the even parameter space to \((\gamma,\omega,R_1,R_2,R_3)\) is dominant. In particular, a maximal-rank odd-dimensional \(\omega\) extends to a symplectic \(L=\omega+z\ell\) by choosing \(\ell\) nonzero on its one-dimensional radical. All \(R_i\) and \(\gamma\) extend freely. On the lower-gap open the quotient dimensions in (19) are constant, so injectivity is a rank-open condition. The existence just proved consequently gives the claimed nonempty generic open. This uses projection of the full even-theorem open; it does not assert that this open meets the unsupported specialization \(\beta=\gamma\). \(\square\)

For completeness, under the lower gap the two natural maps

\[
\Lambda^qR/\mathbb C\gamma
\xrightarrow{z}
\Lambda^{q+1}W/\beta W,
\qquad
\Lambda^{2q-3}R/\gamma\Lambda^{q-3}R
\xrightarrow{z}
\Lambda^{2q-2}W/\beta\Lambda^{q-2}W
\tag{23}
\]

are injective. The first is the argument in (22); for the second, the \(R\)-component of a putative boundary is \(\gamma b_0=0\) with \(b_0\in\Lambda^{q-2}R\), forcing \(b_0=0\). Equation (21) is therefore an actual commuting restriction diagram.

The proposition also gives the cohomological injection \(Y\to(X^*)^4\), equivalently the surjectivity \(X^4\to Y^*\). Neither conclusion supplies the requested joint injection \(X\to(Y^*)^{10}\). The degree-\(q+1\) odd-dimensional column question remains open in this transfer argument.
