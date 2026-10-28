# A full-row beta response reduces to the forbidden Pfaffian cycle

Date: 2026-10-28. Status: the common-beta stratum with two surjective coefficient rows below is excluded uniformly. The argument derives its required large row subspace from actual dense compatibility; it does not assume a general extension theorem for range-compatible maps. Other common-output-two row families remain separate. The new proof awaits independent review.

The unit [entry](../ENTRY.md) was read in full. The shared base, the actual affine first term, and the exact leading Cartan equation are retained. No finite parameter instance or numerical exterior rank is used.

## Actual hypotheses

Put $p=2s\ge4$ and $n=p+1$. Work over the coefficient field of the fixed generic actual base and first layers, on the common open of the completed results. Let $K\subseteq K_1$ be a fixed actual source subspace with

$$
\dim K=2p=2n-2,
\qquad
\Phi_\tau=c+E_\tau,
\qquad
\operatorname{rank}_{\mathrm{gen}}\Phi_\tau=2p-1.
\tag{1}
$$

Assume its generic first-kernel line has dense image in $\mathbb P(K)$. Suppose there are independent actual response outputs $q_1,q_2\in\bar T^2/JP$, one fixed $(p+1)$-plane $H\subset W^*$ with volume $\omega_H$, and linear maps

$$
x_1,x_2:K\longrightarrow H^*
$$

such that

$$
\boxed{
\Gamma_k(\theta)
=q_1(\iota_{x_1(k)}\omega_H)(\theta_a)
+q_2(\iota_{x_2(k)}\omega_H)(\theta_a).
}
\tag{2}
$$

All noncritical coefficient-dual slots are zero. Require that both $x_1$ and $x_2$ be surjective, in some fixed basis of the two-dimensional output space, and that the two rows are independent for generic $k$.

**Theorem.** Under these actual hypotheses, the generic first-kernel line cannot consist of restrictions of global kernel sections.

The conclusion concerns a genuinely rank-two response. It does not assert that the two row maps of every common-beta family are surjective.

## What dense compatibility forces on the constant term

Using the independent outputs in (2), identify the free target with a subspace of $H\oplus H$. The actual homogeneous map is

$$
E_\tau(k)=(S_\tau x_1(k),S_\tau x_2(k)),
\tag{3}
$$

where $S_\tau:H^*\to H$ runs over every alternating map as the actual critical omitted coefficient varies. The same matrix acts in both rows, because both rows use the same support and the same omitted tuple.

Density of the first-kernel image implies that, for generic $k$, $-c(k)$ belongs to the image of $E_k$. Components of $c$ outside the displayed free target vanish on a dense source set and hence vanish identically. Write $c=(b_1,b_2):K\to H\oplus H$.

Every pair $(Sx_1,Sx_2)$ satisfies the three skew identities. Thus density and polynomial continuation give

$$
\boxed{
x_1(k)(b_1(k))=0,\quad
x_2(k)(b_2(k))=0,\quad
x_1(k)(b_2(k))+x_2(k)(b_1(k))=0
\quad(k\in K).
}
\tag{4}
$$

No claim that the entire constant map is induced by a common alternating matrix has been made.

Let $Z=\ker x_1\cap\ker x_2=\ker\Gamma$. For $z\in Z$, polarizing the first two equations of (4) gives

$$
x_1(k)(b_1(z))=0,
\qquad x_2(k)(b_2(z))=0
\quad(k\in K).
$$

The assumed surjectivity of each row forces $b_1(z)=b_2(z)=0$. Hence every vector of $Z$ lies in every full first kernel.

If a generic global section existed and $Z\ne0$, the first corank in (1) would make the whole first kernel a fixed line in $Z$. Its first free response is zero, and the completed fixed Cartan theorem excludes generic global extension of that line. Thus hypothetical global survival forces

$$
\boxed{x=(x_1,x_2):K\hookrightarrow H^*\oplus H^*\text{ injective}.}
\tag{5}
$$

Its image $M$ has dimension $2n-2$, hence codimension two in $H^*\oplus H^*$.

## The homogeneous kernel forces a fixed beta summand

If the homogeneous map (3) were generically injective on $M$, a nonzero highest-degree minor would make the full affine first map injective, contrary to (1). Therefore (3) has a nonzero kernel for generic alternating $S$.

An odd alternating matrix of size $n=p+1$ generically has kernel $\mathbf kz$, and every nonzero $z\in H^*$ occurs as the generic kernel vector of such a matrix. Thus

$$
M\cap\bigl(\mathbf k^2\otimes z\bigr)\ne0
\quad\text{for generic }z\in H^*.
\tag{6}
$$

Choose two independent linear equations cutting out $M$. Their restriction to the two-dimensional space $\mathbf k^2\otimes z$ is a $2\times2$ matrix $A(z)$, linear in $z$. Condition (6) says $\det A(z)=0$ identically.

Every linear matrix space of rank at most one has a common image line or a common kernel line: the sum of two rank-one tensors has rank two if both corresponding factors are independent. A common image line for $A(z)$ would give one nonzero fixed linear relation between the two defining equations of $M$, contradicting their independence. Consequently there is one fixed nonzero $a=(a_1,a_2)\in\mathbf k^2$ with

$$
A(z)a=0\quad\text{for every }z.
$$

It follows that

$$
\boxed{a\otimes H^*\subseteq M.}
\tag{7}
$$

The matrix $A(z)$ is not identically zero, since the two equations defining $M$ are nonzero. It therefore has rank one generically, so (6) is exactly the fixed-direction line $\mathbf k(a\otimes z)$.

Under the source identification (5), the fixed subspace

$$
L=x^{-1}(a\otimes H^*)\subset K
$$

has dimension $p+1$ and the pure critical beta response

$$
\Gamma_k=(a_1q_1+a_2q_2)\otimes\lambda_k,
\qquad \lambda:L\xrightarrow{\sim}\Lambda^pH.
\tag{8}
$$

The common output is nonzero because $q_1,q_2$ are independent. Moreover the generic homogeneous kernel of (3) is precisely its Pfaffian line in $L$.

## The actual Cartan contradiction

Suppose the full generic first line were global. Clear denominators to obtain a polynomial line value. Its highest homogeneous nonzero term lies in the homogeneous kernel just identified, and is therefore a nonzero rational multiple of the pure critical Pfaffian source in (8).

The highest term of the exact second-jet equation supplies the corresponding actual cycle identity with its unique paired first lift. This is exactly the identity excluded by [global-section-pfaffian-cycle.md](global-section-pfaffian-cycle.md). That theorem does not require the constant first term to preserve $L$ or to be alternating; it only uses its actual pure critical response and this leading cycle.

This contradiction proves the theorem. The proof does not replace $c$ by an unproved common skew multiplier. Its actual compatibility identities force (5), and the leading alternating family itself supplies the fixed subspace (7).

## Remaining scope

This excludes the common-beta response when both coefficient-row projections are surjective and the first kernel is a line. A common-beta family with deficient row projections, a row family without one fixed beta support, and higher first corank require further arguments. Dense first-compatible image alone is not asserted to make a proper generic global subspace fill a higher-dimensional first kernel.
