# Unit-orbit structure of the ordinary square Koszul complex

Date: 2026-10-28. Status: the equivariant support statement, torsion identification, and explicit gradient-map description below are proved uniformly. They do not prove that the identified torsion is zero. No finite n example enumeration or numerical rank calculation is used.

The unit [entry](../ENTRY.md) was reread in full. This note concerns only the ordinary Koszul complex in the rectangle torsion question. Its Koszul boundaries have unrestricted polynomial coefficients. The restricted boundary quotient in the rectangle construction is a different module.

## Grading and the unit action

Put $m=n+1$ and

$$
R=\mathbb C[a_0,\ldots,a_{m-1}],\qquad
A(z)=\sum_{i=0}^{m-1}a_i z^i,
\qquad
b_r=[z^r]A(z)^2\quad(0\le r<m).
$$

Let

$$
\mathcal K=R\otimes\Lambda(e_0,\ldots,e_{m-1}),
\qquad d(e_r)=b_r.
$$

Every $a_i$ has ordinary internal degree one and every $e_r$ has internal degree two. Thus an element of $H_1$ represented by coefficients of degree n has internal degree $n+2=m+1$.

Consider the connected algebraic group

$$
G=(\mathbb C[z]/z^m)^\times.
$$

Writing $E(z)=\sum_{r=0}^{m-1}e_rz^r$, a unit $u(z)\in G$ acts by

$$
\boxed{A(z)\longmapsto u(z)A(z),\qquad
E(z)\longmapsto u(z)^2E(z)\pmod {z^m}.}
\tag{1}
$$

This is an invertible linear change of the even variables and of the odd generators. It preserves homological and ordinary internal degree, and

$$
d(u^2E)=u^2A^2=(uA)^2.
$$

Hence (1) is an algebraic action by differential graded algebra automorphisms. Every ordinary Koszul homology module is G-equivariant. The action need not preserve the separate jet weight; that weight is not used in the support argument.

## Associated primes are valuation primes

For $0\le j\le m$, let

$$
P_j=(a_0,\ldots,a_{j-1}),\qquad L_j=V(P_j),
$$

with $P_0=(0)$ and $P_m=\mathfrak m$. The G-orbits on the affine coefficient space are exactly

$$
L_j\setminus L_{j+1}\quad(0\le j<m),
\qquad L_m=\{0\}.
\tag{2}
$$

Indeed a nonzero truncated series of valuation j has the form $z^jv(z)$ with v a unit modulo $z^{m-j}$. Multiplication by a lift of $v^{-1}$ carries it to $z^j$. Its orbit closure is $L_j$.

**Theorem.** Every associated prime of every ordinary Koszul homology module $H_i(\mathcal K)$ has the form

$$
\boxed{P_j\qquad\left(\left\lceil\frac m2\right\rceil\le j\le m\right).}
\tag{3}
$$

**Proof.** The finite associated-prime set of a finitely generated equivariant module is preserved by G. Since G is connected, each associated prime is fixed: its orbit in that finite set has one point. A G-invariant irreducible closed subset is the closure of one orbit in the finite decomposition (2), hence has prime ideal $P_j$.

The ideal $I=(b_0,\ldots,b_{m-1})$ annihilates every Koszul homology module. Its reduced zero set consists precisely of series whose valuation is at least $\lceil m/2\rceil$, because the square of a nonzero series of valuation j has valuation $2j$. Thus $\sqrt I=P_{\lceil m/2\rceil}$ and only the primes in (3) can occur. $\square$

This proof specifies the possible associated primes; it does not claim that all of them occur.

## Last-variable torsion is exactly origin torsion

Let $t=a_{m-1}=a_n$. Among the primes in (3), the only one containing t is $P_m=\mathfrak m$. Consequently

$$
\boxed{
(0:_{H_i}t^\infty)=H^0_{\mathfrak m}(H_i)
\quad\text{for every }i.}
\tag{4}
$$

To prove the nontrivial inclusion, let $T=(0:_{H_i}t^\infty)$. Every associated prime of T is an associated prime of $H_i$ containing t. Equation (3) therefore gives $\operatorname{Ass}(T)\subseteq\{\mathfrak m\}$, so T has finite length. Conversely every finite-length graded submodule is killed by a power of t. This proves (4).

Thus last-variable regularity is equivalent to the absence of origin torsion in all degrees for this ordinary DGA. At the required degree the question is exactly

$$
\boxed{(0:_{H_1}a_n^\infty)_{n+2}=0.}
\tag{5}
$$

Regularity of $a_n$ on $H_0$ supplies no argument that the associated prime $P_m$ is absent from $H_1$. Equation (4) retains that missing assertion rather than transferring regularity between homology degrees.

## The explicit critical polynomial

There is also a uniform Jacobian-ideal interpretation. Define

$$
F_n=[z^n]A(z)^3.
$$

Then

$$
\boxed{\frac{\partial F_n}{\partial a_i}=3b_{n-i}.}
\tag{6}
$$

Therefore I is exactly the gradient ideal of the homogeneous cubic $F_n$, up to the reversed order and nonzero scalar of its generators. Its Hessian is the anti-triangular matrix

$$
\frac{\partial^2F_n}{\partial a_i\partial a_j}
=
\begin{cases}
6a_{n-i-j},&i+j\le n,\\
0,&i+j>n.
\end{cases}
$$

Reversing its columns makes it triangular. Hence

$$
\boxed{\det\operatorname{Hess}(F_n)
=(-1)^{m(m-1)/2}6^m a_0^m.}
\tag{7}
$$

The associated projective gradient map is explicitly birational. On $a_0\ne0$, the normalized equation

$$
\frac{B(z)}{b_0}=\left(\frac{A(z)}{a_0}\right)^2
\pmod {z^{n+1}}
$$

is inverted by the formal square root with constant coefficient one. Write

$$
\sqrt{B(z)/b_0}
=\sum_{i=0}^{n}\frac{c_i(b)}{b_0^i}z^i\pmod {z^{n+1}},
$$

where $c_i$ is homogeneous of degree i and $c_0=1$. The homogeneous inverse coordinates are

$$
g_i(b)=b_0^{n-i}c_i(b),\qquad
g_i(b(a))=a_i a_0^{2n-1}.
\tag{8}
$$

For $n\ge2$ the forward map is quadratic. The inverse coordinates have degree n and no common factor: $g_0=b_0^n$, while $g_n$ has the nonzero term $\binom{1/2}{n}b_1^n$. These formulas give an exact potential entry point for results about gradient ideals, Rees algebras, or symmetric powers. They do not establish that I is of linear type or syzygetic.

## The remaining ordinary obstruction

The [derived-depth reduction](koszul-derived-depth.md) identifies the requested finite-length part of $H_1$ with that of $\operatorname{Sym}^2_R I$, retaining the internal degree. The present note adds the finite-orbit associated-prime classification and the exact critical-polynomial description.

What remains is to exclude the origin-associated contribution in (5), or to construct a uniform nonzero contribution there. Neither the group action, the explicit inverse map, nor the Hessian determinant by itself supplies that conclusion. No statement here applies automatically to the restricted Koszul boundary module in the rectangle problem.
