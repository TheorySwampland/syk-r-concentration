# Collective faithfulness after two monomial carriers

Date: 2026-10-28. Status: the full projected coefficient tensor has zero common source kernel for every pair of Darboux monomial carriers. Generic injectivity for one actual base remains unresolved.

The two-carrier quotient does not create a source vector that is invisible for every base coefficient. This includes the exceptional opposite-factor overlap left by decomposable primitive tests: one explicit nondecomposable primitive test detects it. The result removes the rank-zero stratum of the actual projected tensor, while retaining the distinction between collective faithfulness and a single generic base injection.

## Actual quotient

Let $E=\Lambda W$, $\dim W=6s+2=2n$, $n=3s+1$, $s\ge2$, and $D=L_W^s$. Set $T=(E/(D))_{4s}$. Let $x,y$ be fixed Darboux basis monomials in coefficient slots of degrees

$$
a_i,a_j\in\{2s,2s+1,2s+2\},
$$

with the unique degree-$2s$ slot understood as in [coupled-carrier-response.md](coupled-carrier-response.md). Put

$$
V_{x,y}=xP_i+yP_j\subseteq T.
$$

The actual base coefficients $\gamma_g$ vary independently in degrees

$$
d_g=(2s+1,2s+2,2s+2,2s+3),
$$

and the corresponding source components of $Z$ have degrees $b_g=4s-d_g\le2s-1$.

**Theorem.** For every such pair $x,y$,

$$
\boxed{
C_\gamma z\in V_{x,y}\text{ for every actual }\gamma
\quad\Longrightarrow\quad z=0.}
\tag{1}
$$

No injectivity or genericity of an individual $C_\gamma$ is needed for this collective statement.

## Decomposable dual test

The low-degree isotropic restriction identity from [base-response-lift.md](base-response-lift.md) says that, for an isotropic line or two-plane $B$ and $d<2s$,

$$
\bigcap_{\substack{A\supset B\text{ isotropic}\\\dim A=2s+2}}
\ker[E_d\to\Lambda^d(W/A)]
=BE_{d-1}.
\tag{2}
$$

The top forms $\lambda_A$ on these $A$ are primitive, annihilate $D$, and furnish actual dual tests on $T$.

Write the carrier supports as $X,Y$ and $I=X\cap Y$. Independence of the base coefficient groups in (1) means that each source component $z_g$ separately satisfies

$$
\gamma_gz_g\in xP_i+yP_j+(D)_{4s}
\quad\text{for every }\gamma_g\in E_{d_g}.
\tag{3}
$$

Every shared factor in $I$ gives a line in (2) annihilating both carriers, so $z_g$ is divisible by all shared factors. Every orthogonal cross pair $u\in X\setminus I$, $v\in Y\setminus I$ gives an isotropic two-plane and forces $z_g\in(u,v)$.

For any monomial coefficient of $z_g$, its support therefore contains $I$ and covers every orthogonal cross edge between $X\setminus I$ and $Y\setminus I$. The graph is complete bipartite with at most the matching of opposite Darboux vectors removed. Since $\deg z_g<\min(a_i,a_j)$, the elementary vertex-cover argument in the base-lift note forces that coefficient to be zero except in the following single configuration:

$$
x=Iu,\qquad y=Iv,\qquad
\deg I=2s-1,\qquad \omega(u,v)\ne0,
\qquad z_a=cI.
\tag{4}
$$

Both carriers then lie in the critical slot, and $u,v$ are opposite basis vectors of one Darboux pair. All other source components are already zero. The next test removes (4) without using a relation between different carrier evaluations.

## Primitive test for the opposite-factor configuration

Normalize $\omega(u,v)=1$, write

$$
W=\langle u,v\rangle\oplus V,
\qquad\dim V=6s,\qquad L_W=uv+L_V,
$$

and retain the monomial $I\in\Lambda^{2s-1}V$.

There exists a decomposable primitive $\lambda_0\in\Lambda^{2s}V$ such that

$$
I\lambda_0\ne0,\qquad L_VI\lambda_0=0.
\tag{5}
$$

Here is an explicit construction for every possible symplectic type of the monomial $I$. Suppose $I$ contains $j$ full Darboux pairs and $2s-1-2j$ singleton planes, where $0\le j\le s-1$. Choose one vector on each of the $s+1+j$ unused pair planes, and choose the opposite vector on $s-1-j$ of its singleton planes. Their product is $\lambda_0$ and has degree $2s$. It contains at most one vector on any pair plane, so it is primitive. Its product with $I$ is nonzero and occupies every one of the $3s$ pair planes; multiplication by $L_V$ therefore kills that product.

Define

$$
\boxed{\lambda=uv\lambda_0-\frac1{s+1}L_W\lambda_0.}
\tag{6}
$$

The contraction identities are

$$
\Lambda_W(uv\lambda_0)=\lambda_0,
\qquad
\Lambda_W(L_W\lambda_0)=(s+1)\lambda_0.
$$

Hence $\lambda$ is primitive of degree $2s+2$, so $D\lambda=0$. Equation (5) gives

$$
\boxed{\lambda I=\frac{s}{s+1}uvI\lambda_0\ne0.}
\tag{7}
$$

In particular $\lambda x=\lambda y=0$. But the perfect top pairing supplies a base coefficient $\gamma_a\in E_{2s+1}$ for which

$$
\operatorname{top}(\lambda\gamma_a I)\ne0.
$$

This contradicts (3) when $c\ne0$ in (4). Thus the exceptional source is also zero, proving (1).

The test (6) is generally not decomposable. Its correction term is essential: it is what retains primitivity while making its product with the shared factor divisible by both opposite carrier factors.

## Consequence for a rank-stratum argument

For fixed $x,y$ define the actual projected evaluation tensor

$$
\Gamma\longrightarrow T/V_{x,y},\qquad
\gamma\longmapsto[C_\gamma z].
$$

Equation (1) proves that its evaluation rank is positive for every nonzero $z\in Z$. Thus the projected rank-zero stratum is empty for the entire source, including arbitrary mixtures of its four slots. This is stronger than checking only highest or decomposable source forms.

It does not prove that one $C_\gamma:Z\to T/V_{x,y}$ is injective. Positive evaluation rank at each source is compatible with a moving kernel; the relevant projective source strata still require a quantitative dimension estimate.

## Borel limitation

For nested isotropic carriers, a Borel subgroup preserving their lines can reduce minimum evaluation-rank questions to highest source types. Such a reduction alone does not bound the dimensions of the full low-rank strata, whose source dimension is exponential in $s$. The polynomial-dimensional source incidence in the central-even notes therefore cannot be transferred unchanged.

There is also a simple obstruction to choosing a maximal-unipotent-fixed base as the desired witness. Every maximal-unipotent-fixed odd form $\gamma_a\in E_{2s+1}$ is a linear combination of highest primitive vectors multiplied by powers of $L_W$. Each has the same highest basis vector $e_1$ as a factor. Consequently the nonzero source

$$
z_a=L_W^{s-1}e_1,\qquad z_b=z_c=z_d=0
$$

lies in the kernel of $C_\gamma$ itself. Thus that particularly symmetric witness cannot establish the two-carrier theorem.

The exact avoiding-star spectrum remains relevant to sharper relative strata, but it supplies no blanket small operator-norm loss. The full single-base injection, its all-degree universal-response consequence, and RC remain open. No finite exterior instance or numerical rank certificate is used here.
