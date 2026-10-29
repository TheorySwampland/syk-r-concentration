# The actual cycle observation and incoming quotient

Date: 2026-10-28. Status: the canonical identity, incoming injectivity, full-ideal preservation, and exact finite-observation quotient below are proved. The remaining signed-cancellation intersection is not evaluated. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. Keep the actual cycle net and the common nonedge and ordered-edge open of the [lift note](spin-cycle-lift.md) and [curvature note](spin-cycle-curvature.md). Every inverse below is the actual finite body inverse from those notes.

## Critical source and repair

Put \(q=2h+1\), \(n=2h+2\), \(h\ge2\), and
\[
V=\Lambda^{n-2}Z,\quad W_0=\Lambda^nZ,\quad
V'=\Lambda^{n+2}Z,\quad \dim Z=2n.
\]
Write \(\mathbb U=\mathbb C^q\) for the vertex space. The ordinary and corrected compounds are
\[
T(X)=-\Omega X\Omega,\qquad
K(X)=T(X)-\frac1h\Omega c_\Omega X.
\]
Normalize targets by \(M=L^2:V\to V'\), and retain the notation
\[
\widehat K=
\begin{pmatrix}\widehat A&\widehat B\\
\widehat C&\widehat D\end{pmatrix},
\quad
\mathcal G=P_E-\widehat B\widehat D^{-1}P_N,
\quad
R=\widehat K G,\quad E=P_EG.
\tag{1}
\]
Here \(G\) is the ordered matching-gradient section, \(E\) is invertible, and \(P_E,P_N\) select edge and nonedge coordinates. The corrected edge operator is
\[
\widehat K_E=\mathcal G R E^{-1}.
\tag{2}
\]
For \(y\in V^{\oplus q}\), its actual edge source is \(a=Ey\), and its fully repaired skew source is
\[
\boxed{\rho(y)=G y-\iota_N\widehat D^{-1}P_NR y.}
\tag{3}
\]
Its edge projection is \(Ey\), its nonedge output is zero, and
\(\widehat K\rho(y)=\iota_E\mathcal G R y\). Thus the source is \(\rho(y)\), not the unrepaired \(Gy\).

Set
\[
\tau(y)=c_EEy,\qquad c_Ea=\sum_j\ell_j a_j.
\tag{4}
\]
The trace-free ordinary kernel is exactly
\[
\{\rho(y):\tau(y)=0,\ \mathcal G R y=0\}.
\tag{5}
\]
The traceful equation remains
\[
\mathcal G R y
=-\frac1h(M^{-1})^{\oplus q}f_E\tau(y).
\tag{6}
\]
Nothing below removes (6) by passing to the trace-free quotient.

## The canonical class is an actual gradient boundary

Let \(P\) be the signed Pfaffian vector, normalized as the cycle matching products, and \(\alpha_i=\nabla_\Omega P_i\). The polynomial identity
\[
\alpha_i\Omega=P e_i^{\mathsf T}-P_iI
\tag{7}
\]
gives
\[
\boxed{\alpha(\Omega u)=-P\wedge u,\qquad u\in\mathbb U.}
\tag{8}
\]
Here \(P\wedge u=Pu^{\mathsf T}-uP^{\mathsf T}\). To verify the sign, multiplication by \(\Omega\) gives \(-Pu^{\mathsf T}\Omega\) on both sides. Over the coefficient fraction field, a skew matrix killed on the right by a rank-\(q-1\) skew matrix is zero: all its rows lie in its one-dimensional kernel, and skew symmetry forces that matrix to vanish. Polynomial continuation proves (8) before body substitution.

Put
\[
J=J_P:\mathbb U\otimes\Lambda^2Z\to V^{\oplus q},
\qquad j=E^{-1}J.
\tag{9}
\]
The edge part of (8) is the exact cycle identity
\[
P_j u_{j+1}-P_{j+1}u_j=-(J\Omega u)_j.
\tag{10}
\]
Uniqueness of the nonedge repair and Euler's identity give
\[
\boxed{\rho(j\beta)=\alpha\beta,\qquad
\tau(j\beta)=hP^{\mathsf T}\beta.}
\tag{11}
\]
Consequently the incoming subspace inside the trace-free source is
\[
jZ_P,\qquad
Z_P=\ker\!\left[
P^{\mathsf T}:\mathbb U\otimes\Lambda^2Z\to W_0
\right].
\tag{12}
\]
It is not all of \(\operatorname{im}j\). In particular \(\Omega\mathbb U\subseteq Z_P\), and its image in (10) consists of the canonical Pfaffian classes.

## Injectivity of the actual incoming map

The polynomial map \(\alpha\) is injective. Indeed (7) gives
\[
\alpha\beta=0
\ \Longrightarrow\
P\beta^{\mathsf T}-(P^{\mathsf T}\beta)I=0.
\]
Its trace implies \(2hP^{\mathsf T}\beta=0\), after which \(P\beta^{\mathsf T}=0\) forces \(\beta=0\) over the domain.

This remains injective in the body degree of (9). The three \(\operatorname{Sp}(E)\) types in \(\Lambda^2Z\) have the following actual coefficient degrees:

| Body type | Incoming degree | Gradient output degree | First body relation degree |
| --- | --- | --- | --- |
| \(0\) | \(1\) | \(h\) | \(h+2\) |
| \((2)\) | \(0\) | \(h-1\) | \(h+1\) |
| \((1,1)\) | \(0\) | \(h-1\) | \(h\) |

These are the Howe presentations in [the body Tor note](spin-body-tor.md), with \(r=h+1\). Each output is still in the free part of its coefficient module. Hence \(\alpha:\mathbb U\otimes\Lambda^2Z\to\Lambda^2\mathbb U\otimes V\) is injective. Equation (11) then proves
\[
\boxed{J\text{ and }j\text{ are injective on their full critical incoming domain}.}
\tag{13}
\]
The canonical image has dimension \(q\): the Pfaffians are linearly independent and their invariant body degree \(h\) is below the first relation, so \(P\wedge u=0\) implies \(u=0\).

Canonical-only removal and full trace-free incoming removal differ by
\[
\boxed{Z_P/\Omega\mathbb U
\cong\operatorname{Tor}_1^S(A_\ell,\Lambda Z)_n.}
\tag{14}
\]
This is the actual degree-\(n\) Pfaffian complex, not a relative-spin specialization. Only type \((1,1)\) can occur in (14). In type \(0\), the equation is the free polynomial degree-one syzygy equation for \(P\), whose syzygies are exactly \(\Omega\mathbb U\). In type \((2)\), independence of \(P_i\), before its first body relation, gives zero kernel. Type \((1,1)\) first acquires a Cartan relation in the output degree \(h\); its actual intersection must be retained. No relative-spin dimension is transferred to this cycle family.

## Preservation of the full body ideal

Let \(\mathcal L\) be the body ideal generated by the entire fixed ternary space of invariant two-forms. The actual edge forms span that space on the arrangement open. Put
\[
\mathscr I=(\mathcal L\Lambda Z)\cap V.
\tag{15}
\]
It is the full ideal, not the image of the single reference \(L\). The actual Howe generation gives
\[
\mathscr I=
\bigoplus_{\substack{a+b\le h+1,\ b\ {\rm even}\\
h-a-b/2\ge1}}
V_{\operatorname{Sp}(E)}(2^a,1^b)
\otimes M_{a,b}[h-a-b/2].
\tag{16}
\]
Every positive coefficient level belongs to the ideal, and the bottom level does not. The only omitted bottom channels at physical degree \(2h\) are
\[
(a,b)=(h,0),\qquad (h-1,2).
\tag{17}
\]
Thus \(\mathscr I\) is a sum of entire \(\operatorname{Sp}(E)\) isotypic components at this degree.

Each \(U_a=M^{-1}L\ell_a\), the ordered section, its invertible edge change, and the nonedge repair are \(\operatorname{Sp}(E)\)-equivariant. Consequently
\[
E^{\pm1}\mathscr I^{\oplus q}=\mathscr I^{\oplus q},
\qquad
\rho(\mathscr I^{\oplus q})
\subseteq\Lambda^2\mathbb U\otimes\mathscr I.
\tag{18}
\]
Conversely the edge projection forces \(y\in\mathscr I^{\oplus q}\) whenever the fully repaired source belongs to that ideal. Also \(h-1\ge1\) implies \(\alpha\beta\) belongs to the ideal, so
\[
jZ_P\subseteq\mathscr I^{\oplus q}\cap\ker\tau.
\tag{19}
\]
An independent theorem putting every relevant raw cycle in the full ideal can therefore be imposed without changing the ordered-coordinate or nonedge-repair formulas. That source inclusion is an input here; (18) is proved independently.

## Finite detector and exact Green absorption

Define the complete finite observation by stacking, on all q source fields,
\[
\mathscr O_m(y)=
\left(B_aU_{i_1}\cdots U_{i_k}y_j\right)_{
0\le k\le m;\ a,i_1,\ldots,i_k,j},
\qquad B_a=\Pi\ell_a.
\tag{20}
\]
Its target \(\mathscr P_m\) is a finite direct sum of the actual \(P_L^n\). No independence of these entries is assumed.

The ordered curvature formula has right words of length at most \(h-1\). It therefore gives an explicit map \(\mathscr C\), formed from its retained signs, external coordinates, left words, and primitive insertions, such that
\[
\boxed{R=\mathscr C\mathscr O,\qquad
\mathscr O=\mathscr O_{h-1}.}
\tag{21}
\]
Unused entries of the complete observation have zero columns in \(\mathscr C\). Put \(\mathscr D=\mathcal G\mathscr C\). The actual equation is
\[
\mathscr D\mathscr O y=0.
\tag{22}
\]
It does not assert \(\mathscr O y=0\).

The precise absorption identity is
\[
\ker\mathcal G
=\operatorname{im}
\begin{pmatrix}\widehat B\\\widehat D\end{pmatrix}.
\tag{23}
\]
Indeed \((r_E,r_N)\in\ker\mathcal G\) if and only if
\(r_E=\widehat B\widehat D^{-1}r_N\). Thus (22) is exactly
\[
\mathscr C\mathscr O y=
\begin{pmatrix}\widehat B\\\widehat D\end{pmatrix}
\widehat D^{-1}P_N\mathscr C\mathscr O y.
\tag{24}
\]
In particular the incoming identity is
\[
\boxed{
\mathscr C\mathscr O j\beta=
\begin{pmatrix}\widehat B\\\widehat D\end{pmatrix}
\widehat D^{-1}P_N\mathscr C\mathscr O j\beta.}
\tag{25}
\]
It does not say that the incoming observations vanish. Their entire curvature output is absorbed by the unique nonedge correction.

## The last missed scalar line is removed by the actual trace

There is a uniform finite calculation on every \(b=0\) body channel, directly relevant to the incoming quotient. Factor out \(V_{\operatorname{Sp}(E)}(2^a)\), put
\[
s=h+1-a,\qquad t=h-a=s-1,
\]
and denote its bottom generator by \(\xi_a\). Its source is \(S_t\xi_a\), and its next body degree is \(S_{t+1}\xi_a\). Both are free, because the first relation has degree \(s+1=t+2\).

On these spaces the common kernel of the zero-word detectors is
\[
\bigcap_b\ker B_b=L S_{t-1}\xi_a.
\]
Indeed \(B_b f=0\) says \(\ell_b f\in L S_t\xi_a\); the edge forms span the ternary space, so one is not a multiple of \(L\), and ordinary polynomial divisibility forces \(L\mid f\). Conversely every \(Lf\) is killed because \(\Pi L=0\). The clipped operator has the exact identity
\[
U_b(Lf)=M^{-1}L\ell_bLf=\ell_bf.
\]
There is no approximation or division in the exterior algebra here: the displayed source already has a literal \(L\) preimage.

Induction on word length therefore proves
\[
\boxed{\ker\mathscr O_m|_{S_t\xi_a}
=L^{m+1}S_{t-m-1}\xi_a,\qquad 0\le m\le t,}
\tag{25a}
\]
where a negative polynomial degree means zero. For the induction, \(\mathscr O_m(Lf)=0\) forces every \(\ell_bf\) into \(L^mS_{t-m}\xi_a\). Choosing \(\ell_b\) coprime to \(L\) forces \(f\in L^mS_{t-m-1}\xi_a\). Thus the exact minimal observation length is \(t=h-a\).

All \(a\ge1\) channels are consequently observed at length \(h-1\). For \(a=0\), the only missed source line is \(\mathbb C L^h\). On q ordered source fields it is \(\{L^hv:v\in\mathbb U\}\). This exceptional line has a precise incoming interpretation:
\[
\boxed{
G(L^hv)=\alpha(Lv),\qquad
E(L^hv)=J(Lv),\qquad
j(Lv)=L^hv.}
\tag{25b}
\]
Each entry of \(G\) is an ordered word of length \(h-1\). Repeatedly applying \(U_b(Lf)=\ell_bf\) to \(L^h\) leaves exactly \(L\) times the corresponding actual matching monomial, proving (25b) with the original gradient signs.

Finally
\[
\tau(L^hv)=hL\sum_i v_iP_i.
\tag{25c}
\]
The invariant body coefficient degree here is \(h+1\), still below its first relation \(h+2\). Hence multiplication by \(L\) is injective in this free polynomial space, and independence of the actual Pfaffians implies \(v=0\). Thus
\[
\boxed{
\mathscr O_{h-1}\text{ is injective on the actual trace-free }
b=0\text{ source in every channel}.}
\tag{25d}
\]
The whole invariant channel requires h words, but its last missed line is the traceful incoming family (25b), and (25c) excludes it from (5). This is an actual finite-versus-all-word improvement supplied by the incoming/trace interface. It does not evaluate the Green weight on the remaining observation image.

## Exact trace-free quotient

Take either
\[
\mathscr Y=\ker\tau,
\qquad\text{or}\qquad
\mathscr Y=\mathscr I^{\oplus q}\cap\ker\tau
\tag{26}
\]
when the full-ideal source inclusion is available. Both contain \(jZ_P\). Set
\[
\mathscr N=\mathscr Y\cap\ker\mathscr O,\quad
\mathscr W=\mathscr O(\mathscr Y)\cap\ker\mathscr D,\quad
\mathscr B_{\rm in}=\mathscr O(jZ_P).
\tag{27}
\]
Equations (11) and (25) give \(\mathscr B_{\rm in}\subseteq\mathscr W\). The complete trace-free quotient is
\[
\mathscr H_0=
\frac{\{y\in\mathscr Y:\mathscr D\mathscr O y=0\}}{jZ_P}.
\tag{28}
\]
It has an exact sequence
\[
\boxed{
0\longrightarrow
\frac{\mathscr N}{\mathscr N\cap jZ_P}
\longrightarrow\mathscr H_0
\xrightarrow{\ \mathscr O\ }
\frac{\mathscr W}{\mathscr B_{\rm in}}
\longrightarrow0.}
\tag{29}
\]
For its kernel, \(\mathscr O y=\mathscr O j\beta\) means
\(y-j\beta\in\mathscr N\). Surjectivity is the definition of \(\mathscr W\). All maps retain the actual source change and Green inverse.

The canonical-only quotient is different:
\[
\boxed{
0\longrightarrow
\operatorname{Tor}_1^S(A_\ell,\Lambda Z)_n
\longrightarrow
\frac{\{y\in\mathscr Y:\mathscr D\mathscr O y=0\}}
{j\Omega\mathbb U}
\longrightarrow\mathscr H_0
\longrightarrow0.}
\tag{30}
\]
Equation (13) identifies its left term through (14).

There is also a basis-independent trace description. On pure-factor homology the contraction descends to
\[
\overline c:
\frac{\ker\widehat K_E}{\operatorname{im}J}
\longrightarrow
\frac{W_0}{P^{\mathsf T}(\mathbb U\otimes\Lambda^2Z)},
\qquad[a]\longmapsto[c_Ea/h].
\tag{31}
\]
For the unrestricted choice in (26), \(\mathscr H_0\cong\ker\overline c\): if the trace class vanishes, subtracting the actual \(J\beta\) makes it literally zero; two such choices differ by \(JZ_P\). The restricted version is its corresponding full-ideal part.

## What finite observability would establish

Suppose a body theorem proves that \(\mathscr O_{h-1}\) is injective on the required full-ideal channels. Then the first term of (29) vanishes. The entire remaining equation is still
\[
\boxed{
\mathscr O(\mathscr Y)\cap\ker(\mathcal G\mathscr C)
=\mathscr O(jZ_P).}
\tag{32}
\]
Its left side keeps the complete nonedge inverse and the signed curvature coefficients. Its right side keeps exactly the allowed trace-free Jacobian boundaries. Injectivity of \(\mathscr O\) alone does not prove (32).

Equivalently, finite observation induces
\[
\mathscr Y/jZ_P\longrightarrow
\mathscr P_{h-1}/\mathscr O(jZ_P).
\]
The first term of (29) measures injectivity of this map. The second measures whether the actual descended Green weight is injective on its image. They are separate obligations.

Even faithful all-word observation cannot be required to vanish on every raw trace-free source: the q nonzero canonical vectors (10) are such sources, and all-word faithfulness gives a nonzero observation on each. They are removed by the incoming image, not by simultaneous primitive vanishing. Equation (25) identifies their actual cancellation.

Outside body types \(0\) and \((1,1)\), the trace-free incoming space is zero by (14). There (32) requires literal injectivity of the Green weight on the finite-observation image, still beyond finite observability itself.

These formulas connect the proposed detector mechanism to the true canonical-removed raw source. The unresolved part is the Green cancellation intersection (32), together with the separate traceful equation (6). No source invariance, positive Gram weight, independent-coefficient replacement, finite physical instance, numerical rank certificate, RESULT edit, or commit is used.
