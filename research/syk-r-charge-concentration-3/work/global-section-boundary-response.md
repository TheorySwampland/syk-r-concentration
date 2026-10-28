# The full skew response forced at the first remaining size

Date: 2026-10-28. Status: the response equality, affine normal form, and exclusion of every proper skew block below are proved. They give necessary actual structure for a surviving branch with $\dim K_1=p+1$, where $p=2s$. The remaining full skew block is not excluded, and universal RC remains unresolved. The new arguments have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The actual shared base, all four coefficient slots, the constant term of the compatible first obstruction, and one common global source are retained. No finite $(q,N)$ enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## Boundary hypothesis

Use the fixed actual generic base and first layers on the common nonempty open supporting the preceding results. Put

$$
p=2s\ge4,\qquad n=p+1,\qquad K=K_1,
\qquad \dim K=n.
$$

The actual omitted space is

$$
\mathcal E=\Lambda^{p-1}W\oplus(\Lambda^pW)^2
\oplus\Lambda^{p+1}W,
$$

and the first compatible map is

$$
\Phi_\tau=c+E_\tau:K\longrightarrow V.
\tag{1}
$$

Assume its generic rank is $p$ and that a generic actual omitted tuple has a nonzero global kernel section. By the exact jet theorem, the first kernel is then a line and its unique line value must pass the second obstruction. The [Cartan codimension theorem](global-section-cartan-codimension.md) shows that this is the first possible size not already excluded.

For $k=xu_0+yu_1$, retain

$$
\Gamma_k(\theta)=[(F_\theta u_0,F_\theta u_1)]
\in\mathcal R=\overline T^2/J(P),
\qquad
E_k(\tau)(v)=\Gamma_k(v\tau).
\tag{2}
$$

The free target in (2) is identified with its actual image inside $V$. Whenever compatibility below forces $c(k)$ into that image, the same identification is used for the constant term; no component of the original compatible target is discarded.

## The moving first line fills the whole projective source

Let $\kappa$ be the rational map from the maximal-rank omitted open to $\mathbb P(K)$ assigning $\ker\Phi_\tau$.

If $E_{\kappa(\tau)}=0$ generically, first compatibility also gives $c(\kappa(\tau))=0$. Hence this line lies in the fixed subspace $\ker c\cap\bigcap_\sigma\ker E_\sigma$, which is contained in every first kernel. Since that kernel has dimension one generically, it is a fixed line. The fixed quadratic Cartan exclusion then rules out a generic global section. Thus under the boundary hypothesis, $E_{\kappa(\tau)}\ne0$ generically.

The constant-rank derivative identity applied to (1) gives

$$
\operatorname{im}E_{\kappa(\tau)}
\subseteq\operatorname{im}\Phi_\tau.
$$

The actual positive-rank floor is $p$, while the target on the right has dimension $p$. Therefore

$$
\operatorname{rank}E_{\kappa(\tau)}=p.
\tag{3}
$$

Let $Y$ be the closure of the image of $\kappa$. For a generic $[k]\in Y$, the equation $c(k)+E_k(\tau)=0$ has an affine solution space of dimension $\dim\mathcal E-p$. It meets the maximal-rank open, where its line $[k]$ is the unique first kernel. Thus the graph incidence has dimension

$$
\dim Y+\dim\mathcal E-p=\dim\mathcal E.
$$

It follows that $\dim Y=p=\dim\mathbb P(K)$, so

$$
\boxed{\kappa\text{ is dominant onto }\mathbb P(K).}
\tag{4}
$$

The rank-$\le p$ condition is closed. Together with the positive-rank floor, this gives

$$
\boxed{\operatorname{rank}E_k\in\{0,p\}
\quad\text{for every }k\in K.}
\tag{5}
$$

Also, for generic $k$, the retained constant term satisfies $-c(k)\in\operatorname{im}E_k$.

## Equality in the exterior shadow

**Lemma.** If $\operatorname{rank}E_k=p$, then $\Gamma_k$ has rank one and

$$
\boxed{\Gamma_k=q_k\otimes\lambda_k,}
\tag{6}
$$

where $0\ne q_k\in\mathcal R$ and $\lambda_k\in\Lambda^pW^*$ is decomposable. The other three coefficient-dual slots are zero.

**Proof.** By the exact contraction-shadow formula in [joint-column separation](joint-column-separation.md), the contraction shadow of $\operatorname{im}\Gamma_k^*$ has dimension $p$. A nonzero exterior form of degree $j$ has contraction rank at least $j$. Therefore no component of degree $p+1$ or $p+2$ can occur. Every nonzero element of $\operatorname{im}\Gamma_k^*\subseteq\Lambda^pW^*$ has contraction rank exactly $p$ and hence is decomposable: it is a top form on its $p$-dimensional contraction support.

For such a form $\lambda$, its contraction shadow is $\Lambda^{p-1}\operatorname{supp}(\lambda)$, already of dimension $p$. Any second nonzero form has the same shadow, since the total shadow has dimension $p$. This determines the same $p$-dimensional support, so the second form is proportional to the first. Thus $\operatorname{im}\Gamma_k^*$ is a line, proving (6). $\square$

Linearity in $k$ and (5) now show that the linear space $\Gamma(K)$ consists entirely of tensors of rank at most one. Consequently one of the following holds:

* There is a fixed nonzero decomposable $\lambda$ and a linear map $Q:K\to\mathcal R$ such that $\Gamma_k=Q(k)\otimes\lambda$.
* There is a fixed nonzero $q\in\mathcal R$ and a linear map $\lambda:K\to\Lambda^pW^*$ such that $\Gamma_k=q\otimes\lambda(k)$, with every nonzero $\lambda(k)$ decomposable.

To see this directly, the sum of $q_1\otimes\lambda_1$ and $q_2\otimes\lambda_2$ has rank two whenever both pairs of factors are independent. Starting with two tensors therefore forces one common factor, and a third tensor cannot change which factor is common. A one-dimensional image fits either description.

## The constant term excludes a varying output factor

Suppose first that $\Gamma_k=Q(k)\otimes\lambda$, with $\dim Q(K)\ge2$. Let $U=\operatorname{supp}\lambda$, of dimension $p$, and define the surjective linear map

$$
f:\mathcal E\longrightarrow U,
\qquad f(\tau)(v)=\lambda(v\tau_a).
$$

The image of $E_k$ is $Q(k)\otimes U$. By (4), $c(k)$ belongs to this space for generic $k$. Linearity then forces

$$
c(k)=Q(k)\otimes t_0
\quad\text{for one fixed }t_0\in U.
\tag{7}
$$

Indeed $c$ kills $\ker Q$: adding an element of that kernel leaves $Q(k)$ unchanged, and using two independent values of $Q(k)$ makes the intersection of their tensor lines zero. On the quotient, comparing two independent vectors and their sum makes the second tensor factor constant.

Equation (1) is now

$$
\Phi_\tau(k)=Q(k)\otimes(t_0+f(\tau)).
$$

Its generic kernel is the fixed space $\ker Q$. If that space is one-dimensional, the fixed Cartan exclusion removes the global section; if its dimension differs from one, it contradicts the boundary first rank. Thus this branch is excluded.

It remains to use the common-output description

$$
\boxed{\Gamma_k=q\otimes\lambda(k).}
\tag{8}
$$

The density in (4) also forces $c(k)=q\otimes b(k)$ for a linear map $b:K\to W^*$, with

$$
b(k)\in\operatorname{supp}\lambda(k)
\quad\text{for generic }k\notin\ker\lambda.
\tag{9}
$$

## Linear spaces of decomposable forms

Put $\Lambda=\lambda(K)$. A linear space consisting of decomposable $p$-forms is contained in one of the following two types:

* An $\alpha$ space: every support contains one fixed $(p-1)$-plane $R$, so $\Lambda\subseteq\rho\wedge(W^*/R)$ for $0\ne\rho\in\Lambda^{p-1}R$.
* A $\beta$ space: every support is contained in one fixed $(p+1)$-plane $H\subseteq W^*$, so $\Lambda\subseteq\Lambda^pH$.

Here is an elementary proof, including the possible overlap of the two types. Two independent forms whose sum is decomposable have supports meeting in dimension $p-1$. Call their intersection $R$ and their sum $H$, of dimension $p+1$. Every further support adjacent to both either contains $R$ or lies in $H$. If one further support lies in $H$ without containing $R$, a support containing $R$ but not lying in $H$ would meet it in only dimension $p-2$, a contradiction. Thus either all supports contain $R$, or all lie in $H$. A one-dimensional space can always be placed in a $\beta$ space.

Suppose the $\alpha$ description has $\dim\Lambda\ge2$. Choose a fixed complement to $R$ and write

$$
\lambda(k)=\rho\wedge t(k).
$$

By (9), $b(k)$ modulo $R$ is proportional to $t(k)$. Since $t(K)$ has dimension at least two, linearity gives $b(k)\bmod R=a\,t(k)$ for one scalar $a$, including zero on $\ker t$. On the other hand, contraction of $\rho\wedge t(k)$ against $\tau_a$ gives, modulo $R$,

$$
E_\tau(k)\bmod(q\otimes R)
=q\otimes\ell(\tau)t(k),
$$

where $\ell$ is the nonzero linear functional $\pm\langle\rho,\tau_a\rangle$. Hence generic first compatibility forces $t(k)=0$. On $\ker t$, the entire free response is zero, so the remaining first kernel is fixed. The boundary hypothesis is again excluded by the fixed Cartan theorem.

Therefore only the $\beta$ description remains.

## The complete affine skew normal form

Choose $H\subseteq W^*$ with $\dim H=n=p+1$ and $0\ne\mathrm{vol}\in\Lambda^nH$. Write

$$
\lambda(k)=\iota_{x(k)}\mathrm{vol},
\qquad x:K\longrightarrow H^*,
\qquad L=x(K),\quad r=\dim L,
\quad Z=\ker x.
\tag{10}
$$

By (9), $b:K\to H$ satisfies $x(k)(b(k))=0$. Polarization gives

$$
x(k)(b(l))+x(l)(b(k))=0.
\tag{11}
$$

In particular $b(Z)\subseteq L^{\perp}\subset H$. The dimensions of $Z$ and $L^{\perp}$ are both $n-r$. If $b|_Z$ had a nonzero kernel, it would give a fixed first-compatible vector. Since the generic first kernel has dimension one, that would make the entire first kernel fixed, contradicting generic global survival. Therefore

$$
\boxed{b|_Z:Z\xrightarrow{\sim}L^{\perp}.}
\tag{12}
$$

For an omitted tuple $\tau$, define $S_\tau:H^*\to H$ by

$$
(S_\tau x)(v)=
(\iota_x\mathrm{vol})(v\tau_a).
\tag{13}
$$

It is skew with respect to the natural duality. As $\tau_a$ varies, these maps range over all skew forms: the projection of $\tau_a$ onto $\Lambda^{n-2}H^*$ is unrestricted, and volume duality identifies that space with the full skew-matrix space. All other omitted slots remain free; they simply do not occur in this first response.

The actual first equation becomes

$$
\boxed{b(k)+S_\tau x(k)=0.}
\tag{14}
$$

Modulo $L^{\perp}$, (11) makes the induced constant map $B:L\to L^*$ skew. After choosing a complement to $Z$ in $K$, (14) reduces exactly to

$$
(B+S_\tau|_L)x=0.
\tag{15}
$$

Every solution of (15) has a unique lift to $k\in K$, because (12) solves its remaining $L^{\perp}$ equation. The generic matrix in (15) is an unrestricted skew $r\times r$ matrix. Its generic corank is zero for even $r$ and one for odd $r$: this follows from the elementary block normal form of an alternating bilinear form, and a nonzero Pfaffian minor realizes the maximum even rank.

The assumed first corank is one. Thus

$$
\boxed{r\text{ is odd}.}
\tag{16}
$$

The constant $B$ has not been dropped; it translates the skew family and will enter lower-degree terms of the polynomial lift below.

## An actual affine-fiber exclusion

The following lemma uses the cycle map and actual coefficient factorization from [the Cartan codimension proof](global-section-cartan-codimension.md).

**Lemma.** Let $0\ne k\in Z_{\mathrm{inv}}$ be fixed. Let $\lambda\in\Lambda^pW^*$ be decomposable, set $U=\operatorname{supp}\lambda$, and put $f_\lambda(\tau)(v)=\lambda(v\tau_a)$. Its image is $U$. For any $0\ne t\in U$, the quadratic Cartan potential $\mathcal P_k$ cannot vanish on the entire affine fiber

$$
f_\lambda(\tau)=t.
\tag{17}
$$

**Proof.** The dual image of $f_\lambda$ is $\Lambda^{p-1}U$ in the critical omitted-dual slot. For generic $v$ with $t(v)\ne0$,

$$
\operatorname{im}f_\lambda^*
\cap\operatorname{ann}(\ker\rho_v)
=\mathbb C\,\iota_v\lambda,
\qquad \rho_v(\tau)=v\tau.
\tag{18}
$$

Indeed contraction by the nonzero functional $v|_U$ has a one-dimensional kernel on $\Lambda^{p-1}U$, namely $\Lambda^{p-1}\ker(v|_U)$, spanned by $\iota_v\lambda$.

It follows by elementary linear duality that the image under $\rho_v$ of the affine fiber (17) is precisely the affine hyperplane in $\operatorname{im}\rho_v$ defined by

$$
\lambda(\theta_a)=t(v).
\tag{19}
$$

Now $Q_{k,v}(\tau)=F_{v\tau}T_k(v\tau)$ factors through $\rho_v$ and is homogeneous quadratic in its coefficient argument. If $\mathcal P_k$ vanished on (17), this homogeneous quadratic would vanish on (19). Since $t(v)\ne0$, scaling any vector with $\lambda(\theta_a)\ne0$ onto that hyperplane proves that the quadratic is identically zero on $\operatorname{im}\rho_v$.

This holds for generic $v$, hence for every $v$ by polynomial dependence. The uniform fixed-cycle exclusion then gives $k=0$, a contradiction. $\square$

This lemma requires the full affine fiber with nonzero offset. Merely vanishing on a linear fiber through zero would not give the scaling argument.

## Every proper odd skew block is excluded

Suppose $r<n$ in (10), so $Z\ne0$. Use a fixed splitting $K=Z\oplus L$. Let

$$
w(\tau)=\operatorname{Pfvec}(B+S_\tau|_L)
$$

be the vector of signed maximal Pfaffians. It spans the generic kernel of (15) and has degree $(r-1)/2$ in $\tau$. For $r=1$ this means the nonzero constant vector. Its highest homogeneous term is

$$
w_{\mathrm{top}}(\tau)=\operatorname{Pfvec}(S_\tau|_L).
$$

Solving the remaining equation using (12) gives a polynomial generator of the full first kernel. Its highest homogeneous source term has degree $(r+1)/2$ and lies in $Z$:

$$
\boxed{
k_{\mathrm{top}}(\tau)
=-(b|_Z)^{-1}
\operatorname{pr}_{L^{\perp}}
S_\tau w_{\mathrm{top}}(\tau).
}
\tag{20}
$$

This term is nonzero: the cross entries of $S_\tau$ between $L$ and its complement are independent of the skew block on $L$, and $L^{\perp}\ne0$. The constant map $b$ and the constant skew block $B$ contribute only smaller degrees, so neither changes (20).

Generic global survival makes the exact second obstruction vanish on this polynomial first-kernel generator. Taking its highest homogeneous term, as justified in [global-section-second-obstruction.md](global-section-second-obstruction.md), gives

$$
\mathcal P_{k_{\mathrm{top}}(\tau)}(\tau)=0.
\tag{21}
$$

Choose $0\ne x_0\in L$ and $0\ne t\in L^{\perp}$. Consider the affine fiber

$$
S_\tau x_0=t.
\tag{22}
$$

It is nonempty. Within this fiber, the skew block on $L$ has $x_0$ in its kernel and generically has no further kernel, since the quotient $L/\mathbb Cx_0$ has even dimension and can carry a nondegenerate alternating form. Hence on a dense open of (22),

$$
w_{\mathrm{top}}(\tau)=f(\tau)x_0,
\qquad f(\tau)\ne0.
$$

Equation (20) becomes $k_{\mathrm{top}}=-f(\tau)(b|_Z)^{-1}t$. Thus (21), followed by density in the irreducible affine fiber, says that the fixed nonzero vector $(b|_Z)^{-1}t\in Z\subseteq Z_{\mathrm{inv}}$ has its Cartan potential zero on all of (22).

But (22) is exactly the fiber (17) for the decomposable form $\lambda_0=\iota_{x_0}\mathrm{vol}$. Its support is $\ker x_0$, which contains the nonzero $t\in L^{\perp}$. The affine-fiber lemma gives a contradiction. This excludes every proper odd block, including the common-dual rank-one case.

## The surviving full block and actual restrictions

Under the boundary hypothesis, the only remaining possibility is

$$
\boxed{
\dim H=p+1,\qquad
\lambda:K\xrightarrow{\sim}\Lambda^pH,
\qquad \Gamma_k=q\otimes\lambda(k),
\qquad Z_{\mathrm{inv}}=0.
}
\tag{23}
$$

The first equation is the full odd skew system $b+S_\tau$ of size $p+1$. Here $b:H^*\to H$ is skew, and can be absorbed into a translation of the critical omitted coordinates because (13) supplies every skew entry. Its generic kernel is the Pfaffian vector, whose highest homogeneous degree is $p/2=s$. This identifies the remaining moving line; it does not prove that it passes the actual second obstruction.

There are additional necessary actual restrictions. For every pencil kernel, $\Gamma_k(a)=\Gamma_k(b)=0$, because the corresponding pairs in (2) are joint-column images of $-u_0$ and $-u_1$. Also $\Gamma_k(D)=0$, since this critical coefficient direction acts trivially. In (23), these identities imply

$$
\boxed{
D|_{H^*}=0,\qquad
a_a|_{H^*}=0,\qquad b_a|_{H^*}=0
\quad\text{in }\Lambda^pH^*.
}
\tag{24}
$$

In particular the projected symplectic bivector on the $(p+1)$-dimensional quotient $H^*$ has rank at most $p-2$: its $s$th power is the first element in (24), and the largest possible rank on this odd-dimensional space is $p$.

The common output $q$ belongs to the actual quadratic-generator target $Q_2$, under the socle identification in [pencil-generator-constraint.md](pencil-generator-constraint.md). It obeys the additional condition

$$
\boxed{D_\theta q=0\quad\text{for every actual coefficient direction }\theta.}
\tag{25}
$$

Indeed, up to the fixed sign, $D_\theta k=\lambda(k)(\theta)q$. The coefficient functionals $k\mapsto\lambda(k)(\theta)$ span $K^*$ by (23). Commutativity gives

$$
\lambda(k)(\eta)D_\theta q
=\lambda(k)(\theta)D_\eta q.
$$

Choose $k$ separating two independent such functionals to make both subsequent actions zero. A direction whose functional is zero is handled by pairing it with any nonzero functional. This proves (25).

Finally, the endpoint source maps, including their highest primitive critical projections, remain injective at every point of the reference pencil by [global-section-top-primitive.md](global-section-top-primitive.md). Thus (23) concerns a genuine $p+1$-dimensional family of actual source endpoints, not an arbitrary skew-matrix substitute.

The remaining task is to test the Pfaffian moving line of (23) against the unique actual paired source lifts and the full Cartan boundary, using (24)--(25). No universal coefficient-linear map on the full coefficient space, and no global section, is inferred merely from this necessary skew normal form.
