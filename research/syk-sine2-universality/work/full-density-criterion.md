# Full density criterion and the quantitative gap

Research date: 2026-11-15. Status: the full quartic determinant is proved irreducible over \(\mathbb C\), but the general finite-density clause remains open. The statements below distinguish this algebraic advance, the remaining finite-\(N\) theorem, and the stronger counting input needed by the microscopic loop argument. New derivations remain pending independent review.

## Irreducibility of the full quartic determinant

For every target \(N=8k+2\ge10\), the polynomial

\[
p(J)=\det H_+(J)
\]

in all independent complexified quartic coefficients is irreducible over \(\mathbb C\). The scalar normalization of \(H\) is irrelevant to this statement.

Put \(n=N/2\), and use commuting bilinears
\(Z_r=-i\gamma_{2r-1}\gamma_{2r}\).
The quartic coefficient space contains the Cartan family

\[
D(a)=\sum_{r<t}a_{rt}Z_rZ_t.
\]

On positive parity its eigenvalues are the linear forms

\[
\ell_s(a)=\sum_{r<t}a_{rt}s_rs_t,
\qquad
s\in\{\pm1\}^n,\quad \prod_rs_r=1.
\]

They are pairwise nonproportional. Equality of their coefficient vectors forces two sign patterns to differ only by a global sign; because \(n\) is odd, that changes parity. A negative proportionality is also impossible: the product of the three pair coordinates around any triangle is \(+1\), whereas global negation changes that product to \(-1\). All coefficients are signs, so these are the only possible proportionalities. Consequently

\[
p|_{\mathrm{Cartan}}=\prod_s\ell_s
\tag{I1}
\]

is a product of distinct, nonproportional linear factors.

Suppose \(p=FG\) is a nontrivial factorization. Since \(p\) is homogeneous, the factors can be taken homogeneous of positive degree. Restriction to the Cartan family gives two nonzero homogeneous polynomials whose product is (I1). Hence \(F|_{\mathrm{Cartan}}\), up to a nonzero constant, selects a nonempty proper subset \(S\) of the linear forms \(\ell_s\).

Now choose one off-diagonal quartic monomial \(Q\) with a nonzero occupation-bit flip mask \(m\). It is a signed permutation in the occupation basis, is Hermitian, and obeys \(Q^2=I\). The family \(D(a)+xQ\) splits into two-dimensional blocks pairing \(s\) with \(t=s\oplus m\). Thus

\[
p(D(a)+xQ)=
\prod_{\{s,t\}}
\bigl(\ell_s(a)\ell_t(a)-x^2\bigr).
\tag{I2}
\]

Each quadratic factor in (I2) is irreducible over \(\mathbb C\): \(\ell_s,\ell_t,x\) are three independent linear coordinates, and the quadratic form \(uv-x^2\) has rank three, whereas a product of two linear forms has rank at most two. Distinct unordered pairs give distinct quadratic factors, because their constant terms in \(x\) are products of distinct members of the pairwise nonproportional list in (I1).

Restricting \(F\) to this larger family, unique factorization therefore makes it a product of a subset of the quadratic factors in (I2). Setting \(x=0\) shows that the original subset \(S\) contains either both or neither member of every \(Q\)-pair.

Quartic monomials realize every two-bit flip mask: choose one Majorana from each of the two sites to be flipped and both Majoranas from a third site. There is such a third site because \(n\ge5\). The graph of two-bit flips on the positive-parity sign patterns is connected. Invariance of \(S\) under all these pairings forces it to be empty or the entire set, contradicting its construction. Therefore \(p\) is irreducible.

This proof uses the full coefficient space and applies at every target size. It excludes a nontrivial global factorization, in particular a global repeated determinant factor or a Pfaffian square for the complete quartic pencil.

### What irreducibility does not imply

Global polynomial irreducibility does not imply local analytic irreducibility or bounded spectral density. An irreducible hypersurface may have a nodal germ that factors into two analytic branches. Therefore the theorem does not yet exclude the persistent local product mechanism discussed below.

For a concrete spectral illustration outside SYK, the traceless real-symmetric linear pencil

\[
B(x,y,z)=
\begin{pmatrix}
z&x&x\\
x&0&y\\
x&y&-z
\end{pmatrix}
\]

has

\[
\det B=z(x^2-y^2)+2x^2y.
\tag{I3}
\]

This polynomial is irreducible over \(\mathbb C\): it is primitive and linear in \(z\), with coprime coefficients \(x^2-y^2\) and \(2x^2y\). At \((x,y,z)=(0,0,1)\), the zero eigenvalue is simple and has an indefinite nondegenerate Hessian in \(x,y\). Along \(x=y=0\), its critical value stays zero for all nearby \(z\). Parametric Morse splitting therefore gives a persistent product branch and logarithmically divergent central density under independent Gaussian parameters.

The example does not satisfy the full quartic or independent-Pauli hypotheses. It shows exactly why an additional local statement—such as normality plus further control of higher singularities, or the resolved-root bounds—is still required after the irreducibility theorem.

## An actual obstruction to an unweighted determinant threshold

The full quartic determinant has severe multiple-zero singularities away from the coefficient origin. This already prevents a uniform log-canonical or rational-singularity shortcut applied to the unweighted determinant.

In the same Cartan coordinates, take

\[
H_0=(Z_1-Z_2)(Z_3-Z_4).
\tag{I4}
\]

Its expansion is a sum of four quartic monomials. On the occupation basis it is nonzero exactly when \(z_1\ne z_2\) and \(z_3\ne z_4\). The remaining sites allow either needed parity because \(n\ge5\). Therefore

\[
\operatorname{rank}H_{0,+}=D/4,\qquad
\operatorname{nullity}H_{0,+}=3D/4.
\]

The multiplicity of \(p(J)=\det H_+(J)\) at this nonzero coefficient point is exactly \(r=3D/4\). It is at least \(r\) for every linear matrix perturbation of a matrix with nullity \(r\). Conversely, choose a Cartan perturbation \(V\) whose linear eigenvalue is nonzero on every zero state of \(H_0\), avoiding finitely many proper hyperplanes. The diagonal family \(H_0+tV\) then has determinant of order exactly \(t^r\).

For a polynomial germ in \(M\) complex variables with multiplicity \(r\), blowing up the point gives the upper bound

\[
\operatorname{lct}_{J_0}(p)\le\frac Mr
=\frac{4\binom N4}{3D}.
\tag{I5}
\]

At \(N=34\), the right side is \(46376/49152<1\), and it decreases along the subsequent target subsequence. Thus the actual full quartic zero fiber is not log canonical at this point for every target \(N\ge34\); in particular, a rational-singularity hypothesis for all determinant fibers cannot hold.

This is not a spectral-density counterexample. The determinant counts all \(r\) zero eigenvalues multiplicatively, while the spectral measure counts their individual branches additively. On the Cartan slice those branches are ordinary linear functions. Any spectral-incidence method must retain the eigenvalue weight that removes this determinant multiplicity; applying an unweighted determinant threshold is decisively insufficient for the actual SYK pencil.

## The theorem still needed

For the full normalized quartic family, write

\[
F_N(t)=\frac1D\mathbb E\operatorname{Tr}\mathbf1_{[-t,t]}(H),
\qquad
Q_N(s)=\mathbb E\tau e^{-sH^2}.
\]

Existence and positivity of the extended central boundary value have already been established. Its finiteness is equivalent to either of the following family-dependent bounds:

\[
F_N(t)\le K_Nt\quad(0<t<t_N),
\tag{1}
\]

or

\[
Q_N(s)\le C_N(1+s)^{-1/2}\quad(s\ge0).
\tag{2}
\]

Here all constants may depend arbitrarily on the fixed \(N\). The equivalence follows from integration of the spectral measure and from
\(F_N(t)\le e\,Q_N(t^{-2})\); the Poisson version is detailed in [density upper bound](density-upper-bound.md).

Neither a proof of (1) for all sufficiently large target \(N\), nor an actual full-q4 counterexample, was obtained in this batch. The rank, partial-trace, and graded constraints proved earlier do not yet imply (1).

## A possible Pauli theorem and its precise scope

A sufficient theorem would assert that every finite family of Hermitian involutions with scalar commutation signs,

\[
A_iA_j=\epsilon_{ij}A_jA_i,\qquad \epsilon_{ij}\in\{\pm1\},
\]

has

\[
\mathbb E\tau e^{-s(\sum_i\sigma_i g_iA_i)^2}
\le C_{\epsilon,\sigma}(1+s)^{-1/2}
\tag{3}
\]

for independent standard Gaussians and positive fixed variances. The full quartic ensemble is an instance. The mean law depends only on the commutation signs and the variances, so representation multiplicity cannot supply or remove this property.

The cograph theorem in [Pauli averaging](pauli-averaging.md) proves (3) for a recursive class, but the full quartic graph is outside that class. Arbitrary deterministic remainders cannot be inserted into (3); the earlier Clifford obstruction explicitly rules out that stronger claim.

[Pauli density bridge](pauli-density-bridge.md) records a universal real chiral representation of the candidate theorem and an exact nine-Pauli example. The example has a simple critical zero and eigenvalue Hessian of rank one. Thus a proof of (3) cannot rely on a universal assertion that every independent-Pauli critical simple zero has Hessian rank at least three.

The example is not a counterexample to (3): its null-Hessian variables have a nonzero cubic contribution. Those higher terms have to be included before concluding anything about density divergence. Nor is it a full quartic SYK counterexample.

## Why a weaker matrix-pencil replacement fails

The chiral representation does not permit one to discard the involutive Pauli structure and retain only a transpose-stable Gaussian matrix space containing the identity.

For an explicit obstruction, let

\[
J=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix},
\qquad
B(g,x,y)=gI_3+xJ+yJ^T,
\]

with independent real Gaussian \(g,x,y\). Its coefficient space contains \(I\) and is stable under transpose. Nevertheless,

\[
\det B=g(g^2-2xy).
\tag{4}
\]

At \((g,x,y)=(0,1,0)\), \(B=J\) has exactly one zero singular value and two nonzero singular values. In a sufficiently small neighborhood, their product stays bounded above and below. Therefore the smallest singular value is comparable to \(|\det B|\).

Use the local coordinate

\[
\widetilde y=y-\frac{g^2}{2x}.
\]

The Gaussian parameter density has a positive smooth Jacobian in this coordinate, and (4) becomes \(-2xg\widetilde y\). Consequently the local probability of a singular value below \(t\) has order \(t\log(1/t)\).

The Hermitian chiral pencil

\[
\begin{pmatrix}0&B\\B^T&0\end{pmatrix}
\]

thus has an infinite central mean density. The problematic repeated reverse-edge variable is part of this pencil; its coefficient matrices are not a family of Pauli involutions. Any general proof via the chiral reduction must preserve the stronger coefficient structure that this example lacks.

## The useful local refinement

[Full quartic criticality](full-quartic-critical.md) gives a sharper target than a uniform Hessian-rank bound.

At an analytic simple zero with indefinite Hessian rank two, analytic Morse splitting gives

\[
\lambda(x,y,w)=xy+h(w),
\qquad h(0)=0,\quad dh(0)=0.
\]

If \(h\) is not identically zero, local spectral density is bounded. One chooses a direction in which a finite derivative of \(h\) stays nonzero; the resulting uniform sublevel estimate makes
\(\int\log^+(1/|h(w)-E|)\,dw\)
bounded uniformly in small \(E\). This controls the logarithmic density of \(xy\) after averaging the remaining coordinates.

If \(h\equiv0\), a positive smooth parameter density produces \(t\log(1/t)\) mass. Thus the bad rank-two case is an exact persistent product branch, not merely an indefinite quadratic term at one point.

For rank one, higher-order residual terms likewise matter, but no comparable all-q4 classification was proved. Multiple zero eigenvalues still require a spectral-branch analysis. The resolved-root criterion in [critical stratum](critical-stratum.md) remains the complete formulation: each root chart must have \(\alpha>1\), or \(\alpha=1\) with only one minimizing divisor.

## An actual stabilizer obstruction, with its limit

The full-quartic-criticality note also proves an exact necessary condition for a quartic-flat Majorana stabilizer state to occur as a simple zero eigenvector.

Let \(C\) be its self-dual even code, with no weight-four word, and let \(C_8\) be the span of the weight-eight words. Every real quartic annihilator is generated by relations

\[
Q_A(I-S_c),\qquad c\in C,\quad |c|=8,
\]

where \(A\) is a tetrad inside \(c\), with the appropriate stabilizer sign. Real error cancellation comes from disjoint tetrads; the other relevant overlap relations carry imaginary phases.

The common kernel of all annihilators contains the simultaneous eigenspace fixed by \(C_8\) and total parity. In the target subsequence its dimension is

\[
2^{N/2-1-\dim C_8}.
\]

Therefore a simple zero requires \(C_8=C_0\), where \(C_0\) is the doubly-even subcode. This eliminates candidate simple critical states whose annihilators necessarily have a larger zero space. It does not bound the contribution of that larger zero space, or treat non-stabilizer critical eigenvectors. It supplies no general estimate in (1).

## Counting input for the microscopic trace

The coherent-loop question asks for more than finite \(c_N\) separately at every size. Put

\[
b_N=\pi Dd_N,\qquad
A_N(w)=\sum_{j=1}^D|b_N\lambda_j-w|^{-1},
\qquad w=u+iv,\quad v>0,
\]

and assume \(d_N\) is bounded above and below by positive constants. Define the unfolded count

\[
\mathcal N_N(R)=\#\{j:|b_N\lambda_j-u|\le R\}.
\]

A sufficient quantitative input, for each fixed \(p\ge1\), is

\[
\|\mathcal N_N(R)\|_{L^p}\le C_p R,
\qquad v\le R\le b_NE_0,
\tag{5}
\]

with a fixed \(E_0>0\) and constants uniform in \(N\). Constants depending on fixed \(w,p,E_0\) are harmless.

To see this, split the unfolded line into the central interval of radius \(v\), followed by dyadic shells. Up to radii of order \(b_NE_0\),

\[
A_N(w)
\le \frac{\mathcal N_N(v)}v
+\sum_{j=0}^{L_N}
\frac{\mathcal N_N(2^{j+1}v)}{2^jv}
+O(1),
\qquad L_N=O(\log D).
\tag{6}
\]

The final term is deterministic: outside a fixed unscaled spectral interval each summand is \(O(D^{-1})\), and there are \(D\) levels. Minkowski's inequality and (5) give

\[
\|A_N(w)\|_{L^p}=O_p(\log D)=O_p(N).
\tag{7}
\]

More generally, if the right side of (5) has an extra factor \(L_N^\ast\), then (7) becomes \(O_p(L_N^\ast N)\). For mobility bounded below, \(L_N^\ast=o(\sqrt N)\) is sufficient for the stated coherent prefactor of order \(N^{-3/2}\) to vanish.

An ordinary one-point Wegner bound supplies only the \(p=1\) version. Higher fixed moments require additional count information; for example, uniform factorial-moment estimates

\[
\mathbb E(\mathcal N_N(R))_r\le C_rR^r
\]

for every fixed integer \(r\), together with the first moment, imply (5) on \(R\ge v\). A one-point estimate alone cannot be promoted to these bounds by Jensen or a deterministic count bound without losing powers of \(D\).

Even the finite-\(N\) statement (1) is weaker: it permits an arbitrarily large \(K_N\) and an arbitrarily small neighborhood \(t_N\). It therefore supplies neither (5) nor a useful uniform estimate for (7).

## Conclusion of the batch

The full quartic determinant is irreducible, but its actual multiple-zero strata already violate the unweighted log-canonical threshold needed by one proposed shortcut. The all-\(N\) spectral upper bound (1) or (2) remains the missing density theorem. The general independent-Pauli heat estimate (3) remains a candidate, with its coefficient hypotheses now sharper. The simple-zero Hessian approach must retain higher-order residual terms, and the microscopic counting bridge requires uniform moment bounds rather than finite central values alone.
