# Whole review of mixed repair

Date: 2026-10-07. Reviewer: Lacia, `/root/mixed_repair_whole_review`. **PASS after one explicit local hypothesis clarification.** Both actual repair statements, the quotient/complement equivalence, and both same-property non-closure theorems are valid at the scope stated below. Neither source proves a complete fusion, an exchange of two different properties, a new RC parameter pair, or full generic RC.

## Source binding

| Complete source | Frozen SHA-256 |
| --- | --- |
| [Mixed fusion vector repair](mixed-fusion-vector-repair.md) | `35eed033c49c8bfb2cd86108cee09b48049e447cc0777c0a3628c6454ca29362` |
| [Mixed cubic repair mechanism](mixed-cubic-repair-mechanism.md) | `3c638aad5abf576b13441e2088d1151c23cf8f8a3190f91f004adc23a2f40320` |

The reviewer read both complete sources, the exploration entry, input guide, and complete fixed [conjecture](../input/conjectures.baseline.tex), and independently reconstructed their proofs. The relevant literal-cycle and recurrence arguments of the [fusion reset](higher-order-fusion-reset.md) were also checked. No contributor role or component review preceded this whole review, and no further reviewer was delegated.

The cubic source initially had hash `961b928556d018920d29b93e4712de98d893eed92151ec0f5db40354161f36be`. Its equation (23), describing the quotient by $x_2$, omits $x_1x_3E_{13}$ and therefore requires $E_{13}=0$. At the reviewer's request the author explicitly imposed this condition for that quotient discussion. The main cubic repair still allows arbitrary $E_{13}$. The final hash above includes this clarification; no other correction was required.

Verification was analytic, with source-hash checks and direct integer arithmetic. No multiplication matrix, numerical rank or parameter scan, certificate replay, input edit, aggregate edit, or commit was performed. Only this report was written by the reviewer; the Markdown style skill was used. Accepted earlier seeds are used at the scope recorded in [result 57](../output/RESULT.md), without reconstructing their certificates. The every-vector quotient structure and related constant-rank framework are not claimed as newly discovered here.

## Actual hyperplane quotient

Use the vector source's notation: $C=D+vT$ is strong on $n=2m+3$ variables, and $W=V/\mathbf Cv$ has dimension $2m+2$. For representatives $a+vb$,

$$
C(a+vb)=Da+v(Ta-Db).
$$

This gives exactly

$$
0\longrightarrow\operatorname{coker}(T:H_D^{p-5}\to H_D^{p-1})
\longrightarrow H_C^p
\longrightarrow\ker(T:H_D^p\to H_D^{p+4})
\longrightarrow0.
$$

The groups are actual cohomology, with both incoming and outgoing $D$ maps. A least occupied degree $r$ of $H_D$ contributes a nonzero cokernel at $r+1$; a greatest occupied degree $s$ contributes a nonzero kernel at $s$. Strongness therefore forces support $[m-1,m+3]$. Vanishing of $H_C^{m-1}$ and $H_C^{m+4}$ makes $T:H_D^{m-1}\to H_D^{m+3}$ an isomorphism. This is valid for every nonzero $v$, including the volume-five case $D=0$ on four variables.

Put $D_j=H_D^{m-1+j}$ for $j=0,1,2$, and use duality for the remaining groups. The four cone sequences are

$$
\begin{aligned}
0&\to vD_0\to A\to D_1\to0,&
0&\to vD_1\to B\to D_2\to0,\\
0&\to vD_2\to B^*\to D_1^*\to0,&
0&\to vD_1^*\to A^*\to D_0^*\to0.
\end{aligned}
$$

All displayed $vD_j$ are injected images. Multiplication by $v$ on $B$ is the projection to $D_2$ followed by its injection into $B^*$, so its kernel is $vD_1=vA$. For $K=\ker(L:B\to A^*)$ and $\ell=L\bmod v$, restriction of $L$ to $vD_1$ is the injected map $v\ell$. Hence

$$
\ker(v|_K)=v\ker(\ell:D_1\to D_1^*).
$$

No bottom injection is needed for this identity. Equal source and target dimensions make vector injectivity equivalent to the first quotient Lefschetz isomorphism.

## Complement equivalence and vector repair

Assume first $L:A\hookrightarrow B^*$. Duality gives $K=(LA)^\perp$ and $\dim K=b-a=d_2-d_0$. The direct complement $B^*=LA\oplus vK$ is equivalent to nondegeneracy of $g_v(u,u')=[uvu']_{\mathrm{top}}$ on $K$. This forces the preceding vector injection, hence $\ell:D_1\simeq D_1^*$.

Under that isomorphism, projection identifies $K$ with $\ker(\ell:D_2\to D_0^*)$: the necessary quotient equation is $\ell\beta=0$, and the remaining $vD_1^*$ component can be cancelled uniquely through $vD_1$. The pairing $g_v$ becomes the perfect middle pairing on $D_2$, restricted to this kernel. Its orthogonal complement is $\ell D_0$. Bottom injectivity makes $\ell:D_0\to D_2$ injective, so nondegeneracy on $\ell D_0$ is exactly the isomorphism $\ell^2:D_0\simeq D_0^*$. A subspace and its orthogonal complement in a nondegenerate symmetric or alternating space are nondegenerate simultaneously.

Conversely, these two quotient isomorphisms imply bottom injectivity: $La=0$ first forces the image of $a$ in $D_1$ to vanish, then $a=v\alpha$ and $\ell^2\alpha=0$ force $a=0$. This proves the entire equivalence, without ambient symplectic Lefschetz or an arbitrary complement assumption. The component of $L$ containing $v$ does not affect it.

For the actual volume-five seed $C=v\omega^2/2$, $L=\omega$, the quotient maps are $\omega:\Lambda^1W\simeq\Lambda^3W$ and $\omega^2:\Lambda^0W\simeq\Lambda^4W$. Direct decomposition gives

$$
K=P^2W,\qquad LA=\omega W\oplus\mathbf C(v\omega),\qquad
\Lambda^3V=LA\oplus vP^2W,
$$

with dimensions $5,5,10$ for $K,LA,\Lambda^3V$.

For two inputs with this complement, the cubics $E_{23}=v_1L_2$ and $E_{12}=L_1v_2$ send $U=K_1\otimes A_2$ and $V'=A_1\otimes K_2$ injectively into

$$
(v_1K_1)\otimes(L_2A_2),\qquad
(L_1A_1)\otimes(v_2K_2).
$$

These are different direct summands. The middle component of the primary image is exactly $(L_1A_1)\otimes(L_2A_2)$, while the other two primary components have levels $(1,3)$ and $(3,1)$. Consequently the repair sum remains injective in the actual $\operatorname{coker}T$. This argument needs no invertible $\Gamma$. Two volume-five triples supply actual simultaneous input data and repair this entire specified sector; they do not supply a compatible $\Omega$ or a strong fused output.

At dimensions 21 and 25 the vector kernel is necessarily nonzero, as checked below. For two such inputs, it gives residual kernels of dimensions at least $a_2$ and $a_1$. A residual that is zero in old cohomology can be cancelled by an actual top-auxiliary primitive. The independent $x_1$ and $x_3$ leading classes cannot be boundaries, since the transferred incoming degree is below the old tensor bottom. Thus the stated $a_1+a_2$ endpoint lower bound for this prescribed repair is valid, even with arbitrary $E_{13}$ and $Q$.

## Index and parity

The five-degree even quotient profile is forced by $(1+t)^{n-1}$ modulo $1+t^5$. Shifting its bottom by one when $n$ increases by two gives

$$
(d_0',d_1',d_2')=(d_0+d_1,\ d_0+2d_1+d_2,\ 2d_1+2d_2),
\qquad(d_0,d_1,d_2)_{n=5}=(1,4,6).
$$

Modulo two, $d_2=0$ and $(d_0,d_1)$ follows $(1,0),(1,1),(0,1)$ as $n-1=4,6,8\pmod6$. Therefore $d_1$ is even exactly at $n-1\equiv4\pmod6$, and $d_0$ is even exactly at $n-1\equiv2\pmod6$. Direct binomial evaluation reproduces $d_1(20)=124375$, $d_1(24)=1628125$, and $(d_0(16),d_1(16))=(3625,9500)$. The outgoing rank contributions are included.

For odd $m$, the quotient quadratic pairing on $D_1$ is alternating, so vector injectivity requires even $d_1$ and hence $n\equiv5\pmod{12}$. For even $m$, the cone quartic pairing on $D_0$ is alternating. Its required isomorphism forces even $d_0$, so strongness itself requires $n\equiv3\pmod{12}$. Thus the vector property requires $n\equiv3$ or $5\pmod{12}$, and dimensions 21 and 25 fail it for every actual quadratic and nonzero vector.

The identities $a=d_0+d_1$, $b=d_1+d_2$ also reproduce $(a',b')=(2a+b,a+3b)$, beginning at $(5,10)$. Its parity orbit is $(1,0),(0,1),(1,1)$, so $a$ is even exactly when $n\equiv1\pmod6$. For an actual cubic $S$, the pairing $[uSv]_{\mathrm{top}}$ on the bottom obeys $\beta_S(v,u)=(-1)^m\beta_S(u,v)$. If $m$ is odd, cubic invertibility therefore requires $n\equiv1\pmod{12}$; if $m$ is even, the preceding strongness restriction gives $n\equiv3\pmod{12}$.

The two same-property exclusions follow without assumptions on the fusion coefficients:

| Input property | Necessary input residues modulo 12 | Possible residues after two inputs and three new variables |
| --- | --- | --- |
| Strongness and vector injection, hence also the complement property | $3,5$ | $9,11,1$ |
| Strongness and cubic bottom-to-top isomorphism | $1,3$ | $5,7,9$ |

Each output set is disjoint from its input set. These are necessary congruences, not existence claims. All exterior algebra remains over characteristic zero; only integer index values were reduced modulo two.

## Cubic repair in the actual cokernel

Now use the cubic source's notation $(B_i,J_i,D_i,T_i)$ for the four cohomology levels, $l_i:B_i\hookrightarrow D_i$, $r_i:J_i\twoheadrightarrow T_i$, and $K_i=\ker r_i$. The physical primaries are $A_1=\Omega L_2$, $A_2=L_1L_2$, and $A_3=\Omega L_1$. Assume the actual isomorphism $\Gamma=(\Omega L_1L_2)_*:B_1\otimes B_2\simeq T_1\otimes T_2$.

The three primary images occupy the three separate target levels $(1,3),(2,2),(3,1)$. Since $(r_1\otimes1)A_1=\Gamma$, the first target splits as $A_1B\oplus(K_1\otimes T_2)$, with projection $1-A_1\Gamma^{-1}(r_1\otimes1)$. The third target has the corresponding projection $1-A_3\Gamma^{-1}(1\otimes r_2)$. The middle image is $l_1B_1\otimes l_2B_2$. This reconstructs the actual splitting

$$
\operatorname{coker}T\simeq
(K_1\otimes T_2)\oplus
\frac{D_1\otimes D_2}{l_1B_1\otimes l_2B_2}\oplus
(T_1\otimes K_2),
$$

with the three dimensions stated in the source. No complement was freely prescribed.

For $u\in U=K_1\otimes B_2$, choose $d_0u=0$, $d_0\beta=L_1u$. With $Y=x_2L_2+x_3\Omega$, oddness gives $Y^2=0$, and

$$
(d_0+L_1Y)(u+Y\beta)=-Yd_0\beta+L_1Yu=0.
$$

Thus $x_1(u+Y\beta)$ is the literal cycle before adding the cubics; the companion construction lies in $(x_3)$. Adding $E_{23}=S_2$, $E_{12}=S_1$ changes their residuals only by $\pm x_1x_2x_3S_2u$ and $\pm x_1x_2x_3S_1v$. Repeated auxiliary variables kill all actions of $E_{13}$, $Q$, and the cubic action on the corrections.

If the actual $s_i:B_i\simeq T_i$ are isomorphisms, the projected residual is

$$
(u,v)\longmapsto((1\otimes s_2)u,\ 0,\ \pm(s_1\otimes1)v).
$$

It identifies $U\oplus V$ with both outer summands of the displayed cokernel. Its cokernel is exactly the middle quotient. The compatibility $\Gamma$ and the cubic isomorphisms are hypotheses on common actual coefficients; their simultaneous availability is not inferred merely from matrix dimensions or from the accepted separate seeds.

## Complete lift and remaining condition

For an old contraction with $d_0h+hd_0=1-ip$, auxiliary degree gives the finite transferred differential

$$
\begin{aligned}
\mathcal D_1&=p\delta_1i,\\
\mathcal D_2&=p\delta_2i-p\delta_1h\delta_1i,\\
\mathcal D_3&=p\delta_3i-p\delta_1h\delta_2i-p\delta_2h\delta_1i
+p\delta_1h\delta_1h\delta_1i.
\end{aligned}
$$

At total endpoint degree $M+2$, a class leading in auxiliary degree one can add only an auxiliary-degree-two cohomology correction: auxiliary degree three would require old degree $M-1$, below the tensor bottom. The change in its final residual is exactly $\operatorname{im}T$. The literal cycle makes the old secondary residual zero modulo that image on $U\oplus V$, so the new injective projected residual excludes every nonzero such leading cycle. This accounts for all lifts of the specified sector, including actual old boundaries. There is no transferred incoming source in degree $M-3$.

It does not account for every endpoint source. Reconstructing the primary equations on $X=J_1\otimes B_2$ and $Y=B_1\otimes J_2$ gives exactly

$$
Gu_1=0,\quad Hv_3=0,\quad Pu_2=Hv_1,\quad Rv_1=0,
\quad Pu_3=0,\quad Gu_3=Rv_2.
$$

Here $\ker G=K_1\otimes B_2$ and $\ker H=B_1\otimes K_2$. Actual invertibility of the square maps $P,R$ would remove the additional solutions, but it does not follow from $\Gamma$. With $E_{13}=0$, the direct cubic term on the extra groups is zero on old cohomology, since $S_2Y=0$, $S_1X=0$, and the $x_2$ components meet no opposite cubic. Their quartic secondary operation need not vanish. Sources with auxiliary degree zero also retain the full $\mathcal D_2$ and $\mathcal D_3$, including $Q$ and cubic-dependent homotopies. Thus no missing condition has been replaced by a hypothetical arbitrary invertible matrix.

## Contraction and exchange boundary

The identities $\{d_C,\iota_a\}=M_{\iota_aC}$ and

$$
[d_C,\iota_b\iota_a]
=M_{\iota_bC}\iota_a-M_{\iota_aC}\iota_b-M_{\iota_b\iota_aC}
$$

follow from the graded Leibniz rule. The contracted inputs need not be cycles, so these identities neither annihilate the induced cubic map nor make it injective. Double contractions of $C_1+C_2$ have only pure-block terms. The fully correlated two-variable derivative extension is the exterior coordinate shear, so its cancellation involves its derivative primaries and secondary operation; it does not cancel an independently chosen cubic repair.

For the explicitly restricted subcase $E_{13}=0$, quotienting by $x_2$ gives the source's equation (23) on $2M+8$ variables. Under $\Gamma,P,R$ invertible, its primary maps remove degree $M$ and both parts of degree $M+1$: $P,R$ act on old level one with auxiliary degree zero, and $A_1,A_3$ inject the two old-bottom auxiliary-degree-one components into distinct bidegrees. Lower degrees have no old cohomology. Duality then gives support $[M+2,M+6]$.

The bottom classes leading in $x_1X$ and $x_3Y$ have representatives in the corresponding auxiliary ideals. Their cross pairing under $(\Omega+\lambda x_1x_3)^2$ is therefore the literal $\Omega^2$ pairing; the $\lambda$ term and products with auxiliary-degree-two corrections vanish in this cross block. This does not compute the whole quadratic-square map. A leading old-exact product can still induce a secondary operation, and auxiliary-degree-zero bottom classes can supply additional couplings. The source correctly draws neither injectivity nor noninjectivity of the full map from this partial block.

The sequence $5\to13\to29\to61$ is compatible with alternating the necessary vector and cubic residue classes. The volume-five vector data and accepted thirteen-variable cubic data are actual individual examples. No compatible mixed coefficient $\Omega$, either direction of property exchange, complete endpoint exactness, or unbounded iteration is proved here.

Finally, every endpoint discussed is $p=(N-5)/2$ or its dual in the allowed zero-index residue. A surviving endpoint obstructs strongness, not the fixed nonzero-index RC assertion or the closed GCW window. The accepted contribution is the exact sector repair together with the two universal exclusions of preserving the same stronger input property; full generic RC remains unresolved.
