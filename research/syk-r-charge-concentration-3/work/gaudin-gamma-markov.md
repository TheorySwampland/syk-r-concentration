# A dimension-weighted Markov identity for the actual gamma cofactor

Date: 2026-10-28. Status: the exact normalization and determinant identity below are proved; independent review pending. They do not establish the required nonzero value at infinity.

The actual gamma cofactor admits a canonical stochastic normalization using its Jack evaluation vectors. The resulting chain has one killing state and a specified starting state. Its absorption probability is one, but the desired cofactor is an amplitude at infinity, not that probability. This distinction keeps the remaining sign comparison explicit.

## Actual orthogonal matrix

Set \(p=n+1\ge2\) and retain

\[
T=T_n|_{\Lambda_p},\qquad
T_n=\sum_{j=0}^{n}\binom{2n}{j}^{-1}M_{e_j[2X]}h_j^\perp,
\qquad
\gamma_n=\langle q_p,T^{-1}e_p\rangle_{1/2},
\quad q_p=h_p[2X].
\]

Choose an orthonormal Jack basis \(J_\lambda\), \(\lambda\vdash p\), for the positive Fock form of parameter \(1/2\), with positive normalizations. Denote

\[
\mathsf r=(p),\qquad
\mathsf c=(1^p),\qquad
\mathsf h=(2,1^{p-2}).
\]

The row and column endpoint basis vectors are

\[
J_{\mathsf r}=q_p/\kappa,\qquad
J_{\mathsf c}=e_p/\rho,\qquad
\kappa=\sqrt{p+1},\quad \rho=\|e_p\|_{1/2}>0.
\tag{1}
\]

The [actual Jack cofactor note](gaudin-gamma-pairing.md) proves that \(T\) is entrywise nonnegative, lowers partition length by at most one, and has every principal minor strictly positive. These facts are used as accepted setup.

For a scalar \(s\), put

\[
q_p(s)=h_p[2sX],\qquad
(q_p(s))_\lambda=J_\lambda[1^s].
\]

The second equality follows from the reproducing property of the Fock form. Define the evaluation vectors

\[
v_\lambda=J_\lambda[1^n],\qquad
w_\lambda=J_\lambda[1^p].
\tag{2}
\]

Then \(v_{\mathsf c}=0\), \(v_\lambda>0\) for \(\lambda\ne\mathsf c\), and every \(w_\lambda>0\). For an elementary proof, expand the \(n\)-fold product of the positive one-row Jack generating function. Positive horizontal Pieri coefficients reach exactly the diagrams with at most \(n\) rows. With \(p\) factors every degree-\(p\) diagram is reached.

The exact functional identity in [gaudin-gamma-functional.md, equation (5)](gaudin-gamma-functional.md) gives

\[
\boxed{
T^{\mathsf t}v=w-\kappa e_{\mathsf r}.
}
\tag{3}
\]

No asymptotic dimension formula or replacement matrix is used.

## The canonical transient chain

Let \(U\) be the set of partitions of \(p\) other than \(\mathsf c\). Write the actual matrix as

\[
T=
\begin{pmatrix}
A&b\\
c^{\mathsf t}&d
\end{pmatrix},
\qquad A=T_{U,U}.
\]

Let \(V=\operatorname{diag}(v_\lambda)_{\lambda\in U}\) and
\(W=\operatorname{diag}(w_\lambda)_{\lambda\in U}\). Define

\[
\boxed{P=VAW^{-1}.}
\tag{4}
\]

This is an actual entrywise nonnegative matrix. Equation (3) implies

\[
\boxed{
\mathbf1^{\mathsf t}P
=\mathbf1^{\mathsf t}-\varepsilon_p e_{\mathsf r}^{\mathsf t},
\qquad
\varepsilon_p=\frac{\kappa}{w_{\mathsf r}}
=\frac{p+1}{\binom{3p-1}{p}}.
}
\tag{5}
\]

Indeed \(q_p[1^p]=h_p[1^{2p}]=\binom{3p-1}{p}\), which gives the last expression. Thus \(P\), with column-vector probability convention, is substochastic and loses mass only at the row endpoint \(\mathsf r\).

The chain is irreducible on \(U\). The \(j=1\) summand of \(T\) is a positive multiple of \(M_{q_1}M_{q_1}^*\). It connects, in both directions, any two partitions obtained from the same partition of size \(p-1\) by adding one box. Every partition in \(U\) can be joined to \((p)\) by repeatedly moving a removable lower-row box into the first row, without passing through \((1^p)\). All those transitions therefore occur with positive weight.

Since the finite irreducible chain has positive killing at \(\mathsf r\), every state eventually reaches the killing state and is absorbed. In particular,

\[
\rho(P)<1.
\tag{6}
\]

Also \(P\) is invertible and \(\det P>0\), because it is obtained from the positive-principal-minor matrix \(A\) by positive diagonal gauges.

The omitted column specifies the starting state exactly:

\[
\boxed{\frac{Vb}{w_{\mathsf c}}=e_{\mathsf h}.}
\tag{7}
\]

To prove this, use the actual identity
\(T_ne_p=e_p+(p_1/n)e_{p-1}\).
The one-box Pieri rule makes its non-column part a positive multiple of the single hook \(J_{\mathsf h}\). Equation (3) at column \(\mathsf c\) gives
\(\sum_{\lambda\in U}v_\lambda b_\lambda=w_{\mathsf c}\), fixing that positive multiple in the normalized vector (7).

## Gamma as an absorption amplitude at infinity

Define the ordinary absorption-time generating function, starting at \(\mathsf h\), by

\[
\boxed{
H_p(z)
=z\varepsilon_p
e_{\mathsf r}^{\mathsf t}(I-zP)^{-1}e_{\mathsf h}.
}
\tag{8}
\]

It has nonnegative Taylor coefficients,

\[
H_p(z)=\sum_{k\ge0}
\varepsilon_p(P^k)_{\mathsf r,\mathsf h}z^{k+1},
\]

and (5)--(6) give \(H_p(1)=1\). The first nonzero coefficient occurs at degree \(p-1\): partition length must fall from \(p-1\) to one, at most one per transition, and the all-hook path supplies positive weight for the required \(p-2\) transitions followed by killing.

Let

\[
\sigma_p=d-c^{\mathsf t}A^{-1}b
=\frac{\det T}{\det A}>0.
\tag{9}
\]

Then the actual cofactor is exactly

\[
\boxed{
\gamma_n=\frac{H_p(\infty)}{\sigma_p}.
}
\tag{10}
\]

Here \(H_p(\infty)\) means the finite rational limit, which exists because \(P\) is invertible.

For the proof, block inversion gives

\[
(T^{-1})_{\mathsf r,\mathsf c}
=-\frac{(A^{-1}b)_{\mathsf r}}{\sigma_p}.
\]

Equations (4) and (7) imply

\[
(A^{-1}b)_{\mathsf r}
=\frac{w_{\mathsf c}}{w_{\mathsf r}}
(P^{-1})_{\mathsf r,\mathsf h}.
\]

Since \(e_p[1^p]=1\), one has \(\rho w_{\mathsf c}=1\). Multiplying by the endpoint normalizations in (1) yields

\[
\gamma_n
=-\frac{\varepsilon_p}{\sigma_p}
(P^{-1})_{\mathsf r,\mathsf h}.
\]

Finally \((I-zP)^{-1}=-z^{-1}P^{-1}+O(z^{-2})\), proving (10).

## The exact remaining determinant coefficient

Let \(M=|U|\), and set

\[
N_p(z)=
z\varepsilon_p\,
e_{\mathsf r}^{\mathsf t}\operatorname{adj}(I-zP)e_{\mathsf h}.
\]

Then \(\deg N_p\le M\), while \(\det(I-zP)\) has degree exactly \(M\). Formula (10) is equivalently

\[
\boxed{
\gamma_n=
\frac{[z^M]N_p(z)}
{\sigma_p(-1)^M\det P}.
}
\tag{11}
\]

Therefore the actual scalar is nonzero precisely when the absorption numerator has its full possible degree. Every quantity in (11) is fixed by the actual reciprocal-binomial Pieri matrix.

The positivity of the absorption coefficients and \(H_p(1)=1\) do not determine this leading coefficient. They control the power series within its probability domain; they do not prevent cancellation in the rational limit at infinity. Likewise, the positive first coefficient at degree \(p-1\) is a forward-transfer statement and does not establish (11).

The exact repeated-channel cancellations and remaining mixed minors are treated in [gaudin-pieri-path-comparison.md](gaudin-pieri-path-comparison.md). A proof that the leading coefficient in (11) survives would decide the first uncovered block. No such comparison is established here.

No finite physical instance, numerical rank, parameter enumeration, result-record edit, or repository commit is used.
