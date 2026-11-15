# A nonvanishing minor from octad peeling

Date: 2026-11-15. The entry was reread in full. Status: a sufficient combinatorial criterion and an exact certificate for the \(N=26\) Golay state are proved below. The criterion is not established for every quartic-flat stabilizer code.

## Setup

Let \(C\) be an even self-dual code for a quartic-flat positive-parity Majorana stabilizer state \(\psi\), at \(N=8k+2\). Let \(p\) be the parity word and \(C_0\) its doubly-even subcode. Assume \(C_8=C_0\), as required for a globally simple-zero annihilator. For \(d\in C_0\), use consistent stabilizer signs with \(S_d\psi=\psi\).

Fix an octad \(c\), and consider the compression of the complete real quartic annihilator to \(S_c=+1\). For an octad \(d\) and tetrad \(A\subset d\), the genuine quartic annihilator

\[
K_{d,A}=Q_A(I-S_d)
\tag{1}
\]

is a sum or difference of two quartic monomials.

For \(E\subset C_0\), write

\[
\mathcal L_E=\{v\in\mathcal H_+:S_ev=v\text{ for every }e\in E\}.
\]

Its dimension is \(2^{N/2-1-\dim E}\). It contains \(\psi\).

## One peeling step

Suppose \(c\in E\), \(d\) is an octad outside \(E\), and \(A\subset d\) is a tetrad satisfying

\[
|A\cap e|\equiv0\pmod2
\quad\text{for all }e\in E.
\tag{2}
\]

Then \(Q_A\) preserves \(\mathcal L_E\). It also commutes with \(S_d\), because \(|A\cap d|=4\). Consequently the compression of (1) to \(\mathcal L_E\) is zero on \(\mathcal L_{E+\langle d\rangle}\) and is the invertible operator \(2Q_A\) on its orthogonal complement in \(\mathcal L_E\). Both spaces have half the dimension of \(\mathcal L_E\).

This yields an exact determinant recursion, rather than an approximation of the ensemble. Suppose \(B\) is another actual annihilator whose compression to \(\mathcal L_{E+\langle d\rangle}\) has simple zero at \(\psi\). On \(\mathcal L_E\cap\psi^\perp\), the determinant of \(K_{d,A}+\epsilon B\) has leading nonzero coefficient

\[
\epsilon^{\dim\mathcal L_{E+\langle d\rangle}-1}
\det(2Q_A|_{\mathcal L_E\cap\{S_d=-1\}})
\cdot\det(B|_{\mathcal L_{E+\langle d\rangle}\cap\psi^\perp}),
\tag{3}
\]

where the two determinants after the power of \(\epsilon\) are multiplied. This follows by Schur complementation: cross-block terms first enter at order \(\epsilon^2\), whereas the surviving block starts at order \(\epsilon\). Thus the compression has simple zero for sufficiently small nonzero \(\epsilon\).

Iterating (3) permits successively smaller actual coefficients to peel off invertible halves. It explicitly proves a nonvanishing determinant coefficient despite shared matching coefficients.

## Why a final one-bit step is impossible

Peeling cannot reach \(E=C_0\) through a final step of this form. If \(E+\langle d\rangle=C_0\), a tetrad \(A\) satisfying (2) is also orthogonal to \(d\) and \(p\). Therefore \(A\in C^\perp=C\), contradicting the absence of weight-four codewords.

The useful stopping point is \(\dim(C_0/E)=2\), where \(\mathcal L_E\) has dimension four.

## A three-edge closure

At that stopping point, suppose there are octads \(d_1,d_2,d_3\) representing the three nonzero classes of \(C_0/E\), and tetrads \(A_i\subset d_i\) orthogonal to \(E\).

Their syndrome translations

\[
\alpha_i(e)=(-1)^{|A_i\cap e|}
\]

are nontrivial on \(C_0/E\). Indeed, a trivial translation, also trivial on parity, would put \(A_i\) in \(C\). Since \(\alpha_i(d_i)=1\), the three translations are exactly the three nonzero dual characters. Each compressed generator \(K_{d_i,A_i}\) supplies one edge of the triangle on the three nontrivial stabilizer characters in \(\mathcal L_E\). The fourth vertex is \(\psi\), on which every generator vanishes.

Each edge has amplitude \(2\) times a unit phase. The determinant of the resulting three-by-three Hermitian matrix, with real edge coefficients \(s_1,s_2,s_3\), is

\[
16\,s_1s_2s_3\,\operatorname{Re}\omega,
\tag{4}
\]

where \(\omega\in\{1,-1,i,-i\}\) is the oriented cycle phase.

The translations multiply to the identity, so

\[
e=A_1\triangle A_2\triangle A_3\in C.
\]

The phase is real precisely when \(e\in C_0\), equivalently \(|e|\equiv0\pmod4\). To check this, the Hermitian quartics have real cycle product exactly when the sum of their pairwise intersection parities is even. The identity

\[
|e|\equiv -2\sum_{i<j}|A_i\cap A_j|\pmod4
\]

gives the criterion. Stabilizer eigenvalues and consistent monomial signs change the real sign of \(\omega\), not whether it is real.

Thus the final requirement is

\[
A_1\triangle A_2\triangle A_3\in C_0.
\tag{5}
\]

With (5), every nonzero choice of the three coefficients makes the terminal compression invertible on \(\psi^\perp\). If the cycle phase is imaginary, its determinant vanishes and this particular closure fails.

## Sufficient theorem

Suppose a chain beginning at \(E_0=\langle c\rangle\) admits the peeling step (2) until it reaches codimension two in \(C_0\), followed by a closure satisfying (5). Then the complete quartic annihilator contains a Hamiltonian whose \(S_c=+1\) compression has simple zero at \(\psi\).

Proof: start with the terminal three-edge sum, then apply (3) backwards along the chain. Every term is an actual generator (1). The resulting determinant is a nonzero polynomial in actual quartic coefficients, so the compressed pencil has generic corank one.

The existing [octad Schur construction](annihilator-cubic-test.md) then adds a sufficiently large multiple of \(Q_A(I-S_c)\), for a tetrad \(A\subset c\), and produces a globally simple zero in the same complete annihilator.

The code condition \(C_8=C_0\) alone has not been proved to supply such a chain. A step can fail because the orthogonal complement of the restriction \(E|_d\subset\mathbb F_2^8\) contains no weight-four vector. Common-kernel and graph-clique results do not exclude this failure.

## Golay certificate

For \(N=26\), take the extended binary Golay code on the first twenty-four Majoranas and the length-two repetition code on the final pair. Then \(C_0\) is the Golay code, of dimension twelve. Index bit \(j\) by Majorana \(j+1\). Choose

\[
c=\mathtt{0x1f25}.
\]

The following nine pairs \((d,A)\) satisfy the peeling condition. Hexadecimal numbers represent binary supports.

| Step | Octad \(d\) | Tetrad \(A\) |
| --- | --- | --- |
| 1 | 0x19205a | 0x204a |
| 2 | 0xe6c080 | 0xa40080 |
| 3 | 0x438883 | 0x400881 |
| 4 | 0x9821c1 | 0x800181 |
| 5 | 0x183407 | 0x100403 |
| 6 | 0xa401a5 | 0x200085 |
| 7 | 0xc00571 | 0xc00401 |
| 8 | 0xe80483 | 0xc00401 |
| 9 | 0x921065 | 0x821001 |

The resulting \(E\) has dimension ten and contains the all-ones word on the first twenty-four coordinates. A terminal triangle is:

| Edge | Octad \(d\) | Tetrad \(A\) |
| --- | --- | --- |
| 1 | 0xc45405 | 0xc00401 |
| 2 | 0x821c13 | 0x821001 |
| 3 | 0xd20a3 | 0x90021 |

Its cycle word is the Golay octad

\[
A_1\triangle A_2\triangle A_3
=\mathtt{0x4b1421},
\]

so the phase is real. The [integer verifier](golay-peeling-certificate.py) checks code membership, support sizes, every orthogonality condition, independence at each step, the three distinct nonzero quotient classes, and the real-cycle condition.

The initial compressed space has dimension \(2048\). The nine peeled blocks have dimensions \(1024,512,\ldots,4\), and the remaining block on \(\psi^\perp\) has dimension three. Thus the recursive determinant coefficient has total degree \(2047\), as required. No Hamiltonian matrix or numerical eigenvalue calculation is needed.

This proves existence of a globally simple-zero quartic Hamiltonian with the Golay state as eigenvector. It complements the earlier conditional Hessian-rank estimate; it does not give a simple-zero theorem for arbitrary stabilizer states.

## Bounded Reed–Muller attempt

The same search was attempted for \(C_0=\mathrm{RM}(2,5)\), the doubly-even self-dual length-thirty-two code, followed by a parity-fixed pair at \(N=34\). The code was generated by evaluations of \(1,x_i,x_ix_j\) on \(\mathbb F_2^5\). Starting from the octad on coordinates \(0,\ldots,7\), three initial peels used the other consecutive eight-coordinate affine blocks, so the processed span contained the all-ones word.

Two hundred seeded greedy attempts, with seeds \(20261115,\ldots,20261314\), enumerated available tetrad-syndrome pairs and required a valid real triangle after the final step. The best chains reached twelve peels, or processed dimension thirteen; none supplied the thirteenth peel and terminal triangle. The bounded run took about seven seconds.

A terminal check within this same bounded seed set retained a flag at seed \(20261256\), with twelve peels and eight residual states. Its complete surviving matching family has sixty-four generators. The exact graph is \(K_{2,4}\) together with two isolated vertices, so every terminal matrix has rank at most four. The [eight-state record](rm32-residual-candidate.json) retains the flag, code-generator convention, all surviving generators, and graph.

One fixed coarsening, obtained by dropping the last peel, leaves sixteen states and 144 surviving generators. Only \(\psi\) is isolated, but the other fifteen vertices form a bipartite component with parts of sizes nine and six. Thus every terminal matrix has rank at most twelve, independently of all edge phases. The [sixteen-state record](rm32-residual-16.json) preserves this data. No phase-aware matrix calculation is needed to establish either obstruction.

These failures concern the selected nested compressions. The full annihilator includes couplings between those nested sectors, so neither obstruction proves a positive generic corank of the original octad compression or rules out another nonvanishing-minor construction. No large matrix was formed.

The subsequent [RM32 rank lift](rm32-rank-lift.md) resolves this specific code family by retaining sixty-four states from the same flag. Its exact complementary minor is nonzero, and the nine-step recursion proves generic compressed corank one. The smaller-sector obstructions above remain valid and explain why those earlier truncations were insufficient.
