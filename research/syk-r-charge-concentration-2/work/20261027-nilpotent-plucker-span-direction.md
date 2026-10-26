# A nilpotent Plücker span direction

Date: 2026-10-27. Author: Lacia research team. Status: a uniform scheme-theoretic example and a scope clarification, awaiting independent review. The unit entry was read in full. No finite exterior-complex instance, enumeration, or numerical rank calculation was used.

A codimension-three linear section of a Grassmannian can have a reduced Plücker span of codimension four. The missing linear direction is genuinely nilpotent on the projective section. Its dimension is exactly one throughout the construction; it does not grow when $q$ or the ambient dimension grows. This shows why alignment on the reduced section cannot be extended to the whole multiplier space by simply identifying their linear spans.

## Uniform section

Let $2\le t\le n-2$, let $R$ have dimension $n$, and choose a basis containing a set $H$ of $t-2$ indices and four further indices denoted $1,2,3,4$. Let $p_{Hij}$ denote the corresponding Plücker coordinate on $\Lambda^tR$, with compatible orderings. One Plücker relation on $G=\operatorname{Gr}(t,R)$ is

$$
p_{H12}p_{H34}-p_{H13}p_{H24}+p_{H14}p_{H23}=0.
\tag{1}
$$

Define the vector subspace

$$
J=\{p_{H12}-p_{H34}=p_{H13}=p_{H14}=0\}
\subset\Lambda^tR
\tag{2}
$$

and the scheme-theoretic section $Y=G\cap\mathbb P(J)$. The three linear conditions are independent, so $J$ has codimension three.

Put $h=p_{H12}|_Y=p_{H34}|_Y$. Relation (1) gives

$$
\boxed{h^2=0\quad\text{on }Y.}
\tag{3}
$$

Thus the reduced section $X=Y_{\mathrm{red}}$ lies in the projectivization of

$$
J'=\{p_{H12}=p_{H34}=p_{H13}=p_{H14}=0\}.
\tag{4}
$$

The span assertion is exact. Every coordinate $t$-monomial except the four indexed by $H12,H34,H13,H14$ belongs to $J$ and is decomposable. Its projective point therefore belongs to $X$. Those points span $\mathbb P(J')$, while (3) gives the opposite containment. Consequently

$$
\boxed{\qquad
J_{\mathrm{dec}}:=\operatorname{span}\{F\in J:F\text{ decomposable}\}
=J',\qquad
\dim(J/J_{\mathrm{dec}})=1.
\qquad}
\tag{5}
$$

Other Plücker equations may impose further nonlinear conditions on $X$, but cannot impose another linear equation on its span: all the coordinate points just used remain in $X$.

## Nonzero projective nilpotent

The section $h$ in (3) is nonzero on $Y$; it is not merely a homogeneous-ring element that disappears after projectivization.

Let $A=\mathbb C[\varepsilon]/(\varepsilon^2)$ and consider the decomposable $t$-vector

$$
F_\varepsilon
=\operatorname{vol}_H\wedge
(e_2+\varepsilon e_4)\wedge(e_3+\varepsilon e_1).
\tag{6}
$$

Its $H23$ coordinate is $1$, so it defines an $A$-valued point in the corresponding projective affine chart. Its relevant coordinates are

$$
p_{H12}=p_{H34}=-\varepsilon,
\qquad p_{H13}=0,
\qquad p_{H14}=-\varepsilon^2=0.
$$

It therefore belongs to $Y(A)$ and pulls $h$ back to $-\varepsilon\ne0$. This proves the claimed nonzero nilpotent linear direction.

The construction applies uniformly to the research parameters $t=q-3$, $n=3q-2$, for every odd $q\ge5$. Its span defect remains exactly one. The growing dimension of the ambient Grassmannian does not enlarge that defect in this example; no bound on defects of other linear sections is asserted.

## Actual projection caveat

The [hyperplane-incidence theorem](20261027-hyperplane-incidence-primitive-alignment.md) aligns the actual primitive map on the span of the reduced decomposable section. The example above shows that even a projective linear section can retain an additional nilpotent linear direction outside that span. Reduced support and reduced Plücker span must therefore remain distinguished from the original vector space $J$.

For an actual multiplier kernel $J_b$, after alignment on $J_{\mathrm{dec}}$ the residual primitive map factors through $J_b/J_{\mathrm{dec}}$. Its exact rank identity gives

$$
\dim(J_b/J_{\mathrm{dec}})
\ge\binom{2q-3}{q-3}-\rho(b).
\tag{7}
$$

Thus an actual low-rank survivor would require the much larger span defect specified by (7). The one-dimensional defect in (5) does not provide such a survivor.

No balanced coefficient or nonzero actual column class realizing (2) is constructed or claimed. This is a warning about the geometric span inference, not a counterexample to actual primitive alignment. It also does not contradict extension results for regular scheme-theoretic linear sections: such results control the relevant quotient-bundle section, rather than asserting equality of the reduced and scheme-theoretic Plücker spans.
