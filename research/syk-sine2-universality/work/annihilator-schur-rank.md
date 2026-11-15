# Schur rank witnesses in the quartic annihilator

Date: 2026-11-15. The entry was reread in full. Status: the previous annihilator witness is extended to compressed zero eigenspaces of controlled dimension and to nonmonomial stabilizing involutions. General finite central density remains unresolved.

## Result and convention

Work in the actual unnormalized quartic space \(\mathcal V_4\), with a quartic-flat positive-parity unit vector \(\psi\). Its full real annihilator is

\[
\mathcal A_\psi=\{H\in\mathcal V_4:H\psi=0\}.
\]

Suppose \(U,V\in\mathcal V_4\) are commuting Hermitian involutions, and

\[
S=VU,\qquad S\psi=\psi.
\tag{1}
\]

Then

\[
K=V-U=V(I-S)\in\mathcal A_\psi.
\]

Let \(P_\pm=(I\pm S)/2\). Assume \(H_0\in\mathcal A_\psi\) has a simple zero globally. Define

\[
z=\dim_{\mathbb C}\ker(P_+H_0P_+|_{P_+\mathcal H_+})-1,
\tag{2}
\]

subtracting the known vector \(\psi\). The compression is allowed to have extra zero eigenvectors.

Suppose there is an \(m\)-dimensional real subspace

\[
\mathcal U\subset
\operatorname{span}_{\mathbb R}\{Q_A\psi:|A|=4\}
\cap P_-\mathcal H_+
\]

which is invariant under \(V\). Then the annihilator contains a simple-zero Hamiltonian with eigenvalue Hessian rank at least

\[
\boxed{m-2z.}
\tag{3}
\]

In particular, if \(m-2z\geq3\), the [fixed-state rational-minor criterion](annihilator-cubic-test.md) excludes a persistent indefinite rank-two product node at every simple-zero member of \(\mathcal A_\psi\).

The factor two in (3) is necessary in this argument: the Schur correction has complex rank at most \(z\), and its real quadratic-form rank can be \(2z\). No unproved real-matrix representation is assumed.

## Proof of the Schur rank estimate

Set \(H_t=H_0+tK\). It stays inside \(\mathcal A_\psi\). On \(\psi^\perp\), the determinant \(\det(H_t|_{\psi^\perp})\) is a polynomial in \(t\), nonzero at \(t=0\). Therefore \(H_t\) has a simple zero for all but finitely many real \(t\), including arbitrarily large \(t\).

Decompose the positive sector orthogonal to \(\psi\) into the kernel \(Z\) of the compressed \(H_0\), of complex dimension \(z\), and its orthogonal complement \(Y\), where that compression is invertible. In the order \(Y\oplus Z\oplus P_-\mathcal H_+\), eliminate the invertible \(Y\) block. Since \(Z\) is the kernel of the entire compressed positive-sector matrix, its coupling to \(Y\) is zero. The remaining Schur matrix has the form

\[
\begin{pmatrix}
0&B\\
B^*&D_t
\end{pmatrix},
\qquad
D_t=2tV+C,
\tag{4}
\]

where \(C\) is fixed and Hermitian. The involution \(V\) commutes with \(S\), so it preserves the negative sector and is invertible there.

For sufficiently large \(|t|\),

\[
D_t^{-1}=\frac1{2t}V+O(t^{-2}).
\tag{5}
\]

For those \(t\) where \(H_t\) is also simple-zero, the Schur complement \(-BD_t^{-1}B^*\) on \(Z\) is invertible. The negative-sector block of the full reduced inverse is exactly

\[
R_{--}(t)
=D_t^{-1}
-D_t^{-1}B^*(BD_t^{-1}B^*)^{-1}BD_t^{-1}.
\tag{6}
\]

Thus \(R_{--}(t)-D_t^{-1}\) has complex rank at most \(z\), independently of how large its norm becomes. In particular, no nondegeneracy assumption on the leading matrix \(BVB^*\) is needed.

Choose a real-orthonormal basis \(v_1,\ldots,v_m\) of \(\mathcal U\). Because \(V\) preserves \(\mathcal U\), is Hermitian, and satisfies \(V^2=I\), the real matrix

\[
G_{ab}=\operatorname{Re}\langle v_a,Vv_b\rangle
\]

is an invertible symmetric involution. By (5), the real compression of \(D_t^{-1}\) to \(\mathcal U\) is \((2t)^{-1}G+O(t^{-2})\), hence has rank \(m\) for sufficiently large \(|t|\).

The correction in (6), when viewed as a real symmetric form, has rank at most \(2z\). Therefore the real compression of \(R_{--}(t)\) has rank at least \(m-2z\). Pulling this form back through any coefficient directions mapping onto \(\mathcal U\) gives the same lower rank bound for the eigenvalue Hessian

\[
\operatorname{Hess}\lambda_t[a,b]
=-2\operatorname{Re}\langle T a,R(t)T b\rangle.
\]

This proves (3).

## Larger octad frame

For the octad case, let \(C=A\sqcup A'\), with \(|A|=|A'|=4\), take \(V=Q_A\), and choose the sign of \(U=Q_{A'}\) so that \(S=VU\) is the stabilizing octad. Fix \(j\in A'\).

For every two-element \(F\subset A\) and every \(k\notin C\), define

\[
v_{F,k}=Q_{F\cup\{j,k\}}\psi.
\tag{7}
\]

All \(6(N-8)\) vectors are real-orthonormal. Every two supports share \(j\), so a distinct pair has intersection size one, two, or three. Odd intersections give a purely imaginary Gram entry, and intersection two gives a vanishing quartic expectation. Each vector has norm one.

They lie in the negative \(S\) sector because the support in (7) intersects the octad in three indices. Multiplication by \(V\) replaces \(F\) by \(A\setminus F\), with a real sign, preserving their span. Hence

\[
m=6(N-8).
\tag{8}
\]

Consequently, for a simple-zero \(H_0\) with this stabilized state,

\[
z\leq3(N-8)-2
\tag{9}
\]

suffices to exclude persistent indefinite rank-two product nodes throughout \(\mathcal A_\psi\).

The earlier condition required \(z=0\). Estimate (9) permits a linearly growing extra kernel in the sector compression. For \(N=26\), it permits \(z\leq52\), or total positive-compression corank at most \(53\). This is a genuine enlargement of the admissible critical stratum; it is not an assertion that every compression has such a small kernel.

## Nonmonomial stabilizing involution

The argument is not restricted to a single octad monomial. Choose pairwise disjoint index sets

\[
A,\quad\{j\},\quad T,\quad R,
\qquad |A|=4,\quad |T|=|R|=3.
\]

Put

\[
V=Q_A,\qquad
U_1=Q_{\{j\}\cup T},\qquad
U_2=Q_{\{j\}\cup R}.
\]

The matrices \(U_1,U_2\) anticommute because their supports meet only at \(j\). Each commutes with \(V\). Therefore

\[
U_\theta=\cos\theta\,U_1+\sin\theta\,U_2
\]

is a quartic Hermitian involution commuting with \(V\), and

\[
S_\theta=VU_\theta
\tag{10}
\]

is a Hermitian involution of pure Clifford grade eight. For \(\sin\theta\cos\theta\neq0\), its eight-form has essential support dimension eleven, not eight: it is a common five-form wedged with a sum of two disjoint three-forms. Thus it cannot be carried to a single octad monomial by a Spin rotation.

If \(S_\theta\psi=\psi\), then \(K=V-U_\theta\) is an actual quartic annihilator. Fix the same \(j\), and use

\[
v_{F,k}=Q_{F\cup\{j,k\}}\psi,
\quad |F|=2,\ F\subset A,\quad
k\notin A\cup\{j\}\cup T\cup R.
\]

These vectors are again real-orthonormal. Their quartics commute with \(V\) and anticommute with both \(U_1,U_2\); they therefore lie in the negative \(S_\theta\) sector. Their span is invariant under \(V\), with

\[
m=6(N-11).
\tag{11}
\]

For a simple-zero \(H_0\) with this state, the sufficient compression condition is now

\[
z\leq3(N-11)-2.
\tag{12}
\]

This excludes the persistent rank-two branch without requiring any individual octad to stabilize \(\psi\).

### Quartic-flat states with this stabilizer

The state condition in (10) is compatible with actual quartic flatness. For example, at \(N=50\), start from two Golay \(24\)-Majorana block states and a final parity-fixed pair, as in the established code construction. Let \(\psi_0\) be their product. Choose an octad in the first block, partition it as \(A\sqcup\{j\}\sqcup T\), and choose \(R\) in the second block. Adjust a monomial sign so \(VU_1\psi_0=\psi_0\).

Since \(U_2U_1\) is anti-Hermitian and squares to \(-I\), define

\[
\psi_\theta=e^{(\theta/2)U_2U_1}\psi_0.
\tag{13}
\]

Conjugation sends \(U_1\) to \(U_\theta\) while leaving \(V\) fixed, so \(S_\theta\psi_\theta=\psi_\theta\).

The state \(\psi_\theta\) remains quartic-flat. The generator \(U_2U_1\) is a degree-six monomial supported on three indices in each Golay block. A quartic commuting with it is unchanged. An anticommuting quartic is rotated into a combination of itself and a monomial of grade four or eight. The grade-four expectation vanishes in \(\psi_0\). In the grade-eight case the resulting support necessarily meets both Golay blocks, whereas every weight-eight stabilizer of their direct-sum code lies wholly in one block; its expectation therefore vanishes too.

For nontrivial \(\theta\), (13) is a superposition of two orthogonal product states with opposite block parities, and is entangled across the two blocks. This construction demonstrates that the nonmonomial state hypothesis is not vacuous. It does not establish the compressed-corank bound for a simple-zero Hamiltonian with that state; that remains a separate condition in the theorem.

## Stabilizer compression has no additional common kernel

There is a further exact statement for a quartic-flat Majorana stabilizer state with even self-dual code \(C\). Fix a stabilizing octad \(c\), and let \(C_8\) be the span of all weight-eight codewords.

The [complete annihilator description](full-quartic-critical.md) gives generators

\[
K_{d,A}=Q_A(I-S_d),
\qquad d\in C,\ |d|=8,\quad A\subset d,\ |A|=4.
\]

All stabilizers commute. If \(|A\cap c|\) is odd, the compression of \(K_{d,A}\) to \(S_c=+1\) vanishes. If that intersection is even, \(Q_A\) preserves the sector and is invertible there. In the latter case the compressed generator has kernel exactly the joint \(S_c=+1,S_d=+1\) space.

For every octad \(d\), at least one even-intersection tetrad \(A\subset d\) exists. Indeed \(r=|c\cap d|\) belongs to \(\{0,2,4,6,8\}\), and one may choose an even integer

\[
\max(0,r-4)\leq a\leq\min(4,r),
\]

then take \(a\) indices from \(c\cap d\) and \(4-a\) from \(d\setminus c\). Thus every weight-eight stabilizer constraint survives the compression through some actual annihilator direction.

It follows that the common kernel of the complete compressed annihilator equals the joint prescribed eigenspace of all weight-eight stabilizers and parity:

\[
\dim_{\mathbb C}
\bigcap_{H\in\mathcal A_\psi}
\ker(P_+HP_+|_{P_+\mathcal H_+})
=2^{N/2-1-\dim C_8}.
\tag{14}
\]

If a globally simple-zero annihilator exists, the earlier necessary condition \(C_8=C_0\) holds, where \(C_0\) is the doubly-even subcode of dimension \(N/2-1\). Equation (14) then says that the compressed annihilator has only the line \(\mathbb C\psi\) in its common kernel. There is no additional universally protected kernel caused by octad compression.

This is not yet a generic-corank estimate. In a stabilizer eigenbasis, each surviving generator is a matching with unit-modulus phases on the vertices satisfying \(S_d=-1\), and it vanishes on the other vertices. The coefficient of one matching is shared by all its edges. When \(C_8=C_0\), the state \(\psi\) is the only isolated vertex of this compressed matching family. Proving a small generic kernel requires controlling the rank of these correlated matching sums; the absence of isolated vertices or a common kernel does not establish that rank.

### Every other vertex lies in a four-clique

The compressed graph has a stronger property than absence of isolated vertices. Label stabilizer eigenvectors by characters \(\chi\) of \(C\), with \(\chi(p)=\chi(c)=1\), and let the prescribed state be the trivial character. When \(C_8=C_0\), every nontrivial such character has \(\chi(d)=-1\) for some octad \(d\).

Inside \(d\), choose three disjoint pairs \(E_1,E_2,E_3\), each meeting \(c\) evenly. This is always possible: if \(|c\cap d|\) is \(0,2,6,\) or \(8\), one of the two parts has at least six elements; if it is \(4\), choose two pairs from one part and one pair from the other. Set

\[
A_1=E_1\cup E_2,\qquad
A_2=E_1\cup E_3,\qquad
A_3=E_2\cup E_3.
\]

All three corresponding annihilators \(K_{d,A_i}\) survive compression. Their character translations

\[
\alpha_i(e)=(-1)^{|A_i\cap e|}
\]

satisfy \(\alpha_1\alpha_2=\alpha_3\). None is trivial, and they are pairwise distinct, because a trivial translation would put one of the weight-four \(A_i\) in the self-dual code. Thus the characters

\[
\chi,\quad\chi\alpha_1,\quad\chi\alpha_2,\quad\chi\alpha_3
\]

are four distinct vertices. They all remain in the selected parity and octad sector, and all have value \(-1\) on \(d\), since \(|A_i\cap d|=4\). The three genuine annihilators supply the three matchings of a complete graph on these four vertices.

Hence every nontrivial compressed vertex lies in a four-clique. No nontrivial component can be bipartite, so a vertex-bipartition explanation of a forced zero mode is unavailable here. This still does not prove that the correlated matrix pencil has a small generic kernel; a nonvanishing-minor argument is a separate requirement.

## Remaining limitation

The full critical-eigenstate problem has not been reduced to one of these involution pairs. Even when such a pair exists, the extra compressed kernel \(z\) may exceed the protected tangent dimension. A simple zero of the full Hamiltonian only forces the coupling out of that extra kernel to be injective; it does not by itself supply the linear bound (9) or (12).

The new rank estimate isolates this issue sharply and avoids assuming that a leading Schur form is invertible. It supplies actual quartic witnesses on a broader set of critical strata, while leaving unrestricted critical states, lower-Hessian-rank germs, and multiple-zero configurations unresolved.
