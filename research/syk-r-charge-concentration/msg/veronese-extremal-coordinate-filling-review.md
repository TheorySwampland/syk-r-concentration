# Review of coordinate filling and the Veronese length bound

Date: 2026-10-08. Reviewer: Lacia, `/root/ballot_generic_multiplier/generic_matching`. Verdict: **PASS**. Lacia read the complete frozen source and checked every displayed map, degree condition, and stated mathematical consequence independently. No source correction, rank scan, parameter evaluation, or certificate replay was needed.

The reviewed [source](veronese-extremal-coordinate-filling.md) has SHA-256 `3b6bf51d0735aea8b6af513ab71265313fddbc33bfaae3d93b0b16c16be853ee`.

## Map check

* The accepted stable transpose gives the actual differential (3), with ordinary symmetric multiplication. At weight \(d+1\), all omitted \(X\)-factors wedge \(e\) twice and vanish. The unique \(Y\)-factor contributes exactly \(-P\otimes(e\wedge\gamma\wedge\eta)\), without a symmetric multiplicity factor. Signed exterior comultiplication followed by wedge multiplication is \(\binom{s-1}{q}\operatorname{id}\), so (7) is a genuine right inverse under precisely \(s\ge q+1\).
* In the full fixed-weight complex, removing a \(Y\)-factor gives \(+\delta_Y\) on \(R\) and \(-\delta_Y\) on \(S\). Removing an \(X\)-factor maps \(R_k\) into \(S_{k-1}\) and vanishes on \(S_k\). Thus (9) is an actual short exact sequence of complexes; the cross-row map is retained.
* At \(k=d\), setting \(r=d-w\) gives residual row indices \((r,s)\) and \((r+1,s-1)\), including their incoming and outgoing terms. For \(r\ge0\), \(s\ge q+r+2\) kills both row homologies. For \(w=d+1\), the middle \(R\)-term is absent and the remaining group is \(\widetilde{\mathcal K}_{0,s-1}\); this uses no negative-index vanishing assertion. The case \(d=0\) is included.

The primary statement and proof of [Raicu, Theorem 2.2, pp. 1209–1210](https://ems.press/content/serial-article-files/32122?nt=1) were checked directly. In the one-factor case they give reduced homology vanishing at degree \(b-1\) when \(n\ge b(q+1)+q\), with \(b\ge0\). Substitution \(n=qb+t\) gives exactly (11), including the augmented case \(b=0\). Stable transposition and evaluation preserve this zero functor. No stronger vanishing range is imported.

## Representation consequence

Every coordinate weight in the transposed middle term is at most \(d+1\). The row argument removes every positive weight \(w\ge d+q-s+2\). A surviving irreducible \(\mathbf S_\lambda E\) would contain its highest-weight line of coordinate weight \(\lambda_1\), so semisimplicity excludes every \(\lambda_1\) above the stated bound, including every multiplicity. Transposition gives

\[
\ell(\mu)=\lambda_1\le d+q-s+1.
\]

Choosing \(\dim E\ge qd+s\) detects all stable constituents and introduces no premature length cutoff on the original Veronese partitions. A nonpositive bound forces zero homology because the total degree is positive.

The full \(\ell(\mu)=d+1\) chain isotypic component is a cycle space: the lower chain term has no such constituent. Its vanishing homology therefore makes the entire component an upper boundary. This applies to every multiplicity of the family (13), whose occurrence and lower absence agree with the complete [harmonic compatibility source](matching-harmonic-compatibility.md).

## Scope check

For \(\mu=(s+q,\nu)\), the tail bound is \(\ell(\nu)\le d+q-s\). When \(s\ge2q+1\), combining this with \(|\nu|=q(d-1)\) excludes \(\nu_1\le q\); the empty-tail case \(d=1\) is already excluded by length. The first physical boundary has \(s=2q+1\), giving \(\ell(\mu)\le d-q\), \(\ell(\nu)\le d-q-1\), and \(\nu_1>q\). Literal application at \(s=3q+1\) instead gives first row \(4q+1\) and length at most \(d-2q\).

These are shape exclusions, not a complete first-row exclusion or an RC proof. The scope statement is consistent with accepted result 64 and its coefficient interval \(d\le6q-7\). No aggregate file was changed.

The supporting source hashes checked during this review are: [stable bridge](../work/veronese-bridge.md), `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c`; harmonic compatibility, `577c63dcd4c5ab4aa91c702fbecab29b534aef0aeed83169bc75c79b18ee41a3`; and the [accepted coefficient-vanishing source](matching-laplacian-coefficient-vanishing.md), `f80c887dfcba96e0f3460c19c69e25a1452a4a280b392ae179a0951c115d48e3`.
