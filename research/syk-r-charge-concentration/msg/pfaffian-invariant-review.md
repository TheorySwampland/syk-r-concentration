# Pfaffian invariant review

Date: 2026-10-06. Independent review by Lacia's invariant-audit agent. The unit entry, input guide, and fixed conjecture were read in full before the audit. No source or input was edited.

## Verdict

**Accepted within its stated scope.** The principal claim of [critical-pfaffian-invariant.md](critical-pfaffian-invariant.md) is correct: for every odd $q\geq5$, the positive homogeneous degrees in $\mathbb C[\Lambda^q\mathbb C^{3q}]^{\mathrm{SL}_{3q}}$ have gcd $3$, and contain all sufficiently large multiples of $3$. The argument therefore rules out a universal even-degree obstruction to the critical scalar at $q=9$. It proves neither existence at the specific degree $2343411$ nor nonvanishing of the canonical Pfaffian scalar. No substantive correction is required.

This review separately checks the cited generic-stabilizer classification, the rational-invariant argument, the degree-semigroup deduction, and the character restriction. It does not verify the parent's construction or factorization of the Pfaffian cofactor vector; the character calculation below is conditional on that factorization.

## Source check

The browsed primary sources were [Guralnick–Lawther, arXiv:1904.13375v5](https://arxiv.org/pdf/1904.13375v5), and [Bell–Ghioca–Reichstein, arXiv:1408.4744v1](https://arxiv.org/pdf/1408.4744v1). Pinning those versions would improve the candidate's citation stability.

Guralnick–Lawther define stabilizers after quotienting by the action kernel on printed page 1, define large actions on page 3, and state Theorem 2 beside Table 1.1 on page 5. The theorem covers representations and their projective spaces; its unlisted large cases have trivial generic stabilizer. Bell–Ghioca–Reichstein's Theorem 1.1 provides a dense open geometric quotient and identifies its function field with the invariant field in characteristic zero. Section 7 proves the asserted orbit separation, including the distinction between orbits and orbit closures.

## Classification application

Set $n=3q$, $W=\Lambda^q\mathbb C^n$, and $M=\dim W$. The precise projective entry is

$$
(G,\lambda,p,k)=(A_{3q-1},\omega_q,\infty,1).
$$

It is large: because $3\leq q\leq n/2$ and $n\geq15$,

$$
M\geq\binom n3>n^2,
\qquad
\dim\mathbb P(W)=M-1>n^2-1=\dim\mathrm{SL}_n.
$$

Table 1.1 has no such entry. The fundamental-weight exceptions of type $A$ relevant to this comparison are $A_8,\omega_3$ and $A_7,\omega_4$. The source works modulo diagram automorphisms, but the dual weight $\omega_{2q}$ creates no additional exception. Thus a generic projective stabilizer in $\mathrm{SL}_n$ is its full center $\mu_n$.

The center acts on $W$ by $\zeta I\mapsto\zeta^q$, whose image is exactly $\mu_3$ and whose kernel is $\mu_q$. Therefore, for a generic nonzero $c$, the possible scalars satisfying $gc=\lambda c$ with $g\in\mathrm{SL}_n$ are precisely $\mu_3$. The projective stabilizer, its scalar image, and the vector stabilizer are different groups here; the candidate uses them consistently.

## Invariant-field deduction

The candidate's coprime-quotient argument is valid. If $f=a/b$ is invariant and $a,b$ are coprime polynomials, then

$$
(g\cdot a)b=a(g\cdot b)
$$

implies $a\mid g\cdot a$ and $b\mid g\cdot b$. The action preserves polynomial degree, so $g\cdot a=\chi(g)a$ and $g\cdot b=\chi(g)b$. The scalar is an algebraic character because the corresponding one-dimensional subspace is stable under the algebraic group action. Since $\mathrm{SL}_n$ has no nontrivial algebraic character, $a,b$ are invariant. This establishes

$$
\mathbb C(W)^{\mathrm{SL}_n}
=\operatorname{Frac}\bigl(\mathbb C[W]^{\mathrm{SL}_n}\bigr).
$$

Rosenlicht's quotient has dimension $M-(n^2-1)>0$ because the generic vector stabilizer is finite. Thus the invariant ring contains a nonconstant polynomial, and decomposition into homogeneous components shows that its positive degree set $D$ is nonempty.

Every $d\in D$ is divisible by $3$ by the central scalar action. Let $r=\gcd D$. If $r>3$, choose $\lambda\in\mu_r\setminus\mu_3$. Scalar multiplication by $\lambda$ fixes every invariant polynomial and hence the invariant field. It follows that the Rosenlicht quotient maps $c$ and $\lambda c$ to the same point wherever both quotient maps are defined on a suitable common dense open. The fibers there are orbits, contradicting the preceding classification.

There is no hidden requirement to find a point at which every rational invariant is defined: one may restrict the quotient to an affine open chart and use finitely many coordinate functions. Intersecting their denominator-open sets, their scalar translates, and the generic projective-stabilizer open set remains nonempty. This supplies an explicit denominator justification if the argument is expanded for publication.

Consequently $r=3$. A finite subset of $D$ already has gcd $3$, and products of nonzero invariants remain nonzero. Dividing those finitely many degrees by $3$ gives positive integers of gcd $1$. Their additive semigroup contains all sufficiently large integers: modulo any one generator its image is a submonoid of a finite cyclic group, hence the whole group, and a representative in each residue class supplies a finite threshold. This proves the stated eventual occurrence result without requiring an effective bound on that threshold.

## Character check

Assume $M$ is odd and the parent has proved that the signed Pfaffian cofactor vector is $P(c)=c\Psi(c)$. For a fixed volume coordinate put $B_c(x,y)=\operatorname{vol}(c\wedge x\wedge y)$ and $T=\Lambda^qg$. Then

$$
B_{gc}=\det(g)\,T^{-\mathsf T}B_cT^{-1},
\qquad
\det T=\det(g)^{\binom{n-1}{q-1}}=\det(g)^{M/3}.
$$

The odd-size Pfaffian cofactor covariance consequently gives

$$
P(gc)=\det(g)^{(M-1)/2-M/3}\,T P(c)
=\det(g)^{(M-3)/6}\,T P(c).
$$

Cancelling the coordinate vector $Tc$ in the polynomial identity yields exactly the candidate's character

$$
\Psi(gc)=\det(g)^k\Psi(c),
\qquad k=(M-3)/6,
\qquad \deg\Psi=3k.
$$

The arithmetic $M=3\binom{3q-1}{q-1}$ ensures that $k$ is integral when $M$ is odd. The table values for $q=5$ and $q=9$ are correct. The invariant-ring theorem itself does not require $M$ odd; only this Pfaffian-scalar setup does.

If $gc=\lambda c$, homogeneity and covariance imply $(\lambda^{3k}-\det(g)^k)\Psi(c)=0$. At $q=9$, $k=781137$ is odd, so a fixed-point automorphism of determinant $-1$ forces $\Psi(c)=0$. Exchanging two equal $q$-dimensional blocks fixes the sum of the three block volume forms, and its determinant is $(-1)^{q^2}=-1$. That example is therefore excluded as a nonvanishing witness, as claimed.

## Target boundary

At $N=3q$ the degree $p=q=(N-q)/2$ is the lower endpoint of the zero-index residue. The fixed conjecture does not require endpoint exactness there. Thus this accepted representation-theoretic result supplies a restriction and removes one proposed obstruction; it does not prove or refute any remaining universal RC case on its own.

## Snapshot

SHA-256 values at review start:

| File | SHA-256 |
| --- | --- |
| `msg/critical-pfaffian-invariant.md` | `b20f6e09ba04234ae87bf71fe4a5291fc3b14d18046646972f97a491f5d1432a` |
| `ENTRY.md` | `f1f39c2e6509f904cfc575b92549ef9f7900abc290fbd55f509f1199032b9c02` |
| `input/README.md` | `aa6f8f001bd43c7516a20527c0a7c2e086b0e897a499dc199d3f1da70b3ecc96` |
| `input/conjectures.baseline.tex` | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |
