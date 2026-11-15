# Degree three suppression in the sixth current

Status: the pure third-Gaussian-chaos, Clifford-degree-three part of the sixth-current column has operator-column norm $O(L^{-3/2})$. Consequently its mixed contribution to the Clifford-degree-eight sixth Gaussian chaos is $O(L^{-5/2})$. The accompanying [eight-edge graph estimate](sixth-middle-graph-bound.md) bounds the remaining triple-contraction square by $O(L^{-3})$, so the complete Clifford-degree-eight sixth Gaussian chaos is negligible after multiplication by $L^2$. The derivation awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. Use the conventions of [sixth-current-lower-chaos.md](sixth-current-lower-chaos.md):

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,\quad M=\binom L4,\quad
d_i=\partial_iG,\quad y_i=[G,[G,d_i]],\quad Q_3=-\sum_i y_i^2.
$$

Write $\Pi_k$ for Gaussian chaos projection and $\mathsf P_s$ for Clifford degree projection. Define $y_{3,i}=\mathsf P_3y_i$, $y_{7,i}=\mathsf P_7y_i$, and

$$
u_{3,i}=\Pi_3y_{3,i}.
$$

The linear Gaussian regression is proportional to $d_i$ and has Clifford degree three. Therefore $y_{7,i}$ is pure third Gaussian chaos.

## Support count for the degree-three column

For every fixed finite $p\ge2$,

$$
\boxed{\quad
\|(u_{3,i})_i\|_{L^p(\mathrm{op\ column})}
+\|(u_{3,i})_i\|_{L^p(\mathrm{op\ row})}
=O_p(L^{-3/2}).
\quad}
\tag{1}
$$

Each ordered triple of quartet supports contributing to $y_i$ has coefficient bounded by a constant times $M^{-3/2}$. Its resulting Clifford support is

$$
I_1\mathbin\triangle I_2\mathbin\triangle I_3
\mathbin\triangle\{i\}.
$$

To produce a Clifford support $S$ of size three, the quartet symmetric difference must be $S\mathbin\triangle\{i\}$, of size four when $i\notin S$ and size two when $i\in S$. Since the three quartets have twelve total incidences, their union then has at most eight or seven elements, respectively: every union element outside the symmetric difference occurs at least twice.

The root label $i$ lies in the union, because the initial Clifford derivative vanishes otherwise. Once the three supports are fixed, there are at most twelve root choices. Thus the number of support-and-root configurations is $O(L^8)$.

Gaussian normal ordering does not alter the top-degree coefficients. Orthogonality of cubic Gaussian Wick monomials costs only a bounded factorial for permutations and repeated supports. It follows that

$$
\mathbb E\sum_i\|u_{3,i}\|_{2,\tau}^2
\le C L^8M^{-3}
=O(L^{-4}).
\tag{2}
$$

The deterministic cubic coefficient estimate gives, entry by entry,

$$
\|u_{3,i}\|^2\le CL\|u_{3,i}\|_{2,\tau}^2.
$$

Therefore

$$
\|(u_{3,i})_i\|_{\rm col}^2
\le\sum_i\|u_{3,i}\|^2
\le CL\sum_i\|u_{3,i}\|_{2,\tau}^2.
\tag{3}
$$

The Hilbert-space-valued polynomial $(u_{3,i})_i$ has fixed Gaussian degree three, so fixed-moment Gaussian hypercontractivity upgrades (2) to every fixed $L^p$ norm of its Hilbert–Schmidt column. Combining with (3) proves the column part of (1). Every entry is anti-Hermitian, so the row and column squared norms coincide.

## The mixed contribution is negligible

The existing third-Jacobian estimate, followed by bounded Clifford grade projection, gives

$$
\|(y_{7,i})_i\|_{L^p(\mathrm{op\ column})}
=O_p(L^{-1})
\tag{4}
$$

for every fixed $p$. The same bound holds for its row.

The sixth Gaussian chaos in a product of $y_3$ and $y_7$ only uses $u_3$ from the first factor. Hence the row-column inequality, Hölder's inequality, and bounded fixed-degree Gaussian and Clifford projections yield

$$
\boxed{\quad
\left\|\Pi_6\mathsf P_8
\sum_i\{y_{3,i},y_{7,i}\}\right\|_{L^2(\mathrm{op})}
=O(L^{-5/2}).
\quad}
\tag{5}
$$

The estimate holds on the full spin space and therefore under every disorder-dependent compression. It is stronger than what follows from bounding both current columns by $O(L^{-1})$.

## Remaining degree-eight term

Because $\mathsf P_8(y_3^2)=0$, the only other contribution is

$$
\mathsf P_8Q_3
=-\mathsf P_8\sum_i\{y_{3,i},y_{7,i}\}
-\mathsf P_8\sum_i y_{7,i}^2.
\tag{6}
$$

For a degree-seven odd polynomial $z$, repeated use of the Clifford number-product rule gives

$$
\mathsf P_8(z^2)
=-\frac16\mathsf P_8
\sum_{a,b,c}(\partial_c\partial_b\partial_a z)^2.
\tag{7}
$$

For clarity, the first contraction has factor $(8-14)/[-2]=3$, the second contraction, acting on even degree-six derivatives, has factor $(8-12)/2=-2$, and the third contraction, acting on odd degree-five derivatives, has factor $(8-10)/[-2]=1$. Their product is $-6$, proving (7). Repeated indices vanish automatically.

Thus

$$
\boxed{\quad
\Pi_6\mathsf P_8Q_3
=\frac16\Pi_6\mathsf P_8
\sum_{i,a,b,c}(\partial_c\partial_b\partial_a y_{7,i})^2
+O_{L^2(\mathrm{op})}(L^{-5/2}).
\quad}
\tag{8}
$$

The first term is the specific estimate required by this reduction. The [eight-edge graph proof](sixth-middle-graph-bound.md) now gives it the stronger $O_{L^2(\mathrm{op})}(L^{-3})$ bound. Together with (5), this proves

$$
\boxed{\qquad
\|\Pi_6\mathsf P_8Q_3\|_{L^2(\mathrm{op})}=O(L^{-5/2}).
\qquad}
$$

Fixed-degree exterior differentiation has dimension-free column bounds, but applying them alone would give only the natural $O(L^{-2})$ scale. The graph estimate supplies the additional gain through a sparse Gaussian variance after decoupling.

For completeness, the dimension-free assertion follows from a block-level carré-du-champ identity. If $X$ has parity $p$, then $\partial_a(X^\dagger)=(-1)^{p+1}(\partial_aX)^\dagger$, so the degree product rule gives

$$
\sum_a(\partial_aX)^\dagger\partial_aX
=\frac12\left[(\mathcal NX)^\dagger X
+X^\dagger\mathcal NX-\mathcal N(X^\dagger X)\right].
$$

On any fixed Clifford degree range, $\mathcal N$ has completely bounded norm independent of $L$, by interpolation from the unital completely positive noise maps $T_\rho$. The displayed identity therefore implies $\|(\partial_aX)_a\|_{\rm col}\le C_s\|X\|$ for degree at most $s$. It applies at every auxiliary matrix level and can be iterated, with only fixed-degree constants. It does not assert that every reshuffling of the resulting auxiliary indices preserves the same norm.
