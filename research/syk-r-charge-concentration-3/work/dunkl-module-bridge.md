# A first primitive block obstruction to ordinary Dunkl transport

Date: 2026-10-28. Status: proved below, using the stated Cherednik category theorem; independent review remains pending. The critical projected-power determinant and universal RC remain unresolved.

For every $p\ge3$, the first nontrivial primitive block of the actual projected-power square is nonzero, but it cannot satisfy an ordinary same-parameter Dunkl intertwining equation for any coupling. This excludes a proposed way of reconstructing the whole square from independently horizontal primitive blocks. It does not exclude connections mixing the primitive blocks, a different polynomial lattice, or a separate proof of invariance of the actual source kernel.

## Actual block

Use the notation of [gaudin-mechanism.md](gaudin-mechanism.md):

$$
N=3p-1,\quad T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\quad
P_p=\ker\left(f:(T_N)_p\to(T_N)_{p-1}\right),
$$

$$
h(a)=\pi_p\left(\left(\sum_i a_i z_i\right)^p\right),\qquad
B_h=\star M_h:P_p\longrightarrow(T_N)_{p-1}.
$$

The target has its coefficient-orthogonal decomposition

$$
(T_N)_{p-1}=\bigoplus_{j=0}^{p-1}L^{p-1-j}P_j.
$$

Let $B_j(a)$ be the corresponding component of $B_h$, identified with a map $P_p\to P_j$ by the fixed Lefschetz isomorphism. Every entry of $B_j$ is homogeneous of degree $p$ in the sites, and

$$
B_j(sa)=\rho_j(s)B_j(a)\rho_p(s)^{-1}\qquad(s\in S_N).
\tag{1}
$$

The component $B_0$ is the row given by pairing with $h$. Its ordinary Dunkl equation is the singular-polynomial identity already proved in the companion note. The result here concerns $B_1$.

## The first block is nonzero

Let $N_i=z_if_i$. For a primitive $k\in P_p$ and a linear form $b=\sum_i b_i z_i$, the Boolean Lefschetz identity gives

$$
\star(L^{p-2}k)=(-1)^p(p-2)!Lk.
$$

Since complementation exchanges multiplication by $b$ with $f_b=\sum_i b_if_i$, this implies

$$
\pi_p\star(kL^{p-2}b)
=(-1)^p(p-2)!\pi_p f_bLk.
\tag{2}
$$

Choose the symbolic primitive vector

$$
k=\prod_{r=1}^p(z_{2r-1}-z_{2r}).
$$

It is defined for every $p\ge2$ because $N\ge2p+1$. Let $i$ be a used site and $u$ an unused site, and put $b=z_i-z_u\in P_1$. The commutator $[f_i,L]=1-2N_i$ and orthogonality of $P_p$ to $L(T_N)_{p-1}$ show that

$$
\pi_p(f_i-f_u)Lk=-2\pi_p(N_i-N_u)k.
$$

The squarefree coefficient form has

$$
\langle k,N_i k\rangle=2^{p-1},\qquad N_u k=0.
$$

Therefore (2) yields

$$
\boxed{
[z_{[N]}]k^2L^{p-2}(z_i-z_u)
=(-1)^{p+1}2^p(p-2)!\ne0.}
\tag{3}
$$

The vectors $h(a)$ span $P_p$: the pure powers $(\sum_i a_i z_i)^p$ span $(T_N)_p$, and projection is onto $P_p$. Since the expression in (3) is linear in either copy of $k$, it follows that the same pairing with $h(a)$ in one slot is not identically zero as a polynomial in $a$. Thus

$$
\boxed{B_1(a)\not\equiv0\qquad(p\ge2).}
\tag{4}
$$

This is an all-parameter tensor calculation. It does not assume that the chosen $k$ itself is one member of the projected-power family and does not evaluate physical instance ranks.

## The only possible ordinary coupling

For a representation $U$ of $S_N$, write

$$
G_i^U(a)=\sum_{j\ne i}\frac{\rho_U((ij))}{a_i-a_j},\qquad
Z_U=\sum_{i<j}\rho_U((ij)).
$$

Consider the specific ordinary transport equation

$$
\partial_{a_i}B_j
+\kappa\bigl(G_i^{P_j}B_j-B_jG_i^{P_p}\bigr)=0
\quad\text{for every }i.
\tag{5}
$$

The central element $Z$ acts on $P_j\simeq S^{(N-j,j)}$ by

$$
z_j=\frac{N(N-1)}2-j(N-j+1).
$$

Multiply (5) by $a_i$ and sum. Homogeneity and $\sum_i a_iG_i=Z$ give

$$
\bigl(p+\kappa(z_j-z_p)\bigr)B_j=0.
$$

At $N=3p-1$, $z_j-z_p=(p-j)(2p-j)$. Thus a nonzero block requires

$$
\boxed{\kappa_j=-\frac{p}{(p-j)(2p-j)}.}
\tag{6}
$$

This Euler condition is necessary, not sufficient. For $j=1$ it forces

$$
\kappa_1=-\frac{p}{(p-1)(2p-1)}.
\tag{7}
$$

## Semisimplicity excludes that coupling

Here is the exact standard-module interpretation of (5). Use the convention in which the type-A Dunkl operator on the polynomial standard module $\Delta_\kappa(U)=\mathbb C[a]\otimes U$ is

$$
D_i(F)=\partial_{a_i}F
+\kappa\sum_{j\ne i}\frac{\rho_U((ij))(F(a)-F((ij)a))}{a_i-a_j}.
\tag{8}
$$

By (1), applying (8) to a column $B_j(a)v$ gives exactly the left side of (5). Hence (5) would make these columns singular and would extend to a nonzero homomorphism

$$
\Delta_{\kappa_j}(P_p)\longrightarrow\Delta_{\kappa_j}(P_j)
\tag{9}
$$

whose image of the lowest source space has polynomial degree $p$.

The required external theorem is the double-centralizer theorem of Ginzburg–Guay–Opdam–Rouquier, [Theorem 5.10 in the arXiv version](https://arxiv.org/html/math/0212036v1#S5.Thmtheorem5.10): category $\mathcal O$ is equivalent to modules over the endomorphism algebra of a finite Hecke-algebra module. Consequently a semisimple Hecke algebra makes $\mathcal O$ semisimple. For type A, the Hecke algebra is semisimple when the quantum parameter has order $e>N$: the factors $[1]_q,\ldots,[N]_q$ in the Young symmetrizer denominators are then nonzero. The sign convention replacing $\kappa$ by $-\kappa$ only inverts $q$ and does not change its order.

For (7), the numerator and denominator are coprime because

$$
\gcd(p,(p-1)(2p-1))=1.
$$

Thus the order of the corresponding Hecke parameter is exactly

$$
e=(p-1)(2p-1).
$$

For every $p\ge3$,

$$
e-N=2(p^2-3p+1)>0.
$$

Category $\mathcal O$ at (7) is therefore semisimple; its standard modules are simple, and the distinct standard modules in (9), with $j=1$, have no nonzero homomorphism. This contradicts (4).

**Conclusion.** For every $p\ge3$, the actual nonzero first primitive block $B_1$ satisfies no equation of the form (5), for any constant coupling $\kappa$.

More generally, the same argument excludes (5) for any nonzero block $B_j$ whenever

$$
\frac{(p-j)(2p-j)}{\gcd\bigl(p,(p-j)(2p-j)\bigr)}>3p-1.
\tag{10}
$$

Nonzero $B_j$ is a hypothesis in this general criterion; the all-$p$ proof above supplies it specifically for $j=1$.

## Scope of the obstruction

The scalar coefficients of $h$ do form a singular Specht module at $\kappa=-1/(2p)$. That identifies its generator row $B_0$ with an ordinary standard-module map. It does not identify the full multiplication matrix with a differential in a fixed-parameter Specht-ideal or Cherednik BGG resolution. Already its first nontrivial primitive block cannot be horizontal even at its individually forced coupling.

The obstruction applies to the untwisted same-parameter equation (5). It leaves open a connection coupling distinct target blocks, different source and target parameters, shifts that change the polynomial lattice, and direct Gaudin invariance of the actual kernel. The positive cyclicity and form-factor results in [gaudin-mechanism.md](gaudin-mechanism.md) and [bethe-span-bridge.md](bethe-span-bridge.md) remain unaffected.

No conclusion about $\det M_h$ follows from this method obstruction. The useful continuation is to retain the coupled product-defect term, or to prove an actual invariant-image theorem without assuming the excluded primitivewise transport.
