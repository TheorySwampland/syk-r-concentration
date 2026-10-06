# BGG structure review

Date: 2026-10-06.

Reviewer: `/root/upstream_map/bgg_structure/jacobian_audit`.

Reviewed source: [bgg-global-structure.md](bgg-global-structure.md), repository path `research/syk-r-charge-concentration/msg/bgg-global-structure.md`.

Reviewed source SHA-256: `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021`.

Status: **PASS** for the direct algebraic claims, their stated logical implications, and their distinction from an RC or GCW proof. The complete current source was reread, and its actual SHA-256 was verified before this review was written. The source was not edited during this review.

## Checked claim

The checks use the source's assumptions: $E=\Lambda V$ over $\mathbb C$, $N=\dim V$, nonzero $C\in E^q$, and odd $q\ge3$. Write $I=\operatorname{Ann}(C)$, $J=(\iota_fC:f\in V^*)$, $H=I/(C)$, and $Q=((C):J)/(C)$.

* Equation (1) has the correct sign: $\iota_fM_C+M_C\iota_f=M_{\iota_fC}$. It implies $JI\subseteq(C)$, $JH=0$, and the inclusion $H\subseteq Q$. Euler's identity gives $C\in J$.
* The exterior Frobenius pairing gives $\operatorname{Ann}(I)=(C)$ and $(C):J=\operatorname{Ann}(JI)$. Therefore $(Q/H)^p$ pairs perfectly with $((C)/(JI))^{N-p}$, exactly as in equation (2). The complementary degree is $N-p$; there is no additional shift by $q$ in this pairing.
* Equation (3) is correct. Equality $Q=H$ is equivalent to $JI=(C)$. Since $(JI)^q=J^{q-1}I^1$ and $I^0=0$, equality forces $I^1\ne0$. Conversely, for $0\ne v\in I^1$ and $f(v)=1$, contraction of $vC=0$ gives $C=v\wedge\iota_fC\in JI$. A nonzero linear annihilator is equivalent to a linear factor of $C$.
* Equation (4) gives an exact dimension, not only a lower bound: if $I^1=0$, then $(JI)^q=0$ and $(C)^q=\mathbb CC$, so $\dim(Q/H)^{N-q}=1$.
* The genericity witness is valid for every $N\ge2q$. For $C=\operatorname{vol}_U+\operatorname{vol}_W$ on $V=U\oplus W\oplus S$, with $\dim U=\dim W=q$, the terms in $vC$ occupy distinct multidegrees, and each relevant multiplication map is injective. Thus $I^1=0$ occurs on a nonempty open subset of the full parameter space. For $N>3q$, the forced degree $N-q$ lies strictly above $(N+q)/2$. The resulting obstruction concerns central-window support of $Q$, not central-window support of $H$.
* The higher-derivative counterexample is correct and generic. For $q=3$, $N=6$, and $C=e_{123}+e_{456}$, the tensor product calculation gives $H=(\Lambda^1U\oplus\Lambda^2U)\otimes(\Lambda^1W\oplus\Lambda^2W)$. The second contraction $e_3$ sends $[e_1e_4]$ to the nonzero class $[e_3e_1e_4]$. The orbit tangent $VJ$ contains all four summands of $\Lambda^3(U\oplus W)$, so the orbit is open. This disproves the proposed annihilation by second derivatives even generically.
* The distinction between first-derivative null-homotopies and the generic identity $\mathfrak m^qH=0$ is correct. The latter follows by differentiating a locally extended cycle on a constant-rank open set in an arbitrary coefficient direction. The shifted residue-field example correctly shows that the stated annihilator and self-duality conditions alone do not force a central support window; it is explicitly not presented as a principal-form realization with the required index.
* Equation (5) is consistent with exterior generators of degree $+1$ and the indicated convention $H^p\otimes\mathcal O(p)$. The source correctly distinguishes the full BGG object from its support or numerical data.
* For the weighted polynomial differential $M_{\ell+C}$, with $\deg x_i=q-1$, the total differential degree is $q$. The exterior filtration reduces the homology calculation to the Koszul complex and gives one residue-field class in total degree $N$.
* The local contraction in equation (6) is valid. On $x_i\ne0$, $\iota=x_i^{-1}\iota_{e_i^*}$ satisfies $\{M_{\ell+C},\iota\}=1+M_{\iota C}$. The second summand is even and nilpotent, so the displayed inverse is a finite sum and supplies the asserted contracting homotopy.
* The transfer formula (7) has the correct alternating sign for the convention $d_Ch_C+h_Cd_C=1-i\pi$. Its degree-$k$ term contains $k$ copies of $M_\ell$ and $k-1$ copies of $h_C$, so its exterior-degree change is $k-q(k-1)=q-k(q-1)$, as in (8). The sum terminates by exterior-degree bounds. In particular, a quadratic term can connect the listed high first-failure degrees to the listed low degrees. No automatic collapse of the linear BGG complex follows from local contractibility of the full transferred object.
* The differential-module distinction is correct: multiplication by nonzero $C$ is not a derivation of the unital exterior algebra. The positive-degree Jacobian generators are nilpotent zero divisors, so a polynomial regular-sequence or isolated-singularity theorem cannot be imported from the stated data alone.
* The supersymmetry identities and finite-dimensional Hodge identification are correct with the grading-orthogonal Hermitian inner product now explicitly specified in the source. The abstract zero-energy representations permit arbitrary charge, and the decomposable-form example has cohomological support in every degree from $1$ to $N-1$. Neither is asserted to disprove generic concentration.
* The weighted generator-support target is an exact reformulation of GCW because the transferred free module is $S\otimes H_C$ and its differential has no constant polynomial term. The proposed lower vanishing of $Q_C$ is sufficient for GCW by $H_C\subseteq Q_C$ and exterior duality. Equation (2) correctly records the additional surplus that this stronger target would have to eliminate. The forced upper surplus does not refute this lower-vanishing target.

## Scope and status

The earlier correction concerning the Hermitian inner product is incorporated in the reviewed source. No further correction to its direct formulas or conclusions is required.

This review checks the complete source's direct algebra and logical use of its stated prior boundary. It does not independently recertify every linked imported result, bibliographic theorem attribution, or the exhaustiveness of the reported primary-source search. It performs no numerical rank search, finite replay, or new exploration.

The accepted new conclusion is the Jacobian-socle surplus and equality characterization, together with the generic second-derivative counterexample. These exclude the specified shortcuts. They do not prove RC or GCW, do not supply a generic counterexample to those concentration statements, and do not add parameter coverage.
