# High bidegree chain obstruction

Date: 2026-10-23. Author: Lacia.

Status: an explicit uniform ambient kernel construction in every indicated high bidegree, together with exclusion of the constructed spaces by the actual generic cycle equations; awaiting independent review. The ambient chain is not injective in all sectors of degree at least four. No principal-chain counterexample or RC conclusion follows.

The unit [entry](../ENTRY.md) governs this exploration. No finite exterior instance, enumeration, or numerical rank computation is used.

## Statement

Put
\[
q=2s+3\ge13,\qquad N=3s+3,
\qquad R=U\oplus F,
\quad\dim U=N+1,\quad\dim F=N.
\]
Use the actual odd Kronecker pencil
\[
X=\sum_{i=0}^{N-1}e_if_i,
\qquad Y=\sum_{i=0}^{N-1}e_{i+1}f_i,
\qquad D=X^s,\quad E=Y^s.
\tag{1}
\]
Let
\[
J(h_0,h_1,h_2)=(Dh_0+Eh_1,\ Dh_1+Eh_2).
\]

**Theorem.** For every integer \(a\) with \(4\le a\le q-2\), the kernel of \(J\) on
\[
\bigl(\Lambda^aU\otimes\Lambda^{q-a}F\bigr)^3
\]
contains a linear space \(\mathcal L_a\) of dimension
\[
\boxed{\qquad
\dim\mathcal L_a=\binom{3s-a-4}{s-5}>0.
\qquad}
\tag{2}
\]
Every nonzero chain in this space has three independent source entries, and all products between its entries vanish literally. In fact all entries of all chains in \(\mathcal L_a\) share one fixed exterior factor of degree \(a-2\).

In particular, the sector \(a=4\) has a nonzero kernel for every \(s\ge5\), despite the exact source-target dimension and torus-character equalities recorded in the [ambient chain note](odd-kronecker-ambient-chain-obstruction.md#torus-character). The construction makes no claim about all other kernel vectors, the top two sectors, or the lower parameter range.

## Moving index construction

Identify the \(F\)-indices with \(\{0,\ldots,N-1\}\). Fix
\[
A_0=\{3,4,\ldots,a+2\},
\qquad I=\{2,3,\ldots,a+6\}.
\tag{3}
\]
Choose a set \(Q\subset\{2,\ldots,N-1\}\) of size \(s+a\) containing \(I\). Such sets exist: \(|I|=a+5\), \(s\ge5\), and \(a\le2s+1=q-2\). Their number is exactly
\[
\binom{(N-2)-(a+5)}{(s+a)-(a+5)}
=\binom{3s-a-4}{s-5}.
\]

For \(i=0,1,2\), put
\[
A_i=A_0+i,
\qquad Q_i=Q-i,
\qquad
u_i(Q)=e_{A_i}f_{\{0,\ldots,N-1\}\setminus Q_i},
\tag{4}
\]
where products are written in increasing order. The chosen ranges keep all indices valid. Each \(u_i(Q)\) has \(U\)-degree \(a\) and \(F\)-degree
\[
N-(s+a)=q-a.
\]
The inclusion of \(I\) in \(Q\) ensures
\[
A_i\subset Q_i,
\qquad A_i-1\subset Q_i
\qquad(i=0,1,2).
\tag{5}
\]
Indeed, after translating back to \(Q\), these are the six inclusions of \(A_0-1,A_0,A_0+1,A_0+2,A_0+3,A_0+4\), whose union is \(I\).

## Unique surviving product

In the expansion of \(X^s u_i(Q)\), the chosen \(s\) pair indices must avoid both the occupied \(U\)-indices \(A_i\) and the occupied \(F\)-indices outside \(Q_i\). Thus they must form the set \(Q_i\setminus A_i\), which has size exactly \(s\). There is exactly one surviving exterior monomial. Its coefficient is a nonzero signed multiple of \(s!\), and its support is
\[
X^s u_i(Q)\sim
e_{Q_i}f_{\{0,\ldots,N-1\}\setminus A_i}.
\tag{6}
\]
Here \(\sim\) means equality up to a nonzero scalar.

For \(Y^s u_i(Q)\), the forbidden \(F\)-indices arising from the occupied \(U\)-indices are \(A_i-1\). The unique surviving set is \(Q_i\setminus(A_i-1)\), giving
\[
Y^s u_i(Q)\sim
e_{Q_i+1}f_{\{0,\ldots,N-1\}\setminus(A_i-1)}.
\tag{7}
\]
Because \(Q_{i+1}+1=Q_i\) and \(A_{i+1}-1=A_i\), the monomials in \(X^su_i(Q)\) and \(Y^su_{i+1}(Q)\) have exactly the same support, for \(i=0,1\).

Choose a nonzero scalar for \(h_0(Q)=u_0(Q)\), then scale \(u_1(Q)\) to obtain
\[
Dh_0(Q)+Eh_1(Q)=0.
\]
Scale \(u_2(Q)\) to obtain the second equation
\[
Dh_1(Q)+Eh_2(Q)=0.
\tag{8}
\]
All scalars used are nonzero, since both products in each cancellation have a nonzero coefficient. This gives an actual exterior chain, with zero principal-boundary terms.

As \(Q\) varies, the first entries are distinct nonzero exterior monomials, so the chains are linearly independent. Their span is \(\mathcal L_a\), proving (2).

For each fixed \(i\), the other entries are also distinct monomials as \(Q\) varies. A nonzero linear combination of the chains therefore has a nonzero entry in every position. The three entries have distinct fixed \(U\)-monomial factors \(e_{A_0},e_{A_1},e_{A_2}\), so they are linearly independent. This proves the coefficient-rank assertion directly.

Finally,
\[
A_0\cap A_1\cap A_2=\{5,6,\ldots,a+2\}
\]
has size \(a-2\). Every entry in the entire space \(\mathcal L_a\) contains this fixed exterior factor. All pairwise products of entries consequently vanish, proving the theorem.

## Actual cycle restriction

These ambient zero-product chains do not contradict the principal chain criterion. The [odd-base quotient staircase](exact-staircase-threshold.md#odd-base-threshold), at \(r=q-3\), supplies one full coefficient open for odd \(q\ge9\) on which
\[
(\gamma\bmod P):\Lambda^{q-3}(R/P)
\hookrightarrow\Lambda^{2q-3}(R/P)
\quad\text{for every three-plane }P\subset R.
\tag{9}
\]
Here \(\dim(R/P)=3q-5=q+2(q-3)+1\), exactly the quotient dimension in that theorem.

It follows that no nonzero actual degree-\(q\) cycle can be divisible by a decomposable cubic. If \(h=\operatorname{vol}_P v\), then its cycle equation is
\[
0=\gamma h
\quad\Longleftrightarrow\quad
(\gamma\bmod P)(v\bmod P)=0.
\]
Injection in (9) forces \(v\bmod P=0\), hence \(h=0\).

Every entry of every chain in \(\mathcal L_a\) is divisible by its fixed \(e_{A_i}\), with \(a\ge4\), and therefore by a decomposable cubic. Thus, on the same full coefficient open, the entire constructed linear space satisfies
\[
\boxed{\qquad
\mathcal L_a\cap
\bigl(\operatorname{Ann}(\gamma)^q\bigr)^3=0.
\qquad}
\tag{10}
\]
This exclusion is simultaneous over all the index choices and all ambient changes of basis, because (9) holds for every three-plane. It excludes the whole constructed span, not only its monomial basis chains.

The result answers the ambient high-bidegree question negatively. It also shows why this negative answer alone does not settle the actual chain: the generic cycle equations remove the explicit high-sector spaces. Unclassified ambient kernel vectors and the separate principal-cokernel obstruction in the [exact principal sequence](principal-kronecker-chain.md#exact-principal-kernel) remain unresolved.
