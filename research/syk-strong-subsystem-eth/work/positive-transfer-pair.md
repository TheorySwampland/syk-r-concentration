# Positive transfer pair with a shared anomaly

Status: every anomaly value in $0\le a\le1024$ is compatible with positive compactly supported single-Majorana and cubic transfer measures having all the presently identified low moments and the new eighth/sixth cancellation. The construction also works as a positive operator-valued measure for any $0\le A\le1024I$; in particular it includes the sharpened admissible range $0\le A\le768I$. Its support is contained in $(-24,24)$, so the simultaneous factorial moment upper bounds have ample slack. This is a compatibility statement for the specified transfer data, not an iid SYK realization or a construction of Clifford conjugation channels. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The moment data are those of [eighth-current-reduction.md](eighth-current-reduction.md) and [cubic-sixth-transfer-reduction.md](cubic-sixth-transfer-reduction.md). The [analytic current bound](channel-exponential-tail.md) supplies the all-order upper bounds compared below.

## Statement

For each $a\in[0,1024]$, there are symmetric probability measures $\nu_{1,a}$ and $\nu_{3,a}$ supported in $(-24,24)$ such that

$$
\begin{array}{c|rrrr}
& m_2&m_4&m_6&m_8\\ \hline
\nu_{1,a}&16&1024&151552&41943040+15360a\\
\nu_{3,a}&48&7680&2297856+960a&\text{not prescribed}
\end{array}
\tag{1}
$$

Here $m_k=\int x^k\,d\nu$. Both measures have every odd moment zero. In particular,

$$
\boxed{\qquad
m_8(\nu_{1,a})-16m_6(\nu_{3,a})=5177344
\qquad}
\tag{2}
$$

holds for the entire anomaly interval, including every strictly positive $a$. Positivity of the two measures and the scalar cancellation do not force $a=0$.

## Single-Majorana measure

Put

$$
h=\frac{15a}{64}\in[0,240],
\qquad
s=\frac{492+h}{21},
\qquad p=4s-37.
$$

Let $u<v$ be the roots of

$$
t^2-st+p=0.
\tag{3}
$$

Both roots are positive. Indeed $s>0$, $p>0$, and

$$
s^2-4p=(s-8)^2+84>0.
$$

Moreover, the polynomial in (3) takes the value $-21$ at $t=4$, so

$$
0<u<4<v<s\le\frac{732}{21}<35.
\tag{4}
$$

Define a probability measure $\lambda_{1,a}$ on the squared, rescaled variable $t=x^2/16$ by masses at $0,u,v$:

$$
w_u=\frac{v-4}{u(v-u)},
\qquad
w_v=\frac{4-u}{v(v-u)},
\qquad
w_0=\frac{3(s-11)}p.
\tag{5}
$$

All three masses are strictly positive. The two nonzero masses obey

$$
u w_u+v w_v=1,
\qquad
u^2w_u+v^2w_v=4,
\qquad
w_u+w_v=\frac{s-4}{p}.
\tag{6}
$$

The last identity and $p=4s-37$ give $w_0=1-w_u-w_v$, so the measure has total mass one. The recurrence at its positive atoms gives

$$
\int t^3\,d\lambda_{1,a}=4s-p=37,
\qquad
\int t^4\,d\lambda_{1,a}=37s-4p=21s+148=640+h.
\tag{7}
$$

Thus its moments of orders zero through four are

$$
1,\quad1,\quad4,\quad37,\quad640+h.
$$

Lift it symmetrically to $x$: retain mass $w_0$ at zero, put mass $w_u/2$ at each of $\pm4\sqrt u$, and mass $w_v/2$ at each of $\pm4\sqrt v$. This defines $\nu_{1,a}$. Multiplication of the $t^k$ moments by $16^k$ gives the first row of (1), since $16^4h=15360a$. Equation (4) gives $|x|<4\sqrt{35}<24$.

## Cubic measure

Retain the same $h$ and set

$$
z=\frac{471+h}{21},
\qquad
10<z\le\frac{711}{21}<34.
$$

Define $\lambda_{3,a}$ on $t$ with masses at $0,3,z$:

$$
w_0=\frac7z,
\qquad
w_3=\frac{z-10}{z-3},
\qquad
w_z=\frac{21}{z(z-3)}.
\tag{8}
$$

These masses are positive and sum to one. Directly,

$$
\begin{aligned}
3w_3+zw_z&=3,\\
9w_3+z^2w_z&=30,\\
27w_3+z^3w_z&=21z+90=561+h.
\end{aligned}
\tag{9}
$$

The symmetric lift places mass $w_0$ at zero, mass $w_3/2$ at each of $\pm4\sqrt3$, and mass $w_z/2$ at each of $\pm4\sqrt z$. This is $\nu_{3,a}$. Its physical moments are the second row of (1), since $16^3h=960a$. Its support also lies in $(-24,24)$.

## Simultaneous analytic bound

The compact support gives, for every integer $m\ge0$ and every real $r\ge0$,

$$
\int x^{2m}\,d\nu_{q,a}\le24^{2m},
\qquad
\int e^{r|x|}\,d\nu_{q,a}\le e^{24r},
\qquad q\in\{1,3\}.
\tag{10}
$$

The physical all-order constant in [channel-exponential-tail.md](channel-exponential-tail.md) is

$$
a_L=133\sqrt{\frac{L^4}{6\binom L4}}\ge266.
$$

Consequently the moment bounds (10) imply, simultaneously at every order,

$$
\int x^{2m}\,d\nu_{1,a}\le(m!)^2a_L^{2m},
\qquad
\int x^{2m}\,d\nu_{3,a}
\le c_L\left(m!\binom{m+2}{2}\right)^2a_L^{2m},
\tag{11}
$$

where $c_L=L^3/(L)_3\ge1$. The corresponding exponential-transfer upper bounds also hold: for $0<r<2/a_L$, the left side of (10) is at most $e^{48/266}<2$, whereas the supplied single and cubic bounds are at least $2$. Thus extending the list of upper moment bounds to every order does not exclude these positive anomalies.

This comparison concerns the upper transfer bounds implied by the analytic current theorem. It does not identify every matrix entry or every mixed Clifford-current relation in that theorem with a scalar measure.

## Positive operator-valued version

Let $A$ be any bounded self-adjoint operator on a source space with $0\le A\le1024I$, and write $E_A$ for its spectral measure. For each Borel set $B\subset\mathbb R$, define

$$
F_q(B)=\int_{[0,1024]}\nu_{q,a}(B)\,dE_A(a),
\qquad q\in\{1,3\}.
\tag{12}
$$

The formulas above give Borel probability kernels in $a$, so (12) is a positive operator-valued probability measure. Its support lies in $(-24,24)$. Spectral integration of (1) gives exact operator identities

$$
\begin{aligned}
\int x^8\,dF_1(x)&=41943040I+15360A,\\
\int x^6\,dF_3(x)&=2297856I+960A,\\
\int x^8\,dF_1(x)-16\int x^6\,dF_3(x)&=5177344I.
\end{aligned}
\tag{13}
$$

The lower even moments are the corresponding constants from (1) times $I$, every odd moment is zero, and every inequality in (10)–(11) holds in Loewner order. Thus imposing positivity at the operator-valued measure level, rather than only for scalar test states, still permits an arbitrary nonzero positive anomaly within the constructed range.

The maps $f\mapsto\int f(x)\,dF_q(x)$ are unital completely positive maps from the commutative continuous functional calculus on $[-24,24]$. This construction need not arise from one family of Majorana generators, nor does it assert that $A$ is the square of the actual SYK odd current. It proves the precise limited implication: the listed scalar/Loewner transfer identities, their shared correction cancellation, positivity, and all-order analytic transfer upper bounds leave the anomaly free. Any argument that forces the actual $L P_EV_8^2P_E$ to vanish must use additional correlated algebraic or spectral information.

## Common-Hamiltonian dilation

For finite-dimensional $A$, the two operator-valued measures can be realized using one Hamiltonian and two self-adjoint unitary probes. Decompose the source space $\mathcal H_{\rm s}$ into spectral blocks of $A$. For each $q\in\{1,3\}$, take a target space $\mathcal H_{{\rm t},q}$ consisting of five copies of each source spectral block, one for each atom of $\nu_{q,a}$. Let $H_q$ act on an atom copy by its physical coordinate $x$, and let the isometry $W_q:\mathcal H_{\rm s}\to\mathcal H_{{\rm t},q}$ put a vector in these copies with coefficients equal to the square roots of the corresponding masses. Then

$$
W_q^\dagger W_q=I,
\qquad
W_q^\dagger f(H_q)W_q=\int f(x)\,dF_q(x).
\tag{14}
$$

On the common space

$$
\mathcal K=\mathcal H_{\rm s}\oplus\mathcal H_{{\rm t},1}\oplus\mathcal H_{{\rm t},3},
\qquad H=0\oplus H_1\oplus H_3,
$$

define $U_q$ on $\mathcal H_{\rm s}\oplus\mathcal H_{{\rm t},q}$ by

$$
U_q=
\begin{pmatrix}
0&W_q^\dagger\\
W_q&I-W_qW_q^\dagger
\end{pmatrix},
\tag{15}
$$

and let it be the identity on the other target space. The block square is the identity because $W_q$ is an isometry and $I-W_qW_q^\dagger$ is the orthogonal complement projection. Thus $U_q=U_q^\dagger=U_q^{-1}$. If $P_{\rm s}$ denotes the source projection, (14) becomes

$$
P_{\rm s}U_q f(H)U_qP_{\rm s}=\int f(x)\,dF_q(x).
\tag{16}
$$

Since $\|H\|<24$, the elementary commutator inequality gives the simultaneous global bounds

$$
\|\operatorname{ad}_H^mU_q\|\le48^m,
\qquad
\|\operatorname{ad}_{H/\sqrt L}^mU_q\|
\le(48/\sqrt L)^m,
\qquad m\ge0.
\tag{17}
$$

These are smaller than the corresponding factorial single- and cubic-probe bounds with $a_L\ge266$. Thus the common-Hamiltonian requirement and global analytic commutator upper bounds for these two probes are compatible with the nonzero anomaly on the source block.

The matching identities (13) and (16) hold on the distinguished zero-energy source block. They are not asserted on every target eigenstate of the dilation. In particular this does not furnish a model satisfying the full uniform-central SYK theorem on every eigenstate: after the $L^{-1/2}$ scaling, target states also lie in a fixed broad central band. Nor are the two probes required to belong to a Majorana anticommuting family, or the cubic probe to be a product from that family. Those additional simultaneous algebraic and spectral requirements remain outside this compatibility construction.
