# Codimension and squared gap integrability

Status: the new global codimension-two theorem does not by itself imply squared-gap integrability. A homogeneous absolutely irreducible polynomial example also shows that the discriminant restriction argument cannot be upgraded to codimension three using only the available diagonal rank-three witnesses. These are exact limitations of those inference steps, not counterexamples to the quartic SYK conjecture or to a possible stronger theorem using its matrix structure. The derivation has not received independent review.

The [entry](../ENTRY.md) was reread in full. The relevant positive result is [global absence of singular spectral curvature](global-degeneracy-curvature.md): every singular Ky Fan Hessian mass vanishes, eigenvalues lie in Gaussian $W^{2,1}$, and quartic diagonals lie in $W^{1,1}$.

## A nonnegative irreducible polynomial with two kinds of real stratum

Consider

$$
q(a,b,c,d,e)=a^2(b^2+c^2)+d^2e^2.
\tag{1}
$$

This polynomial is homogeneous, nonnegative on $\mathbb R^5$, and absolutely irreducible. For the last assertion, view it as a quadratic in $d$ over $\mathbb C(a,b,c,e)$. Reducibility would require $b^2+c^2=(b+ic)(b-ic)$ to be a square in that rational function field. The two distinct linear factors have odd valuations, so it is not a square. The polynomial is primitive in $d$ because $e^2$ and $a^2(b^2+c^2)$ have no common factor; Gauss's lemma proves irreducibility over $\mathbb C$.

On the linear subspace $\mathcal A=\{b=c=0\}$,

$$
q|_{\mathcal A}=d^2e^2.
\tag{2}
$$

Thus the restriction consists of distinct real linear factors, each of multiplicity exactly two. At a generic point of $d=0$ in $\mathcal A$, where $a,e\ne0$, the normal quadratic form in $(b,c,d)$ is

$$
a^2b^2+a^2c^2+e^2d^2,
$$

which has rank three. The analogous statement holds at generic points of $e=0$ with $a,d\ne0$.

Nevertheless, the complete real zero set is

$$
\{q=0\}
=\{a=d=0\}\cup\{a=e=0\}
\cup\{b=c=d=0\}\cup\{b=c=e=0\}.
\tag{3}
$$

The first two components have codimension two. At a generic point of $\{a=d=0\}$ with $e\ne0$ and $b^2+c^2>0$, the normal quadratic form is only

$$
(b^2+c^2)a^2+e^2d^2.
$$

Thus the same absolutely irreducible nonnegative polynomial has rank-three real zero strata through all its generic restricted crossing points and separate rank-two strata elsewhere.

This example possesses the algebraic properties used in the global discriminant proof, and it even strengthens them by absolute irreducibility and rank-three normal forms at generic restricted zeros. Those properties still do not exclude real codimension-two strata. The polynomial is not asserted to be the discriminant of a linear quartic Clifford family. Its role is to identify what an attempted algebraic upgrade would still need: a further restriction coming from that matrix family, not only the diagonal factorization or the existence of complex virtual quadratures at selected crossings.

## A linear Hermitian cone at the integrability threshold

The difference between first- and second-gap moments is visible in the elementary Hermitian linear family

$$
H(x,y)=x\sigma_x+y\sigma_z,
\qquad (x,y)\sim N(0,I_2).
\tag{4}
$$

Its degeneracy set is the origin, of codimension two, and its eigenvalues are $\lambda_\pm=\pm r$, $r=\sqrt{x^2+y^2}$. Their weak Hessians have no singular measure and are locally integrable, since their size is $O(r^{-1})$ in two dimensions. This is the same regularity level established for the quartic eigenvalues.

For the source $\sigma_x$, the upper eigenstate diagonal is

$$
a_x=\partial_x\lambda_+=\frac{x}{r}.
$$

Its gradient satisfies

$$
\nabla a_x=\left(\frac{y^2}{r^3},-\frac{xy}{r^3}\right),
\qquad
|\nabla a_x|^2=\frac{y^2}{r^4}.
$$

The first derivative is locally integrable, but its squared norm has a logarithmic divergence:

$$
\int_{r<\epsilon}|\nabla a_x|^2\,dx\,dy
=\left(\int_0^{2\pi}\sin^2\theta\,d\theta\right)
\int_0^\epsilon\frac{dr}{r}
=\infty.
\tag{5}
$$

The Gaussian density is bounded above and below near the origin, so $a_x\notin W^{1,2}(\gamma_2)$ despite $a_x\in W^{1,1}(\gamma_2)$.

The actual noise matrix elements have the same threshold. In the eigenbasis of (4),

$$
c_{+-}=|\langle+|\sigma_x|-\rangle|^2+
|\langle+|\sigma_z|-\rangle|^2=1,
\qquad \lambda_+-\lambda_-=2r.
$$

Hence

$$
\mathbb E\frac{c_{+-}}{|\lambda_+-\lambda_-|}<\infty,
\qquad
\mathbb E\frac{c_{+-}}{|\lambda_+-\lambda_-|^2}=\infty.
\tag{6}
$$

This is not a quartic model. It establishes that absence of singular Hessian mass, weighted first-gap integrability, and codimension two are insufficient inputs for the stronger Dirichlet conclusion.

## Consequence for the remaining route

The source and dephased-flow arguments can use the proved $W^{1,1}$ regularity and the global absence of hypersurface degeneracies. They cannot replace a squared-gap estimate by the codimension theorem. Even a pathwise noncollision statement for an elliptic coefficient diffusion does not supply the missing expectation: paths can avoid a polar set while its small neighborhoods produce the divergence in (5)–(6).

A successful $W^{1,2}$ argument must control the actual normal behavior of eigenprojectors and noise matrix elements on every relevant stratum, including singular higher-order strata. Proving transverse codimension-three behavior on a dense collection of known crossings would not by itself provide that control.
