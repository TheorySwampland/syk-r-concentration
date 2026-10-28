# Primary literature interface for an odd principal ideal

Date: 2026-10-28. Status: bounded primary-source search and exact translation completed; no universal proof or counterexample to RC is obtained. The algebraic comparison below has a complete derivation. No finite parameter enumeration, exterior matrix calculation, or numerical rank certificate was performed.

The unit [entry](../ENTRY.md) and [exact RC statement](../input/39-syk-r-charge-concentration.md) were read in full again. This note separates the published odd-principal-ideal question from its proved lower bound. It does not revisit the abstract feasibility argument in [generic-obstruction.md](generic-obstruction.md).

## Finding

The directly relevant all-dimension equality remains a question in the checked primary literature. Its strict lower-degree part would prove RC. Its odd-dimensional endpoint prescription asks for more than RC. The unconditional lower bound is lexicographic and cannot be substituted for equality. The established even-form theorem has the wrong parity, and recent results on two quadratic generators have the wrong ideal type.

The precise useful interface is

$$
\operatorname{ann}(f)_p=(f)_p
\quad\text{for every }p<\frac{N-q}{2},
\tag{1}
$$

for a generic form in the full space $\Lambda^q\mathbb C^N$, uniformly over odd $q\ge3$ and $N\ge q$. The missing assertion is generic exactness for the actual common exterior multiplier, not existence of a generic Hilbert function or compatibility of abstract dimensions.

## Exact translation

Write $E=\Lambda\mathbb C^N$, $f\in E_q$, and

$$
A_f(t)=\operatorname{Hilb}(E/(f),t),
\qquad
P_f(t)=\operatorname{Hilb}(\operatorname{ann}(f)/(f),t).
$$

Since $q$ is odd, $(f)\subseteq\operatorname{ann}(f)$. With $r_p=\operatorname{rank}(f:E_p\to E_{p+q})$ and $a_j=[t^j]A_f$, rank counting gives

$$
a_j=\binom Nj-r_{j-q},
\qquad
h_f^p=\binom Np-r_p-r_{p-q}
      =a_p+a_{p+q}-\binom N{p+q}.
\tag{2}
$$

Consequently

$$
(1+t^q)A_f(t)=(1+t)^N+t^qP_f(t).
\tag{3}
$$

Put $\ell=(N-q)/2$, $u=(N+q)/2$, and define the proposed interior polynomial directly from the exact input:

$$
P^0_{N,q}(t)=\sum_{a:\chi_a(N,q)\ne0}|\chi_a(N,q)|t^{p_a},
\qquad
B_{N,q}(t)=\frac{(1+t)^N+t^qP^0_{N,q}(t)}{1+t^q}.
\tag{4}
$$

The index sign and center facts used here are already established in [the index-sign argument](generic-parity-obstruction.md#index-sign). In particular, $P^0$ has support in $\ell<p<u$. Reduction modulo $1+t^q$, residue by residue, shows that the numerator in (4) is divisible by $1+t^q$: its two contributions are respectively $\chi_at^a$ and $-\chi_at^a$. Thus $B$ is a polynomial, not an instruction to truncate a rational power series.

**Proposition.** Fix odd $q\ge3$. The all-$N$ RC assertion is equivalent to the following generic quotient profile for every $N\ge q$:

$$
A_f(t)=
\begin{cases}
B_{N,q}(t),&N\text{ even},\\[2pt]
B_{N,q}(t)+\mu_{N,q}t^u,&N\text{ odd},
\end{cases}
\qquad \mu_{N,q}\in\mathbb Z_{\ge0}.
\tag{5}
$$

In the second line, $\mu_{N,q}=h_f^{\ell}=h_f^u$ is an actual generic endpoint multiplicity. RC does not prescribe its value.

**Proof.** The all-$N$ equivalence between RC and the closed support window is part of the [exact input](../input/39-syk-r-charge-concentration.md). At even $N$, the window contains one degree in each residue, giving $P_f=P^0$. At odd $N$, its only extra degrees are the tied endpoints $\ell,u$ in the zero-index residue. Top-wedge duality gives equal multiplicities there, so

$$
P_f=P^0+\mu_{N,q}(t^\ell+t^u).
$$

Substitution into (3), using $u=\ell+q$, gives

$$
\frac{t^q\mu_{N,q}(t^\ell+t^u)}{1+t^q}
=\mu_{N,q}t^u.
$$

This proves (5). Conversely, (3) recovers exactly this supported cohomology from (5), proving the closed window and hence RC. $\square$

At one fixed odd $N$, RC alone leaves the entire zero-index residue unconstrained. Thus the odd line of (5) must not be advertised as a consequence of that isolated fixed-$N$ assertion. Its deduction uses the all-$N$ statement, through the even-to-odd extension in the input.

For a coefficient version of the interface, put

$$
S_j(N,q)=\sum_{k\ge0}(-1)^k\binom N{j-kq},
\qquad S_j=0\quad(j<0).
\tag{6}
$$

Then (1) is equivalent to

$$
a_j=S_j(N,q)\qquad(0\le j<u).
\tag{7}
$$

Indeed $a_j=\binom Nj$ for $j<q$, while (2) yields $a_j=\binom Nj-a_{j-q}$ whenever $h_f^{j-q}=0$. Induction proves (7) from (1), and substitution in (2) proves the converse. Top-wedge duality supplies vanishing above $u$. Equations (1), (5), and (7), asserted generically for every $N$, are therefore equivalent formulations of the target. This gives an exact degree cutoff for any proposed Hilbert-function theorem.

## Direct source

[Lundqvist–Nicklasson, arXiv:1803.03563v1, 9 March 2018](https://arxiv.org/html/1803.03563v1) work over $\mathbb C$ with genericity in the full coefficient space. Corollaries 3.2–3.3 prove

$$
A_f\succeq_{\mathrm{Lex}}
\begin{cases}
B_{N,q},&N\text{ even},\\
B_{N,q}+\varepsilon_{N,q}t^u,&N\text{ odd},
\end{cases}
\quad
\varepsilon_{N,q}=
\begin{cases}
S_\ell(N,q)\bmod2,&\ell\text{ an odd integer},\\
0,&\text{otherwise}.
\end{cases}
\tag{8}
$$

Their [Question 6.1](https://arxiv.org/html/1803.03563v1#S6) asks whether equality holds generically, except at $(N,q)=(9,3)$. Equivalently, it asks for (1) and, when $N$ is odd, $h_f^\ell=\varepsilon_{N,q}$. Theorem 3.1 derives the Hilbert coefficients **conditional on** lower exactness. Question 6.5 separately asks whether their lexicographic bound is coefficientwise.

Established equality ranges include $N-q\le3$, $q=1$, $q=3$ with $N\le17$ except $N=9$, $q=5$ with $N\le13$, and $q=7$ with $N\le11$; see §4. Proposition 4.4 gives endpoint multiplicity $3$ at $(9,3)$. Their §5 disproves the older odd-degree conjecture at $(21,11)$ by a forced nonzero degree-five kernel.

The comparison with RC now requires no interpretation of a guessed Hilbert series: (8) becomes the desired theorem only when its equality is proved. For even $N$, equality is precisely RC at that dimension. For the all-$N$ family, the lower-exactness part is precisely RC, while the extra demand $\mu_{N,q}=\varepsilon_{N,q}$ is an endpoint selector. The known cubic exception changes the free coefficient in (5); it does not leave the support window. The reported $(21,11)$ obstruction likewise lies at $\ell=(N-q)/2$ and is in the zero-index residue. Neither published anomaly disproves RC.

## Earlier theorem and conjecture

[Moreno–Socías–Snellman, arXiv:math/0007089v3, 11 March 2002](https://arxiv.org/html/math/0007089v3) assume characteristic zero. Theorems 5.2–5.3 prove, for a generic **even-degree** $f\in\Lambda^dV_N$, injectivity when $2r+d\le N$, surjectivity when $2r+d\ge N$, and

$$
\operatorname{Hilb}(E/(f),t)
=\big[(1+t)^N(1-t^d)\big]_+,
\tag{9}
$$

where the bracket stops before the first nonpositive coefficient. For odd $d>3$, their Conjecture 6.1 instead prescribes the annihilator from the maximum of the ideal dimension and the dimensional kernel bound, with an exceptional correction. It is the conjecture refuted above. Conjecture 6.2 is a separate cubic formula. Neither is an all-odd-degree theorem. Their §4 also conjectures, for fixed odd $q$, the weaker asymptotic statement

$$
P_{N,q}(t)\longrightarrow0
\quad\text{in the }t\text{-adic topology as }N\longrightarrow\infty,
\tag{10}
$$

leading to $A_{N,q}(t)/(1+t)^N\to(1+t^q)^{-1}$ in that topology.

Equation (10) means that, for each fixed degree bound $K$, the generic cohomology vanishes in degrees at most $K$ once $N$ is sufficiently large. It supplies no cutoff comparable to $(N-q)/2$, and it says nothing about all admissible finite dimensions. The distinction persists even if one proves (10): a first nonzero degree tending to infinity arbitrarily slowly would satisfy (10) and miss the RC cutoff.

An informal [Fröberg seminar note, §3.3](https://staff.math.su.se/shapiro/ProblemSolving/hilbertineq.pdf) literally states eventual equality $\operatorname{ann}(f)=(f)$ for fixed odd degree. This must not be imported as a global theorem. Read literally, it would give $P_f=0$, so (3) would make $(1+t)^N/(1+t^q)$ a polynomial. For odd $q\ge3$, $1+t^q$ has a root other than $-1$, at which $(1+t)^N$ is nonzero. Thus total exactness is impossible in every dimension. The precise $t$-adic assertion (10) does not have that problem.

## Later source

| Primary source | Verified scope and relevance |
| --- | --- |
| [Marchesi–Miró-Roig, v2, 13 September 2025, Question 6.3 and Remark 6.4](https://arxiv.org/html/2501.15635v2#S6) | The generic contraction-rank question is linked explicitly to the still unresolved principal-quotient Hilbert function. The paper supplies no all-$N$ odd-generator equality. |
| [Fröberg–Löfwall, v2, 7 October 2025, §2](https://arxiv.org/html/2504.13591v2#S2) | Establishes existence and minimality results for generic presentations in polynomial or free associative algebras. Those results identify a generic minimum, not the coefficients required in (7); the presentation type also does not encode a fixed exterior algebra followed by one odd relation. |
| [Boij–Lundqvist, v1, 24 August 2026, §5 and Theorem 5.5](https://arxiv.org/html/2608.22823v1#S5) | Determines the relevant series for powers of general linear forms; the stated transfer gives the quotient by two generic exterior quadrics in even dimension. Two even generators are a different ideal type from a single odd generator. |
| [Chryssanthacopoulos–Vegh, v1, 12 August 2026, Appendix A.1, Conjecture A.1](https://arxiv.org/html/2608.12160v1#A1.SS1) | The block-rank profile, including endpoint corrections, is explicitly assumed. The cohomological walk identification is conditional on it. It supplies no independent rank theorem for (7). |

The search covered the source titles, generic odd exterior principal ideals, annihilator and Hilbert-series queries, and recent papers citing the principal-ideal problem. No universal proof or RC counterexample was located. This is a bounded literature finding, not a completeness claim about unpublished or unindexed work.

## Research interface

A successful imported theorem needs the full coefficient family and the moving cutoff in (1) or (7). A theorem that only gives an open generic stratum, a lexicographic lower bound, even-degree maximal rank, fixed-degree asymptotic exactness, or a prescribed sparse family does not close that interface by itself.

The sharper literature question can be weakened before attempting a proof: one may leave the actual coefficient $a_u$ in odd dimension undetermined. The universal RC objective requires the exact prefix $a_j=S_j$ only for $j<u$, with upper vanishing supplied by duality. The existing [abstract feasibility result](generic-obstruction.md) already shows that parity and duality permit this prefix for all parameters; what remains is to realize it by multiplication with one common generic odd form.
