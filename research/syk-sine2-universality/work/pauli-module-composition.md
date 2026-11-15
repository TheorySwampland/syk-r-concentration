# Exact module composition for Pauli mean laws

Research date: 2026-11-15. Status: the composition identity and Gaussian-envelope closure theorem below are derived, pending independent review. They give an arbitrarily large structural class. They do not apply to a general graph merely because it contains small admissible induced subgraphs, and they do not prove the full quartic SYK density theorem.

## Module substitution

Let \(F\) be a graph on \(\{1,\ldots,r\}\), and let \(G_1,\ldots,G_r\) be graphs on disjoint nonempty vertex sets. The substituted graph

\[
G=F[G_1,\ldots,G_r]
\]

retains every internal edge of each \(G_a\), joins every vertex of \(G_a\) to every vertex of \(G_b\) when \(ab\) is an edge of \(F\), and has no cross edges otherwise. Thus each block has a uniform commutation or anticommutation relation with each other block.

Represent \(G\) by Hermitian involutions \(A_{a,i}\), with an edge denoting anticommutation, and take independent centered Gaussian coefficients. Set

\[
H_a=\sum_{i\in G_a}\sigma_{a,i}g_{a,i}A_{a,i},
\qquad
H=\sum_{a=1}^r H_a.
\]

Let \(\mu_a\) be the normalized mean spectral law of \(H_a\). Let \(T_1,\ldots,T_r\) be any Hermitian involutions realizing the outer graph \(F\). Then the exact identity is

\[
\boxed{\qquad
\mu_H
=
\mathbb E_{X_1,\ldots,X_r}
\mu_{\sum_a X_aT_a},
\qquad
X_a\ \text{independent},\quad X_a\sim\mu_a.
\qquad}
\tag{1}
\]

The right side uses independent scalar variables with the module mean laws. These variables are generally non-Gaussian. Equation (1) is an identity of annealed one-point spectral measures; it does not assert samplewise independence of module spectra or an identity of joint eigenvalue processes.

## Proof by ordered words

Uniform cross relations give

\[
H_aH_b=\epsilon_{ab}H_bH_a,
\qquad
\epsilon_{ab}=
\begin{cases}
-1,&ab\in E(F),\\
1,&ab\notin E(F).
\end{cases}
\tag{2}
\]

In particular, \(H_a^2\) commutes with every \(H_b\), though this fact alone does not establish statistical independence of their spectral measures.

For every integer \(k\), the internal Gaussian average is scalar:

\[
\mathbb E H_a^k=m_{a,k}I,
\qquad
m_{a,k}=\int x^k\,\mu_a(dx).
\tag{3}
\]

For odd \(k\), simultaneous sign reversal of the coefficients gives zero. For even \(k\), expand into words in the internal Pauli generators. A surviving Gaussian word has each coefficient index occurring evenly. Scalar commutation then pairs equal generators and reduces the word to a sign times the identity. This proves (3), including representations with additional algebraic relations.

Now expand \(H^k\) into words in the module labels. Reorder any word into increasing module order using (2). If module \(a\) occurs \(k_a\) times, the reordered word is a deterministic sign times

\[
\prod_{a=1}^r H_a^{k_a}.
\]

Independence of the coefficient blocks, followed by (3), makes its expectation the same sign times \(\prod_a m_{a,k_a}\,I\). If any \(k_a\) is odd this vanishes.

Perform the same word expansion for \(\sum_a X_aT_a\). The variables \(X_a\) are independent and symmetric, their moments are \(m_{a,k}\), and the involutions \(T_a\) have the same cross signs. Every word has the identical averaged value. Thus all normalized spectral moments agree.

Finally, the moments determine the laws. For each module,

\[
\|H_a\|\le\sum_i\sigma_{a,i}|g_{a,i}|,
\]

so \(\mu_a\) has a finite exponential square moment for a sufficiently small positive exponent. Since

\[
\left\|\sum_aX_aT_a\right\|\le\sum_a|X_a|,
\]

the replacement law also has a finite exponential square moment. Equality of moments therefore proves (1).

The same proof works with independent symmetric non-Gaussian internal coefficients whenever the necessary moments and determinacy hold. Gaussianity is used here to guarantee these conditions and the envelope estimates below.

## Positive comparison transfers a Gaussian kernel bound

For a fixed outer graph \(F\), define its scalar-input mean-law map by

\[
\Gamma_F(\mu_1,\ldots,\mu_r)
=
\mathbb E_X\mu_{\sum_a X_aT_a}.
\]

Suppose every input law has a Gaussian density envelope

\[
0\le\rho_a(x)\le B_a e^{-\alpha_a x^2},
\qquad B_a,\alpha_a>0.
\tag{4}
\]

Set

\[
s_a^2=\frac1{2\alpha_a},
\qquad
L_a=B_a\sqrt{\frac{\pi}{\alpha_a}}.
\]

The centered Gaussian density \(\phi_{s_a}\) satisfies
\(\rho_a\le L_a\phi_{s_a}\). Hence, for every Borel set \(I\),

\[
\Gamma_F(\mu_1,\ldots,\mu_r)(I)
\le
\left(\prod_{a=1}^rL_a\right)
\Gamma_F\bigl(N(0,s_1^2),\ldots,N(0,s_r^2)\bigr)(I).
\tag{5}
\]

The proof is simply the product density bound integrated against the nonnegative quantity
\(\tau\mathbf1_I(\sum_a x_aT_a)\). No monotonicity of density under adding a random matrix is assumed.

Suppose the Gaussian outer law, for these positive variances, has an envelope

\[
\rho_{F,s}(E)\le B_F(s)e^{-\alpha_F(s)E^2}.
\]

Equation (5) gives the output envelope

\[
\boxed{\qquad
\rho_{\rm out}(E)
\le
B_F(s)
\left(\prod_{a=1}^r B_a\sqrt{\frac{\pi}{\alpha_a}}\right)
e^{-\alpha_F(s)E^2}
\quad\text{for almost every }E.
\qquad}
\tag{6}
\]

Thus a Gaussian-input theorem for the outer graph automatically extends to independent symmetric inputs with Gaussian envelopes. A separate non-Gaussian spectral calculation for that outer graph is unnecessary.

Bounded density alone would not give the same Gaussian comparison, because its tails need not be dominated by any Gaussian. The global Gaussian-envelope upgrade proved in [density composition](density-composition.md) supplies exactly the stronger input needed here.

## Primitive graph with a proven envelope

Call a finite graph admissible if its independent Gaussian Pauli sum has a Gaussian envelope for every vector of positive coefficient variances.

The one-vertex graph is admissible. The two-vertex edgeless and complete graphs are admissible by convolution and radial addition, respectively, as proved in [Pauli averaging](pauli-averaging.md).

A noncograph primitive is the five-cycle \(C_5\). Label it

\[
0-1-2-3-4-0.
\]

In the universal chiral reduction, make coefficient \(0\) the scalar identity. If the original commutation signs are \(\epsilon_{ij}\), the four remaining orthogonal coefficients have signs

\[
\widetilde\epsilon_{ij}
=
\epsilon_{ij}\epsilon_{i0}\epsilon_{j0}.
\tag{7}
\]

Deleting vertex \(0\) leaves the path \(1-2-3-4\). Equation (7) switches the edges across the cut \(\{1,4\}\mid\{2,3\}\). The resulting edges are

\[
13,\quad 23,\quad 24,
\]

which form the path \(1-3-2-4\). The endpoint neighbors \(1,4\) yield skew-symmetric orthogonal coefficients, and \(2,3\) yield symmetric ones.

The [four-path angular-conditioning theorem](orthogonal-exception.md) handles every such signature and every positive variance vector. The independent scalar-shift bound then proves a finite central Poisson limit for the original five-generator Gaussian law. The envelope upgrade in [density composition](density-composition.md) makes \(C_5\) admissible.

More generally, the same conclusion holds for every rooted five-vertex graph whose deleted graph, switched across the neighbor/non-neighbor cut of its root, is \(P_4\). This is the precise primitive supplied by the orthogonal four-path theorem. An orthogonal four-path plus its independent scalar shift has five Hermitian coefficients; it should not be silently identified with a four-generator Hermitian path.

## Arbitrarily large composition class

Let \(\mathscr C\) be the smallest graph class containing one vertex and closed under:

* Disjoint union.
* Complete join.
* Substitution into \(C_5\).
* Optionally, substitution into any other rooted five-vertex primitive satisfying (7) with switched deleted graph \(P_4\).

Then every graph in \(\mathscr C\), with arbitrary fixed positive variances on its independent Gaussian coefficients, has a global Gaussian mean-density envelope.

The proof is induction on a substitution expression. Leaves have Gaussian laws. At an internal node, equation (1) replaces its modules by independent scalar variables with their mean laws. Their already established envelopes allow (5)–(6) to apply to the admissible outer graph. This gives an envelope at the node and closes the induction.

This class has arbitrarily large noncographs. For example, repeated substitution of a five-cycle into every vertex of another five-cycle gives \(5^d\)-vertex graphs at depth \(d\), all covered by the theorem. The constants can be propagated recursively through (6), but no useful bound uniform in depth or graph size is claimed.

For each resulting full Gaussian pencil, the general extended-limit theorem in [density geometry](density-geometry.md) supplies existence of the central Poisson boundary value, while the envelope makes it finite. The conclusion is

\[
c\in[0,\infty).
\]

Strict positivity is a separate issue and is false for some admissible graphs; a sufficiently large anticommuting family already has zero central density.

## Scope for SYK

The hypothesis concerns genuine graph modules: every vertex outside a module must have the same commutation sign with every vertex inside it. A collection of induced five-cycles with arbitrary cross edges does not satisfy (2), and neither the exact substitution formula nor the comparison theorem applies to that collection.

Accordingly, this is a structural criterion for arbitrarily large commutation graphs, not a proof that the full quartic SYK graph belongs to the class. That membership question requires an actual module decomposition. Even when the criterion applies, it controls the annealed one-point density only. It provides neither higher local counting moments nor a Sine₂ point-process theorem.
