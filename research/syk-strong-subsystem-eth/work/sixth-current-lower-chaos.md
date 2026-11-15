# Lower Gaussian chaos of the sixth current

Status: the second Gaussian chaos of the sixth current is negligible after multiplication by $L^2$ and compression to any fixed broad central band. The scalar and degree-four Clifford parts of its fourth Gaussian chaos are also negligible. Exact Gaussian regression reduces the current to a positive Gram operator of pure third-chaos columns. The subsequent [degree-twelve lift](sixth-fourth-chaos-lift.md) and [degree-eight operator proof](sixth-fourth-chaos-operator.md) complete the fourth-chaos bound; the sixth chaos is separate. These new deductions await independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. Write $\Pi_k$ for Gaussian chaos projection and $\mathsf P_s$ for Clifford degree projection. These projections commute. All bounds below are for fixed polynomial degree, with constants independent of $L$.

## Setup and linear regression

Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\qquad M=\binom L4,\qquad
d_i=\partial_iG,\quad x_i=[G,d_i],\quad y_i=[G,x_i],
$$

and put

$$
Q_1=\sum_i d_i^\dagger d_i=4qI+2R,\quad
J=\sum_i x_i^2,\quad
Q_3=\sum_i y_i^\dagger y_i,
\qquad q=\tau G^2,\quad R=\mathsf P_4(G^2).
$$

The linear Gaussian component of $y_i$ is exactly

$$
\boxed{\qquad
\Pi_1y_i=a_Ld_i,\qquad a_L=\frac{j_L}{4},
\qquad j_LI=\mathbb EJ.
\qquad}
\tag{1}
$$

To see the form of the regression, contract any pair of Gaussian indices in a cubic word for $y_i$. If the remaining quartet is $I$, its Clifford support is $I\mathbin\triangle\{i\}$. Since $y_i$ has only Clifford degrees three and seven, the degree-five possibility $i\notin I$ vanishes. When $i\in I$, signed permutation covariance makes the coefficient a common scalar multiplying $\partial_i\Gamma_I$. Thus $\Pi_1y_i=a_Ld_i$. Gaussian orthogonality and Hilbert–Schmidt self-adjointness of $\operatorname{ad}_G$ give

$$
4a_L
=\mathbb E\tau\sum_i d_i^\dagger y_i
=\mathbb E\tau J=j_L.
$$

The exact $j_L$ is in [channel-fourth-algebra.md](channel-fourth-algebra.md). An equivalent rational expression is

$$
a_L=\frac{64}{L}
-\frac{144}{L(L-1)}
-\frac{192}{L(L-1)(L-2)}
+\frac{384}{L(L-1)(L-2)(L-3)}
=\frac{64}{L}+O(L^{-2}).
\tag{2}
$$

For a direct contraction interpretation, if $\mu_3$ is the quartic conjugation eigenvalue on Clifford degree three and
$\kappa_3=\mathbb E_{T\subset[L-1],\,|T|=3}(-1)^{|T\cap S|}$ for fixed $|S|=3$, then
$a_L=2(1-\mu_3)+24/L-8\kappa_3/L$.
The first term contracts the two exterior $G$ factors; the nonsandwich $G$–$d_i$ contractions give $24/L$, and the remaining incident-quartet sandwich gives $-8\kappa_3/L$. This agrees with (1).

Set

$$
u_i=\Pi_3y_i=y_i-a_Ld_i,\qquad U=\sum_i u_i^\dagger u_i\ge0.
$$

The exact identity $\sum_i d_i^2=-4qI-2R$, differentiated twice by $\delta=\operatorname{ad}_G$, yields

$$
\sum_i(d_i^\dagger y_i+y_i^\dagger d_i)=2J+2\delta^2R.
$$

Consequently

$$
\boxed{\quad
Q_3=U+2a_LJ+2a_L\delta^2R-a_L^2Q_1.
\quad}
\tag{3}
$$

At an exact eigenspace $P_E$, the double commutator disappears:

$$
P_EQ_3P_E=P_E(U+2a_LJ-a_L^2Q_1)P_E.
\tag{4}
$$

By the established means,

$$
\mathbb EU
=\left(\frac{21504}{L^2}+O(L^{-3})\right)I,
\qquad 21504=37888-4\cdot64^2.
\tag{5}
$$

Equation (4) is an exact-eigenspace reduction. The double commutator is retained in (3) for broad coherent source bands.

## Second-chaos structure

Let $m_LI=\mathbb EQ_3$, with $m_L=37888L^{-2}+O(L^{-3})$. There are deterministic real coefficients $b_{4,L},b_{8,L}$ such that

$$
\boxed{\quad
\Pi_2Q_3
=3m_L(q-1)I+b_{4,L}R+b_{8,L}S_8,
\qquad S_8=\mathsf P_8(G^2)=G^2-qI-R,
\quad}
\tag{6}
$$

and

$$
|b_{4,L}|\le CL^{-2},\qquad |b_{8,L}|\le CL^{-3}.
\tag{7}
$$

The form follows directly from signed permutation covariance. A quadratic Gaussian Wick coefficient with unpaired quartets $I,J$ multiplies the Clifford monomial with support $I\triangle J$. Real Hermiticity allows only output degrees zero, four, and eight, corresponding to $|I\cap J|=4,2,0$. After factoring out $\Gamma_I\Gamma_J$, the coefficient depends only on the intersection size.

For the scalar coefficient in (6), Gaussian radial integration by parts gives

$$
\mathbb E[Q_3(q-1)]
=\frac1M\mathbb E\left[\sum_Ig_I\partial_{g_I}Q_3\right]
=\frac6M\mathbb EQ_3.
$$

Since $\mathbb E(q-1)^2=2/M$, the coefficient is exactly $3m_L$.

### Connected-support count

Every nonzero monomial in a nested-current column $y_i$ has a connected intersection graph of its three quartets, and that graph contains the root label $i$. The first commutator requires its quartet to contain $i$; each subsequent nonzero commutator must intersect the support produced so far. In a product $y_i^\dagger y_i$, the two rooted graphs meet at $i$. Thus the intersection graph of all occurring quartets is connected. This remains true after identifying indices in a Wick contraction.

For a second-chaos coefficient, two quartets $I,J$ remain unpaired and two summed quartets $K,H$ occur in paired positions. Each word coefficient is bounded by a fixed multiple of $M^{-3}$. Its root label has only a bounded number of possibilities once the quartets are fixed.

If $|I\cap J|=2$, the fixed pair is already connected. Attaching two more quartets to a connected union introduces at most six new labels. There are $O(L^6)$ contracted choices, so the coefficient of the quadratic Wick monomial is $O(L^6M^{-3})$. Dividing by the $M^{-1}$ coefficient scale of $R$ gives $b_{4,L}=O(L^6M^{-2})=O(L^{-2})$.

If $I,J$ are disjoint, the four-quartet graph must connect their two fixed components. A connected graph of four four-element sets has union size at most $16-3=13$. The fixed union already contains eight labels, so there are at most five new labels and $O(L^5)$ contracted choices. This gives $b_{8,L}=O(L^5M^{-2})=O(L^{-3})$.

Repeated contracted quartets or coincidences with $I,J$ only reduce the number of free labels. Wick multiplicities and word-order choices are bounded constants. This proves (7) without requiring their exact coefficients.

## Broad-central second-chaos conclusion

For $P_{R_0}=\mathbf1_{[-R_0,R_0]}(G)$ with fixed band radius $R_0$, the coefficient chi-square and established quartic-square estimate give

$$
q-1=O_{L^2}(L^{-2}),\qquad
\|R\|_{L^2(\mathrm{op})}=O(L^{-1/2}),\qquad
\|P_{R_0}S_8P_{R_0}\|_{L^2(\mathrm{op})}=O_{R_0}(1).
$$

Equations (6)–(7) imply

$$
\boxed{\quad
\|L^2P_{R_0}(\Pi_2Q_3)P_{R_0}\|_{L^2(\mathrm{op})}
=O_{R_0}(L^{-1/2}).
\quad}
\tag{8}
$$

This includes every coherent vector in the broad central band.

## A double-commutator correction

The operator $Z=\delta^2R$ has Gaussian chaoses two and four and Clifford degrees four and eight. In particular its scalar Gaussian component is zero. The same covariance argument and connected-support count give

$$
\Pi_2Z=c_{4,L}R+c_{8,L}S_8,\qquad
c_{4,L}=O(L^{-1}),\quad c_{8,L}=O(L^{-2}).
\tag{9}
$$

For this degree-four polynomial there is only one contracted quartet. It introduces at most three new labels if the two unpaired quartets already overlap in two labels, and at most two if it must bridge disjoint unpaired quartets. Dividing the resulting coefficient scales $L^3M^{-2}$ and $L^2M^{-2}$ by $M^{-1}$ proves (9). Connectivity holds because the two factors in $R$ overlap in two labels and each subsequent nonzero commutator intersects the existing union.

Since $P_EZP_E=0$,

$$
P_E(\Pi_4Z)P_E=-P_E(\Pi_2Z)P_E
=O_{L^2(\mathrm{op})}(L^{-3/2})
\tag{10}
$$

uniformly over bounded $E$. Therefore the fourth-chaos regression correction $2a_L\Pi_4\delta^2R$ is $O_{L^2}(L^{-5/2})$ under exact-eigenspace compression. This last conclusion does not replace broad-band compression by an exact eigenspace.

Combining (3), (6), (9), and the established second-chaos decomposition of $J$ also gives

$$
\|L^2P_{R_0}(\Pi_2U)P_{R_0}\|_{L^2(\mathrm{op})}
=O_{R_0}(L^{-1/2}).
\tag{11}
$$

## Lower Clifford grades of the fourth chaos

For a fourth-chaos coefficient of $Q_3$, one quartet is summed in a paired position and four quartets remain unpaired. Connectivity forces the contracted quartet to meet their union, so it introduces at most three new labels. Every coefficient is therefore bounded by $CL^3M^{-3}$.

If the output Clifford degree is $s$, the union of the four unpaired quartets contains at most $(16+s)/2$ labels. Wick orthogonality, with only a fixed factorial loss for repeated labels, gives

$$
\mathbb E\|\mathsf P_0\Pi_4Q_3\|_{2,\tau}^2=O(L^{-10}),
\qquad
\mathbb E\|\mathsf P_4\Pi_4Q_3\|_{2,\tau}^2=O(L^{-8}).
\tag{12}
$$

The deterministic degree-four coefficient estimate $\|X_4\|\le CL\|X_4\|_{2,\tau}$ consequently yields

$$
\boxed{\quad
\|L^2\mathsf P_0\Pi_4Q_3\|_{L^2(\mathrm{op})}=O(L^{-3}),
\qquad
\|L^2\mathsf P_4\Pi_4Q_3\|_{L^2(\mathrm{op})}=O(L^{-1}).
\quad}
\tag{13}
$$

These estimates hold on the full spin space.

Finally, Gaussian differentiation gives the exact identity

$$
\Pi_4Q_3
=\Pi_4\sum_{I,i}(\partial_{g_I}y_i)^\dagger(\partial_{g_I}y_i)
+2a_L\Pi_4(J+\delta^2R).
\tag{14}
$$

Indeed $\Pi_4Q_3=\tfrac12\Pi_4\Delta_gQ_3$ and $\Delta_gy_i=2a_Ld_i$. For $u_i=\Pi_3y_i$, the Wick product formula has no regression term: its fourth-chaos component comes from exactly one cross contraction between the two third-chaos factors. Hence

$$
\Pi_4U=\Pi_4\sum_{I,i}(\partial_{g_I}u_i)^\dagger(\partial_{g_I}u_i).
\tag{15}
$$

The known $\|J^{[4]}\|_{L^2(\mathrm{op})}=O(L^{-3/2})$ and (10) make the explicit correction in (14) negligible at scale $L^{-2}$ on exact eigenspaces. The subsequent [degree-twelve calculation](sixth-fourth-chaos-lift.md) and [connected-graph operator estimate](sixth-fourth-chaos-operator.md) directly close the fourth chaos in broad central bands. The separate sixth-chaos bounds complete the [uniform concentration theorem](sixth-current-concentration.md).
