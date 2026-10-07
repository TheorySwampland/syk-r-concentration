# Jacobian restart review

Date: 2026-10-07. Reviewer: Lacia, root. **PASS for the complete new algebraic sources at the stated scopes.** Root did not derive or draft these arguments. The review used direct exterior algebra, exact duality, and the displayed monomial reductions, with no numerical test or replay. The contributor's report was read but is not counted as fresh independent acceptance. No additional review agent was commissioned.

| Complete source read | SHA-256 |
| --- | --- |
| [Contraction quotient and bootstrap](jacobian-disjoint-volume-and-bootstrap.md) | `a62bebe96854ed163d0571398160bdd7b0eec59aebd55e2acf0fb1306b299f4a` |
| [Exact restart derivation](jacobian-lower-restart.md) | `fb9207f2079ee5cd986b11fc3310d3d932c4d1549169e6b1ebbc96ec1de72625` |
| [Ordinary socle distinction](jacobian-ordinary-socle-note.md) | `eeed1e91a199026b354b80b5b7b28648e4726ab409248637acedf867648d5746` |
| [Contributor check](jacobian-disjoint-volume-review.md) | `f4fd4f35a599d9d6bac4d9ff01ee8b88af29349ef4274694fd871a171c6a365f` |

## Actual quotient

Let $I=\operatorname{Ann}(C)$ and $J=(\iota_f C)$. Since $q$ is odd, contraction of $Ca=0$ gives $(\iota_f C)a=C\iota_f a$. Thus $JI\subseteq(C)$ and every $I$ class defines a $Q=0:_{E/(C)}J$ class. Frobenius annihilator duality identifies $(Q/H)^p$ with the dual of $((C)/(JI))^{N-p}$. This verifies the complete incoming quotient, rather than identifying the ordinary socle with $H$.

For the ideal $D(I)=I+(\iota_fa:a\in I)$, the product rule gives $JI=CD(I)$. If $Cb\in CD(I)$, subtract a representative $Cd$ of the same element to obtain $b-d\in I\subseteq D(I)$; hence $(JI:C)=D(I)$. This proves the complementary degree $N-p-q$ in the quotient formula. Multiplication by $C$ also identifies the surplus with the principal-ideal forms all of whose first contractions remain in that same principal ideal. Both formulations preserve the fixed generator $C$.

For homogeneous cohomology lifts $Z$, contraction of a boundary $Cb$ belongs to $J$, while contracting $C$ recovers the generators of $J$. Every positive-degree $z\in Z$ lies in the ideal of its own contractions by Euler's identity. Consequently $D(I)=J+(\iota_fz:z\in Z)$. There is no degree-zero cohomology lift for nonzero $C$. The identity $D(I)^s=\sum_f\iota_f(I^{s+1})$ for $s<N$ follows from $\sum_i\iota_{f_i}(e_i a)=(N-s)a$ and the product rule; multiplication by arbitrary exterior elements does not create an omitted generator. The proposed single-degree cutoff is therefore equivalent to vanishing of the surplus below the window, conditional on the separate vanishing of $H$ there. It is not an independent proof of that latter condition.

The surplus vanishes in degrees zero and one: a nonzero $r$-form has at least $r$ independent contractions, by projecting onto one coordinate support with a nonzero coefficient. Such a contraction space cannot lie in the one-dimensional principal degree-$q$ line when $r=q+1$. The forced upper surplus band also follows from the minimum degree of $I$ and the fact that one contraction lowers degree by one.

## Disjoint volume and openness

The odd differential on the sum of disjoint volumes is the tensor-product differential, with the usual exterior signs. Each block has just one contractible scalar-to-volume pair and the stated intermediate-degree cohomology. Its literal tensor representatives occupy all $r$ blocks. Modulo the Jacobian ideal, each block has occupancy at most $q-2$. Their first contractions generate exactly the monomials occupying at least $r-1$ blocks: the reverse inclusion follows by filling the one missing block with one variable and contracting it. Spectators add the factor $(1+t)^s$ and no further restriction. This proves every coefficient of the displayed quotient polynomial.

The top quotient degree is $s+(r-2)(q-2)$ for $r\ge2$, so the first surplus degree is exactly $2r+q-4>r$. The first $H$, and hence $Q$, degree is $r$. For $r=1$, a block variable lies in $I$ and its contraction is one; thus $D(I)=E$ and the surplus vanishes directly. The degree-zero conclusion requires no generic or linear-factor theorem.

The openness argument is necessary and correct. Exactness at the special witness forces both neighboring differential ranks to be global maxima: their separate maximal-rank opens intersect, and any increase would contradict the square-zero rank-sum inequality. For $p<r$, this includes the incoming maps defining both quotient spaces in the Jacobian action, namely degrees $p-q$ and $p-1$. On that common rank open they are vector bundles; the actual derivative action is algebraic and injectivity is open. Finite intersection proves generic $Q^p=0$ for $p<\lfloor N/q\rfloor$ in the full coefficient space. It supplies no new RC range beyond the direct cohomology witness.

At $r=2,s=0$, the quotient polynomial is one. Thus $D(I)=E_{>0}$, while the tensor representatives give $H^0=H^1=0$ and $H^2=U\otimes W$ of dimension $q^2$. For every odd $q\ge5$, this is below the closed lower endpoint $q/2$. The previous degree-one map is injective, as is the scalar map. The example therefore disproves the exact proposed pointwise bootstrap even with every preceding rank maximal and contraction generation in all positive degrees. It is a special form in a dimension where generic RC is already accepted, and gives no generic counterexample.

## Ordinary socle

The eight displayed derivatives of $xad+ybe+(x+y)cf+abf-dec$ have the stated signs. Their root-only quadratic projections are independent. The relation $ad=be=-cf$ removes all root triples except the eight listed; four derivative multiples remove four, the two remaining derivative multiples remove $abc,def$, and the two surviving monomials are related by $cde=-abf$. Substitution gives $xcf=ycf=abf$, hence $3abf=0$. All one-Cartan and two-Cartan triples then vanish by the listed reductions. These steps cover every cubic monomial.

Thus $J^3=E^3$ and the quotient Hilbert series is $1+8t+20t^2$. The independent root projections also make the degree-two Jacobian space disjoint from $\langle x,y\rangle\wedge V$, which excludes any linear socle element. Derivative rank eight and $J^3=E^3$ are both polynomial rank-open conditions, so the full coefficient open has a twenty-dimensional ordinary degree-two socle below $5/2$. This refutes only the ordinary-socle substitution. Since $D(I)\supseteq J$, the actual surplus vanishes below the window there; intersecting with the separately accepted cubic GCW open makes the actual lower $Q$ vanish.

## Disposition

The exact identities, generic lower-$Q$ range, ordinary-socle counterexample, and two-volume bootstrap obstruction all pass. The review does not prove generic lower-$Q$ vanishing up to the moving edge or any new concentration case. Stopping further local contraction calculations is justified by the demonstrated failure of the proposed forward premise. A future generic deformation estimate would be a genuinely new input and is not excluded by these examples.
