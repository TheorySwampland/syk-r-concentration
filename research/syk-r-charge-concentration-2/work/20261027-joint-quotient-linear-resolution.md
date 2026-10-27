# Joint quotient and full linear resolution

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform extension of the actual deleted joint injection to every lower exterior degree, generic Koszul exactness below the entire top degree, and a full linear resolution of the joint annihilator, awaiting independent review. The result also holds on one nonempty open in the full even-and-odd triple coefficient space. The proof uses the established top deleted injection and uniform base-change argument; it does not review either result. No finite exterior instance, enumeration, or numerical rank computation is used.

The [unit entry](../ENTRY.md) was reread in full during this research batch and the Markdown style skill was applied.

## Statement

Let

\[
q=2s+3\ge5,\qquad N=\dim W=3q-3,\qquad
E=\Lambda W,\qquad D=L^s,
\]

where \(L\) is symplectic. For the same actual unrestricted coefficients
\(\alpha\in E_{q-1}\), \(\beta\in E_q\), put

\[
F=E/(D),\qquad Q=E/(D,\alpha,\beta),\qquad
J=\operatorname{Ann}_E(D,\alpha,\beta),\qquad
T=2q-4,\qquad k=N-T=q+1.
\tag{1}
\]

Let \(A=\operatorname{Sym}(W^*)\), \(v\in A_1\otimes W\) be the universal vector, and \(\delta=v\wedge-\). Define

\[
H_d^r(Q)=
\frac{\ker[\delta:A_d\otimes Q_r\to A_{d+1}\otimes Q_{r+1}]}
{\delta(A_{d-1}\otimes Q_{r-1})},
\qquad A_{-1}=0.
\tag{2}
\]

**Theorem.** There is one nonempty Zariski-open subset of the actual full coefficient-pair space such that

\[
\boxed{\qquad H_d^r(Q)=0
\quad\text{for all }d\ge0\text{ and }r<T.\qquad}
\tag{3}
\]

Equivalently, on that open the joint annihilator \(J\) has a full \(k\)-linear minimal free resolution over the exterior algebra:

\[
\boxed{\qquad
\operatorname{Tor}_i^E(J,\mathbb C)_j=0
\quad\text{unless }j=q+1+i.
\qquad}
\tag{4}
\]

In particular, \(J=EJ_{q+1}\), and \(Q\) is level with socle concentrated in exterior degree \(T\). The resolution in (4) is an exterior-algebra resolution and may be infinite.

## Lower deleted injection

Fix \(0\ne e\in W\), choose its symplectic dual \(f\), and write
\(W=V\oplus\langle e,f\rangle\). Let

\[
\overline E=\Lambda(W/\mathbb Ce),\qquad
m=\dim(W/\mathbb Ce)=3q-4,\qquad
\overline D=L_V^s.
\]

The form \(\overline D\) is nonzero: \(V\) has symplectic half-dimension \(3s+2>s\). The established [fixed-vector joint injection](20261027-joint-strong-symbol-socle.md#fixed-vector-divisibility) provides a nonempty open on which

\[
\overline\alpha\,u+\overline\beta\,w\in(\overline D),
\qquad u\in\overline E_{q-3},\quad
w\in\overline E_{q-4}
\quad\Longrightarrow\quad
u\in\mathbb C\overline D,\quad w=0.
\tag{5}
\]

**Lemma.** On the same fixed-vector coefficient open, for every target degree \(t<T\),

\[
\boxed{\quad
\overline\alpha\,u+\overline\beta\,w\in(\overline D),
\quad
u\in\overline E_{t-q+1},\quad
w\in\overline E_{t-q}
\quad\Longrightarrow\quad u=w=0.
\quad}
\tag{6}
\]

Negative exterior degrees mean zero.

Suppose \(p=t-q+1\ge0\), and set

\[
h=T-t=q-3-p\ge1.
\]

Multiply the relation in (6) by every \(c\in\overline E_h\). Equation (5) gives

\[
uc\in\mathbb C\overline D,\qquad wc=0
\qquad(c\in\overline E_h).
\tag{7}
\]

For any nonzero exterior form \(u\) of degree \(p\), its degree-\(h\) multiplication image has dimension at least

\[
\operatorname{rank}(u:\overline E_h\to\overline E_{p+h})
\ge\binom{m-p}{h}.
\tag{8}
\]

To see this directly, choose a leading monomial of \(u\) in an exterior monomial order. Multiply it by the distinct degree-\(h\) monomials supported in its complement. Their nonzero products have distinct leading monomials and are linearly independent.

Here \(p+h=q-3<m\) and \(h\ge1\), so the binomial coefficient in (8) is greater than one. Thus the image cannot lie in the single line \(\mathbb C\overline D\), proving \(u=0\). If \(w\) has nonnegative degree, the same rank bound is positive because \(\deg w+h=q-4<m\); therefore (7) also gives \(w=0\). If \(p<0\), both source spaces are already zero. This proves (6).

Returning to \(E\), the consequence is literal lower divisibility:

\[
\boxed{\quad
\alpha u+\beta w\in(e,D),\quad t<T
\quad\Longrightarrow\quad
u\in eE_{t-q},\qquad
w\in eE_{t-q-1}.
\quad}
\tag{9}
\]

There is no scalar \(D\) ambiguity in (9), because \(\deg u<q-3\). At the endpoint \(t=T\), the scalar ambiguity is exactly the one already retained in (5).

## Ambient quotient exactness in every lower degree

The quotient \(F=E/(D)\) has top exterior degree \(T\). Moreover,

\[
\boxed{\qquad H_d^r(F)=0
\quad(d\ge0,\ r<T).\qquad}
\tag{10}
\]

Indeed, lift a \(\delta\)-closed class to \(T_0\in A_d\otimes E_r\), and write

\[
\delta T_0=D R_0,\qquad
R_0\in A_{d+1}\otimes E_{r+1-(q-3)}.
\]

If this exterior degree is negative, take \(R_0=0\). Applying \(\delta\) gives \(D\delta R_0=0\). The exterior degree of \(\delta R_0\) is

\[
r+2-(q-3)\le q,
\]

because \(r\le2q-5\). Multiplication by \(D=L^s\) is injective through exterior degree \(q\), including its middle isomorphism in degree \(q\). Hence \(\delta R_0=0\).

Two ambient Koszul steps give \(R_0=\delta C_0\), then

\[
\delta(T_0-DC_0)=0,\qquad T_0-DC_0=\delta B_0.
\]

When \(d=0\), the last primitive has negative polynomial degree and the last expression is zero. Thus the class of \(T_0\) is a boundary in \(F\), proving (10). The argument applies to the whole interval \(r<T\), not only its final degree.

## Fixed polynomial degree

Fix \(d\ge0\). Choose a finite set of nonzero vectors whose evaluations determine all homogeneous polynomials of degrees \(d+2\) and \(d+3\), and intersect the nonempty top-injection opens (5) for those vectors. The resulting open simultaneously provides (9) in every lower target degree.

Let \(t_0\in A_d\otimes Q_r\) be \(\delta\)-closed, with \(r<T\). Lift it to \(F\) and choose polynomial families with

\[
vt_0=\alpha u(v)+\beta w(v)\quad\text{in }F_{r+1},
\tag{11}
\]

where \(u,w\) have polynomial degree \(d+1\) and respective exterior degrees
\(r-q+2,r-q+1\). Such lifts exist by a linear section of the actual coefficient-image map; no joint injectivity assumption is needed.

If \(r+1<T\), equation (9) gives \(vu(v)=vw(v)=0\) at the selected vectors. These are homogeneous polynomials of degree \(d+2\), so they vanish identically. Koszul exactness gives

\[
u(v)=va(v),\qquad w(v)=vb(v).
\tag{12}
\]

At the endpoint \(r+1=T\), the top statement (5) instead gives

\[
vu(v)\in\mathbb C vD,\qquad vw(v)=0.
\]

The proportionality is detected by the degree-\((d+3)\) tensor
\((vu)\otimes(vD)-(vD)\otimes(vu)\). Interpolation and injectivity of \(v\mapsto vD\) make its scalar factor a polynomial \(c(v)\) of degree \(d+1\), by the coordinate greatest-common-divisor argument. Thus in this case (12) is replaced by

\[
u(v)-c(v)D=va(v),\qquad w(v)=vb(v).
\tag{13}
\]

Both cases yield, with the actual odd sign of \(\beta\),

\[
v(t_0-\alpha a+\beta b)=0\quad\text{in }F.
\]

Equation (10) makes \(t_0-\alpha a+\beta b\) a Koszul boundary. Its image in \(Q\) proves

\[
H_d^r(Q)=0\qquad\text{for every }r<T
\tag{14}
\]

on the same fixed-\(d\) nonempty coefficient open.

## One open and the full resolution

Apply the established [finite-module and base-change argument](20261027-uniform-joint-koszul-exactness.md#finite-module-and-base-change) to the finite collection of exterior degrees \(r<T\). Over the function field of the actual coefficient-pair space, (14) makes every graded component of each of these Koszul homology modules zero. Each entire homology module is finitely generated over the polynomial ring in the vector variables and coefficient parameters. Clearing one coefficient denominator for finitely many generators, for finitely many exterior degrees, kills all these universal homology modules simultaneously.

The same generic-flatness step for the finitely many next cokernels makes exactness survive every coefficient fiber on one nonempty open. This proves (3) for all polynomial degrees simultaneously. It does not replace the open by a countable intersection of degree-dependent opens.

Fix a symplectic top volume. Exterior duality gives

\[
J_j\cong Q_{N-j}^*.
\]

Dualizing the universal-vector complex gives the degree identity

\[
H_i^r(Q)^*
\cong
\operatorname{Tor}_i^E(J,\mathbb C)_{N-r+i}.
\tag{15}
\]

Thus (3) kills every Tor component with internal degree minus homological degree greater than \(N-T=q+1\). Components below that diagonal vanish because

\[
J_j=0\qquad(j<q+1),
\]

as \(J\subseteq\operatorname{Ann}_E(D)\) and \(D\) is injective through degree \(q\). Equivalently, the corresponding Cartan term already vanishes. The only possible diagonal is therefore \(j=q+1+i\), proving (4).

The case \(i=0\) says that \(J\) is generated in degree \(q+1\). The case \(d=0\) of (3) says that \(Q\) has no socle below \(T\); since \(Q\) vanishes above \(T\) and is nonzero, its socle is concentrated there.

## Hilbert series and Betti number

Intersect with the established nonempty open of global joint multiplication injection at degree \(T\). Its lower-degree injection follows by the same shadow argument: multiply a lower relation by every complementary exterior form, use top injection, and exclude a nonzero shadow contained in the scalar line \(\mathbb CD\).

For \(0\le t\le T\), multiplication by \(D\) is injective on its incoming degree, since \(t-(q-3)\le q-1\). The effective joint source at the top has its scalar \(D\) line removed, while all lower joint sources have no such line. Consequently the entire Hilbert function is

\[
\boxed{\quad
\dim Q_t=
\binom Nt-\binom N{t-(q-3)}
-\binom N{t-(q-1)}-\binom N{t-q}
+\mathbf1_{t=T}
\qquad(0\le t\le T),
\quad}
\tag{16}
\]

and \(Q_t=0\) above \(T\). Binomial coefficients with negative lower index are zero. The endpoint correction retains exactly the scalar relation between \(D\) and \(\alpha\).

Duality determines

\[
\operatorname{Hilb}_J(z)
=z^N\operatorname{Hilb}_Q(z^{-1}).
\tag{17}
\]

Write \(\beta_i=\dim\operatorname{Tor}_i^E(J,\mathbb C)_{k+i}\), where \(k=q+1\). The full linear resolution gives the formal-series identity

\[
\operatorname{Hilb}_J(z)
=(1+z)^N z^k\sum_{i\ge0}(-1)^i\beta_i z^i.
\tag{18}
\]

Since \(k\) is even, all Betti numbers are equivalently determined by

\[
\boxed{\qquad
\sum_{i\ge0}\beta_i z^i
=\frac{z^{-k}\operatorname{Hilb}_J(-z)}{(1-z)^N}.
\qquad}
\tag{19}
\]

These formulas retain the actual quotient Hilbert function; no individual exterior parameter case is computed.

## Consequence and remaining distinction

There is also one nonempty open in the full triple space

\[
(D,\alpha,\beta)\in E_{q-3}\oplus E_{q-1}\oplus E_q
\]

on which (3)--(4) and (16)--(19) hold, with no power restriction on the even coefficient. Here the ambient space is still the even-dimensional $W$ used throughout this note.

First restrict to the central-isomorphism open $D:E_q\to E_{2q-3}$. Central injectivity implies injectivity in every lower source degree: a nonzero lower kernel could be multiplied to a nonzero degree-$q$ kernel by the exterior shadow argument. Central surjectivity implies that $E/(D)$ vanishes above $T$.

On this open the joint multiplication maps have fixed effective source dimensions; their only prescribed source correction through degree $T$ is the scalar $D$ line at $T$. The power witness attains injectivity of these effective maps in every degree through $T$. Their simultaneous maximal-rank locus is therefore a nonempty full-triple open, and every actual quotient piece there has exactly the constant dimension in (16).

Trivialize those finitely many quotient pieces on a further open. For each fixed polynomial degree, the power theorem provides an exact fiber of every lower Koszul complex within this constant-dimension locus. Finite-matrix rank openness therefore gives exactness over the function field of the full triple space. The finite-module and generic-flatness argument already used above, now over that full coefficient ring, supplies one nonempty open for every polynomial degree and every lower exterior degree simultaneously. This proves the claimed promotion. It does not infer that a generic open in the full triple space automatically meets a prescribed smaller family; the fixed-power theorem supplies its own open independently.

The statement now controls the full minimal resolution of the actual joint annihilator, not merely its degree-\((q+2)\) generator quotient or one adjacent Tor strand.

The normal target
\(\operatorname{Tor}_2^E(J,\mathbb C)_{q+3}\)
from the [leading multiplier-deformation obstruction](20261027-leading-normal-tor-obstruction.md#exact-tor-target) lies on the surviving linear diagonal. It is not made zero by (4). The new full-resolution structure is therefore available for the detection problem, while nonvanishing of a normal obstruction and elimination of an actual cubic residual remain separate assertions.
