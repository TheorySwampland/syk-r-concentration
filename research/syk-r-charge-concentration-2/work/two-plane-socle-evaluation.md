# Two-plane gaps sharpen the last-generator bound

Date: 2026-10-22. Author: Lacia research team. Status: proved interpolation and rank-one bounds under the stated actual quotient hypothesis; no uniform bound on quotient-kernel growth and no new RC vanishing. The entry was reread in full. No finite-parameter rank computation or enumeration was performed.

Retain odd \(q\ge5\), \(n=3q+1\), \(E=\Lambda V\), \(\beta\in E_q\), and \(Q=E/(\beta)\). Assume
\[
\beta\bmod U:\Lambda^{q-1}(V/U)\longrightarrow\Lambda^{2q-1}(V/U)
\quad\text{is injective for every two-plane }U.
\tag{1}
\]
Write
\[
G_\beta=\frac{\operatorname{Ann}(\beta)^{q+2}}
{V\operatorname{Ann}(\beta)^{q+1}},\qquad
g_\beta=\dim G_\beta,\qquad
\rho_x=h_{\beta\bmod x}^q-h_\beta^q,\qquad
\rho=\min_{x\ne0}\rho_x.
\]
The [preceding note](all-line-socle-gap.md#bound-from-the-two-plane-gap) proves \(g_\beta\le n\rho_x\). The stronger conclusions are
\[
\boxed{g_\beta\le\min\{2q\rho,\ (2q-1)\rho+1\},}
\tag{2}
\]
and
\[
\boxed{\rho=1\quad\Longrightarrow\quad g_\beta\le1.}
\tag{3}
\]
As before, \(\rho=0\) gives \(g_\beta=0\).

## Residual primitive evaluation

Put \(d=2q-1\) and \(\mathcal Z=\operatorname{soc}(Q)_d\). Top-wedge duality gives \(\mathcal Z\cong G_\beta^*\). For a line \(x\), let \(\gamma=\beta\bmod x\). A socle representative \(z\in E_d\) has a primitive
\[
xz=\beta P_x,\qquad P_x\in E_q.
\]
Reducing modulo \(x\) makes \(\overline P_x\) a \(\gamma\)-cycle. Its class defines a canonical map
\[
\epsilon_x:\mathcal Z\longrightarrow
H_\gamma^q/\operatorname{im}(H_\beta^q),
\qquad [z]\longmapsto[\overline P_x].
\tag{4}
\]
Changing \(P_x\) adds a \(\beta\)-cycle, and changing \(z\) by \(\beta h\) changes \(P_x\) by \(-xh\); hence both choices disappear in (4). The cone sequence makes \(H_\beta^q\to H_\gamma^q\) injective, so the target has dimension \(\rho_x\).

Crucially,
\[
\boxed{\ker\epsilon_x=\mathcal Z\cap(xQ)_d.}
\tag{5}
\]
If the residual primitive is zero, one may change \(P_x\) by a \(\beta\)-cycle so that \(P_x=xa\). Then \(x(z+\beta a)=0\), so \(z+\beta a\) is divisible by \(x\). Conversely, a representative \(z=xb+\beta a\) admits \(P_x=-xa\), whose residual class is zero.

## Intersection of vector ideals

For independent \(x_1,\ldots,x_k\), hypothesis (1) gives the exact degree-\(d\) identity
\[
\boxed{
\bigcap_{i=1}^k(x_iQ)_d
=(x_1\cdots x_kQ)_d.
}
\tag{6}
\]
Here is an induction that retains the actual principal boundary. Suppose \(P=x_1\cdots x_{k-1}\) and a class has representatives
\[
z=Pa+\beta h=x_kb+\beta t,
\qquad h,t\in E_{q-1}.
\]
Then \(\beta(h-t)\in(P,x_k)\subset(x_i,x_k)\) for every \(i<k\). Injection in the quotient by \(\langle x_i,x_k\rangle\) forces
\[
h-t\in\bigcap_{i<k}(x_i,x_k)=(P,x_k).
\]
The final equality is the elementary monomial-ideal identity in an exterior basis extending the independent vectors. Write \(h-t=Pc+x_ke\), omitting a term when its required degree is negative. The common primitive \(h'=h-Pc=t+x_ke\) makes \(z-\beta h'\) belong to both \((P)\) and \((x_k)\), hence to \((Px_k)\). This proves the nontrivial inclusion in (6); the reverse inclusion is immediate.

Combining (5)–(6), residual evaluations on \(k\) independent lines have common kernel contained in
\[
(x_1\cdots x_kQ)_d.
\]
Its dimension is at most \(\binom{n-k}{d-k}\) when \(k\le d\), and is zero when \(k=d+1=2q\). The minimum of \(\rho_x\) holds on a nonempty open of projective directions, so one may choose any required number of independent lines there. Consequently
\[
g_\beta\le
k\rho+\binom{3q+1-k}{2q-1-k}
\quad(0\le k\le2q-1),
\tag{7}
\]
and \(g_\beta\le2q\rho\). Taking \(k=2q-1\) proves (2).

## The quotient kernel sheaf

Let \(H^p=H_\beta^p\) and \(S=\operatorname{Sym}(V^*)\). On \(\mathbb P(V)\), multiplication defines
\[
\mathcal F=
\ker\left[
\frac{H^{q+1}\otimes\mathcal O}
{\mathcal O(-1)\otimes H^q}
\longrightarrow H^{q+2}\otimes\mathcal O(1)
\right].
\tag{8}
\]
The denominator is a subbundle. Indeed, \(x:H^q\to H^{q+1}\) is injective for every \(x\ne0\): if \(x\eta=\beta u\), degree-two injection gives \(xu=0\), hence \(u=\lambda x\); then \(\eta+\lambda\beta\) is a line-factor degree-\(q\) cycle and must be zero by the all-line consequence of (1).

Thus (8) is the kernel of a map between vector bundles, and is reflexive. Its generic rank is \(\rho\), since the cone identifies \(\ker(x:H^{q+1}\to H^{q+2})\) with \(xH_{\beta\bmod x}^q\), and the denominator has rank \(h_\beta^q\). This assertion concerns the generic rank of the sheaf. It does not assume that all pointwise kernels have constant dimension.

For clarity, the relevant actual principal BGG calculation is
\[
H^0(\mathcal F(1))=0,\qquad
H^0(\mathcal F(2))\cong G_\beta^*.
\tag{9}
\]
The first two cohomology groups here agree with the indicated graded pieces of the forward linear BGG homology at physical degree \(q+1\): taking global sections of the quotient in (8) introduces no \(H^1(\mathcal O(t-1))\) for \(t=1,2\).

One can verify the necessary transfer directly, without a constant-rank assumption. Let \(\ell=\sum_i x_i e_i\). The principal perturbation
\[
D=\beta\wedge-+\ell\wedge-
\]
is conjugate to the Koszul differential \(\ell\wedge-\) by the finite exponential of
\[
A_\beta=\frac1q\sum_i(\iota_i\beta)\wedge-\ \partial_{x_i},
\]
because \([A_\beta,\ell\wedge-]=\beta\wedge-\) and the next commutator is zero. Its total cohomology is therefore the residue field at the top exterior degree \(n\).

Filter by polynomial degree. The first page is \(S\otimes H^\bullet\), the next differential is \(\ell\), and
\[
d_2:\mathcal B_m^p\longrightarrow\mathcal B_{m+2}^{p-q+2}.
\tag{10}
\]
The lower gap and duality confine \(H^\bullet\) to \([q,2q+1]\); for \(q\ge5\), every differential \(d_r\), \(r\ge3\), leaves this interval. At physical degree \(q+1\), the polynomial-degree-one BGG group has no incoming \(d_2\) and no outgoing \(d_2\), and is not at the surviving total Koszul position. It must vanish. In degree two, the unique possible cancellation is the isomorphism
\[
d_2:\mathcal B^{2q-1}_0
\xrightarrow{\ \sim\ }\mathcal B^{q+1}_2.
\tag{11}
\]
Neither endpoint is the surviving Koszul position. The source is the vector socle of \(H^{2q-1}\), which equals \(\operatorname{soc}(Q)_{2q-1}\): a socle representative of \(Q\) is automatically a \(\beta\)-cycle, since every vector kills \(\beta z\), whose degree \(3q-1\) is below \(n\). This proves (9). The grading and conjugation are the same as in the [principal quadratic transfer](principal-quadratic-bgg-transfer.md), with the present dimension and support interval retained.

If \(\rho=1\), the rank-one reflexive sheaf \(\mathcal F\) on projective space is a line bundle \(\mathcal O(-a)\). The first vanishing in (9) forces \(a\ge2\), and hence
\[
g_\beta=h^0(\mathcal O(2-a))\le1.
\]
This proves (3).

## Scope

The first improvement uses the distributive intersection (6) inside the actual principal quotient. The second uses principal quadratic transfer and reflexivity, and remains valid even when pointwise critical kernels jump.

The conormal criterion \(R>2n^2+g_\beta\) now follows from
\[
R>2n^2+\min\{2q\rho,(2q-1)\rho+1\},
\]
or from \(R>2n^2+1\) on the stratum with generic \(\rho=1\). No uniform upper bound on \(\rho\) has been obtained. In particular, the actual skew middle map on each critical quotient gives only the parity constraint
\[
\rho_x\equiv\binom{3q}{q}-1-h_\beta^q\pmod2;
\]
when this is odd, \(\rho_x=0\) is impossible for every line. This parity condition and the bounds above do not exclude all remaining high-growth strata.

The rank-one proof also does not force \(a\ge3\), which would improve (3) to vanishing. On a projective line of quotient directions, write \(\beta=\theta+xA+yB+xyD\). The critical degree-\(q\) kernels are the radicals of the actual alternating pencil induced by \(sA+tB\) on \(H_\theta^q\). Hypothesis (1) controls the preceding degree on \(\theta\); it does not establish constant rank of this middle pencil. Its regular blocks can contribute a rank-jump divisor, so the determinant degree of the saturated critical kernel cannot be computed by silently dropping that divisor. No bound on this contribution sufficient to force \(a\ge3\) is supplied here.
