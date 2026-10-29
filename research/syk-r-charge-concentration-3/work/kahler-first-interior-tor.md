# The first interior critical scalar Tor

Date: 2026-10-28. Status: frozen at the Owner quota stop. The actual differential factorization, generic rank, complete critical Tor in the two stated charge sectors, and explicit cycle representatives below are proved. The computation concerns the scalar Pfaffian factor. It is not an interchange of a matrix image with Tor, and it does not determine the ordinary or corrected second compound.

The unit [entry](../ENTRY.md) was reread in full. The genuine ternary cycle resolution is retained from [spin-cycle-net.md](spin-cycle-net.md), the full charge convention from [kahler-body-parabolic.md](kahler-body-parabolic.md), and the actual nonempty invertible-matrix open from [kahler-cycle-extremal-sector.md](kahler-cycle-extremal-sector.md). The extreme-sector witness itself is not rederived.

## Actual net and critical slice

Put $q=2h+1$, $h\ge2$, and $L=2h+2$. Let $\Omega(x)=\sum_{j=1}^3x_jA_j$ be the actual height-three ternary cycle net on a q-dimensional auxiliary space U. Write $A_\ell=S/(P)$ for its scalar quotient. Its actual free resolution is

$$
0\longrightarrow S(-2h-1)
\longrightarrow S(-h-1)^q
\xrightarrow{\Omega}S(-h)^q
\longrightarrow S\longrightarrow A_\ell\longrightarrow0.
\tag{1}
$$

Let $Z=V\oplus Y$, with $\dim V=\dim Y=L$, and let the actual body forms be

$$
B_j=\sum_{a,b}b_{j,ab}x_a\wedge y_b.
\tag{2}
$$

Every S-variable has physical degree two. The body charge is $\delta=p-q'$ on $\Lambda^pV\otimes\Lambda^{q'}Y$; the symbol $q'$ here is a Hodge index and is distinct from the auxiliary dimension q.

Consider Tor in physical degree

$$
D=4h+4=2L,
\qquad \delta=L-2.
\tag{3}
$$

Tensoring the actual resolution (1) with the entire body and taking this bidegree gives exactly

$$
\boxed{
0\longrightarrow
U\otimes\Lambda^{L-1}V\otimes Y
\xrightarrow{\ \Omega(B)\ }
U^*\otimes\Lambda^LV\otimes\Lambda^2Y
\longrightarrow0,}
\tag{4}
$$

in homological positions two and one. The fixed coordinate identifications U and $U^*$ match those of $\Omega$.

Here the body degrees in positions $0,1,2,3$ are respectively $2L,L+2,L,2$. At charge $L-2$, the position-zero term vanishes because top body degree $2L$ has charge zero. The position-three term vanishes because $L-2\ge4$ whereas a body form of degree two has charge at most two. Thus (4) retains the entire incoming quotient: there is no incoming third term in this charge, for every $h\ge2$.

## Factorization through the settled matrix

Fix a volume $\operatorname{vol}_V$. Identify $V^*$ with $\Lambda^{L-1}V$ by $f\mapsto-\iota_f\operatorname{vol}_V$; L is even. With this convention, the actual extreme matrix is

$$
\mathcal F:U\otimes V^*\longrightarrow U^*\otimes Y,
\qquad
\mathcal F=\sum_{j=1}^3A_j\otimes b_j,
\tag{5}
$$

where $b_j(f)=\sum_{a,b}f(x_a)b_{j,ab}y_b$. The fixed volume line is suppressed in (5). The accepted witness proves that $\mathcal F$ is invertible on a nonempty open containing positive Hermitian, genuinely noncommuting body triples and genuine cycle nets.

The differential in (4) is exactly

$$
\boxed{
\Omega(B)=
(1_{U^*}\otimes\wedge_Y)
\circ(\mathcal F\otimes1_Y),}
\tag{6}
$$

with the same volume identification. To see this on a pure tensor, a body two-form first fills the unique missing V-slot and then wedges its Y-output with the already present Y-vector. All coefficient matrices in the first step are precisely those of (5). No independent matrix entries are substituted.

Consequently, whenever $\mathcal F$ is invertible, (6) is onto and

$$
\boxed{
\ker\Omega(B)
=(\mathcal F^{-1}\otimes1_Y)
\bigl(U^*\otimes\operatorname{Sym}^2Y\bigr).}
\tag{7}
$$

The symmetric tensors in (7) are the literal kernel of $Y\otimes Y\to\Lambda^2Y$. Formula (7) gives actual exterior cycles after restoring the volume identification. Its rational coefficients may be cleared with the determinant of $\mathcal F$ if a polynomial family of representatives is required.

## Uniform ranks and the complete quotient

The exact rank and kernel dimension in (4), on this open, are

$$
\operatorname{rank}\Omega(B)=q\binom L2,
\qquad
\dim\ker\Omega(B)=q\binom{L+1}{2}.
\tag{8}
$$

Since the incoming third term is zero, every nonzero class in (7) survives to the actual scalar Tor. Hence

$$
\boxed{
\operatorname{Tor}_2^S(A_\ell,\Lambda Z)_{2L,\,L-2}
\cong U^*\otimes\operatorname{Sym}^2Y
\quad\text{through the specified map (7)}.}
\tag{9}
$$

All the other Tor groups in this same physical-degree and charge slice vanish on the open. The same argument on the conjugate charge gives

$$
\boxed{
\dim\operatorname{Tor}_2^S(A_\ell,\Lambda Z)_{2L,\,-(L-2)}
=q\binom{L+1}{2},}
\tag{10}
$$

with the conjugate or transpose version of (7). For real Hermitian body data and real cycle coefficients, invertibility of the two extreme matrices is simultaneous; it is also part of the accepted witness.

Without assuming invertibility of $\mathcal F$, dimensions in (4) still give the uniform lower bound $q\binom{L+1}{2}$ for second Tor in each stated charge. The witnessed open proves equality and supplies the actual representatives, rather than only a capacity estimate.

The open can be intersected with the nonempty scalar toric/common-Kähler chamber as explained in [the scalar product model](kahler-scalar-derived-model.md). Thus these are genuine interior critical Tor classes even when scalar ample coordinates, all three body forms, and the actual edge forms are positive in the common real chamber. Scalar Hodge positivity does not make this three-operator Koszul quotient vanish.

## Scope relative to the even compound

The module in (9) is $A_\ell$, the scalar factor. It is not $M_1$, its cofactor-image presentation, or its derived image. The three even maps remain

$$
T=\Lambda^2\Omega(B),\qquad
K=T-\Omega c/h,\qquad
\mathscr R_2=T-\Omega c/(h-1).
\tag{11}
$$

Neither (6) nor the invertibility of $\mathcal F$ identifies their projected symmetric-square maps or their incoming quotients. In particular, the nonzero scalar Tor classes do not automatically survive the additional incidence, trace, or eta corrections of the full exterior differential. The result is the actual interior computation (4)--(10), not a family-wide RC obstruction.
