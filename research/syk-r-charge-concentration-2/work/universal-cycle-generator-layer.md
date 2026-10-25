# Universal cycle generator layer

## Status

This note gives an equivariant reduction of the first open universal coefficient degree to two generator layers of an ordinary polynomial Koszul cycle module. It does not prove that either layer survives or vanishes under the required partition-width restriction. No finite-parameter instance or numerical rank calculation is used.

The degree considered here was the first open degree before the [actual spectral improvement](critical-matching-spectral-bound.md). That improvement eliminates it for odd $q\ge9$; at $q=7$, the two remaining possible widths are $17$ and $18$.

The connection with the original exterior complex is the established transpose identification in [universal-cycle-matching-complex.md](universal-cycle-matching-complex.md). Only the resulting Veronese Koszul complex is used below.

## Convention

Work over a field of characteristic zero. Let \(V\) be a finite-dimensional vector space, put \(S=\operatorname{Sym}(V)\), and write \(\mathfrak m=S_{>0}\). Fix \(d\ge2\). The Koszul complex on all elements of \(S_d\) has term

\[
K_t=S\otimes\bigwedge^t S_d.
\]

The differential multiplies one exterior factor into the polynomial coefficient. Write \(Z_t[j]\), \(B_t[j]\), and \(H_t[j]\) for its cycle, boundary, and homology spaces in **coefficient degree** \(j\); their ordinary total degree is \(td+j\). In particular,

\[
H_t[b+d]=K_{t,1}(b;d).
\]

All spaces and maps are functorial in \(V\).

## Input

Bruns, Conca, and Römer prove that \(Z_t\) is generated in total degree at most \(t(d+1)\), and that \(Z_t/Z_1^t\) is generated in total degree strictly below \(t(d+1)\). In coefficient degree these bounds are \(t\) and \(t-1\), respectively. These are Lemma 3.1 and Theorem 3.3 of [*Koszul homology and syzygies of Veronese subalgebras*](https://arxiv.org/html/0902.2431).

We also have

\[
\mathfrak m^d Z_t\subseteq B_t.
\tag{1}
\]

Indeed, if \(u\in S_d\) and \(z\in Z_t\), then \(\partial([u]\wedge z)=uz\). Multiplication by any element of \(\mathfrak m^d\) is therefore zero on homology.

## Reduction

Define the two polynomial representations

\[
P_t=\operatorname{im}\!\left(
\bigwedge^t Z_1[1]\longrightarrow Z_t[t]
\right),
\qquad
G_t=Z_t[t-1]/\bigl(S_1 Z_t[t-2]\bigr).
\tag{2}
\]

For \(t=1\), interpret a cycle space of negative coefficient degree as zero. Since

\[
Z_1[1]
=\ker\bigl(V\otimes\operatorname{Sym}^dV\to\operatorname{Sym}^{d+1}V\bigr)
\simeq\mathbb S_{(d,1)}V,
\tag{3}
\]

the first space \(P_t\) is an explicit quotient of \(\bigwedge^t\mathbb S_{(d,1)}V\).

**Proposition.** Multiplication of polynomial coefficients induces a natural \(GL(V)\)-equivariant surjection

\[
\operatorname{Sym}^{d-2}V\otimes P_t
\;\oplus\;
\operatorname{Sym}^{d-1}V\otimes G_t
\twoheadrightarrow H_t[t+d-2].
\tag{4}
\]

**Proof.** The cited generation theorem permits every cycle to be expressed using \(P_t\subseteq Z_t[t]\) and cycle generators of coefficient degree at most \(t-1\). In coefficient degree \(t+d-2\), a generator of coefficient degree \(a\le t-2\) is multiplied by an element of \(S_{t+d-2-a}\subseteq\mathfrak m^d\). Its homology class is zero by (1). Thus only generators of coefficient degrees \(t\) and \(t-1\) remain, with multiplier degrees \(d-2\) and \(d-1\).

The map from \(\operatorname{Sym}^{d-1}V\otimes Z_t[t-1]\) factors through \(G_t\): multiplying an element of \(S_1 Z_t[t-2]\) by an element of \(S_{d-1}\) gives an element of \(\mathfrak m^d Z_t\), hence a boundary. This proves both the well-definedness and the surjectivity of (4). Naturality follows from the Koszul differential and multiplication. \(\square\)

More generally, the same argument shows that at coefficient degree \(t+d-r\), only the top \(r\) generator layers can contribute: a generator of coefficient degree at most \(t-r\) is killed by (1). The proposition is the case \(r=2\), with the top layer identified by the product theorem.

## Application

Set

\[
d=q,\qquad t=q-2,\qquad b=q-4,
\]

where \(q\ge7\) is odd. Then \(t+d-2=2q-4=b+d\), and the common total degree in (4) is

\[
tq+(2q-4)=q^2-4.
\]

Consequently,

\[
\operatorname{Sym}^{q-2}V\otimes P_{q-2}
\;\oplus\;
\operatorname{Sym}^{q-1}V\otimes G_{q-2}
\twoheadrightarrow K_{q-2,1}(q-4;q).
\tag{5}
\]

In characteristic zero, projection to the sum of Schur constituents indexed by partitions with \(\lambda_1\le3q-3\) is exact. Applying that projection to (5) therefore preserves surjectivity. This gives the same reduction for the width-restricted matching homology corresponding to the original universal exterior complex.

The reduction is weaker than vanishing: it neither describes the quotient \(G_{q-2}\) nor determines the images of the two summands in homology. In particular, the improved annihilation theorem for \(Z_1^d\) in Bruns–Conca–Römer, Theorem 3.6, does not directly apply to the product \(Z_1^{q-2}\). Its homological degree is two below \(d=q\). No exclusion of the endpoint widths \(3q-4\) and \(3q-3\) is asserted here.
