# Shared color cancellation in the secondary matching cone

Date: 2026-10-25. Author: Lacia.

## Status

This note proves two actual cancellations in the [distinguished cone](secondary-even-polarization-width.md#distinguished-deletion-and-fixed-link). In its middle mixed chain space, every chain using one color in all coefficient edges and in the exterior factor is a boundary. Consequently the transposed ordinary matching representation of $\mathcal Q_{a,b}$ has first row at most $a+b$, one below the chain-level maximum. In the ordinary matching link, every cycle whose coefficient factor lies entirely in the Cartan summand is also a boundary, uniformly in that coefficient degree. The proofs give explicit primitives; the Cartan statement includes an equivariant projection argument establishing the required span.

These are partial cancellation theorems. They do not show that projecting an arbitrary cycle to its Cartan coefficient factor again gives a cycle, prove that the leading $H$ Hilbert coefficient vanishes, or establish secondary minimality. The unit entry was reread in full; no finite exterior instance, enumeration, or numerical rank calculation is used.

## Ordinary coefficient complex

Let $W$ be an $n$-dimensional complex vector space, let $q$ be odd, and put $V=\Lambda^qW$. On

$$
\operatorname{Sym}^bV\otimes\Lambda^rW
$$

use the actual coefficient-polarization differential

$$
\partial_\eta(v_1\cdots v_b\otimes\alpha)
=\sum_{j=1}^b v_1\cdots\widehat{v_j}\cdots v_b\otimes(v_j\wedge\alpha).
\tag{1}
$$

It decreases the coefficient degree by one and increases the exterior degree by $q$. The odd parity of $q$ gives $\partial_\eta^2=0$. Write

$$
\mathsf H_{b,r}
=\frac{\ker[\partial_\eta:\operatorname{Sym}^bV\otimes\Lambda^rW\longrightarrow\operatorname{Sym}^{b-1}V\otimes\Lambda^{r+q}W]}
{\operatorname{im}[\partial_\eta:\operatorname{Sym}^{b+1}V\otimes\Lambda^{r-q}W\longrightarrow\operatorname{Sym}^bV\otimes\Lambda^rW]}.
\tag{2}
$$

Let

$$
\mathsf C_b=\mathbb S_{(b^q)}W\subseteq\operatorname{Sym}^bV
\qquad(b\ge1),\qquad \mathsf C_0=\mathbb C
\tag{3}
$$

be the Cartan summand. It is spanned by $v^b$ with $v\in\Lambda^qW$ decomposable. Polarization carries $\mathsf C_b$ into $\mathsf C_{b-1}\otimes V$, since it carries $v^b$ to $b v^{b-1}\otimes v$. Thus (1) restricts to

$$
\partial_\eta:\mathsf C_b\otimes\Lambda^rW
\longrightarrow\mathsf C_{b-1}\otimes\Lambda^{r+q}W.
\tag{4}
$$

## Cancellation theorem

**Theorem.** For $b\ge0$ and $r\ge q+1$, the exact intersection statement

$$
\boxed{
\ker\partial_\eta\;\cap\;(\mathsf C_b\otimes\Lambda^rW)
\ \subseteq\
\partial_\eta\bigl(\operatorname{Sym}^{b+1}V\otimes\Lambda^{r-q}W\bigr)
}
\tag{5}
$$

holds. For $b\ge1$, the primitives can be chosen in the smaller coefficient subspace

$$
(\mathsf C_b\cdot V)\otimes\Lambda^{r-q}W
\subseteq\operatorname{Sym}^{b+1}V\otimes\Lambda^{r-q}W.
\tag{6}
$$

Consequently the natural map from the kernel in (4) to $\mathsf H_{b,r}$ is zero. Tensoring every space and map with any vector space preserves (5), including a fixed symmetric power of the even coefficient space.

For $b=0$, every exterior monomial of degree $r\ge q$ is a product of a $q$-form and an $(r-q)$-form, so the incoming map in (2) is surjective. It remains to prove the assertion for $b\ge1$.

## Explicit primitive

First take a decomposable $v$ and an exterior form $\alpha$ with $v\wedge\alpha=0$. After a change of basis, take $v=e_Q$ for a $q$-set $Q$. The kernel of $v\wedge-$ on $\Lambda^rW$ is spanned by the monomials $e_R$ with $Q\cap R\ne\varnothing$.

Fix such an $R$ and choose $j\in Q\cap R$. Since $r\ge q+1$, choose a $q$-subset $I\subseteq R\setminus\{j\}$. With exterior signs absorbed into $\beta$, put

$$
u=e_I,\qquad \beta=\pm e_{R\setminus I},\qquad u\wedge\beta=e_R.
$$

The form $\beta$ contains $e_j$, so $v\wedge\beta=0$. Formula (1) now gives the literal identity

$$
\boxed{
\partial_\eta(v^b u\otimes\beta)
=v^b\otimes e_R
+b v^{b-1}u\otimes(v\wedge\beta)
=v^b\otimes e_R.
}
\tag{7}
$$

Thus every tensor $v^b\otimes\alpha$ with $v$ decomposable and $v\wedge\alpha=0$ is a boundary of the form (6). The remaining point is that these coherent cycles span the entire kernel in (4).

## Pieri span

By the exterior Pieri rule, the domain in (4) is multiplicity free, with its nonzero constituents indexed by

$$
\lambda_i=((b+1)^i,b^{q-i},1^{r-i}),
\qquad
0\le i\le\min(q,r),\qquad q+r-i\le n.
\tag{8}
$$

When $b=1$, the adjacent rows of length one in this notation merge in the usual way. For $i\ge1$, the first row of $\lambda_i$ has length $b+1$. Every partition in the target of (4) has first row at most $b$: it is obtained from $((b-1)^q)$ by a vertical strip, with the $b=1$ target simply $\Lambda^{r+q}W$. Therefore (4) is zero on every constituent with $i\ge1$.

If $\lambda_0$ is nonzero, choose disjoint decomposable $v\in\Lambda^qW$ and $\alpha\in\Lambda^rW$. Then

$$
\partial_\eta(v^b\otimes\alpha)
=b v^{b-1}\otimes(v\wedge\alpha)\ne0.
$$

Thus (4) is nonzero on its only possible nonzero constituent $\lambda_0$ and hence injective on that irreducible summand. If $q+r>n$, $\lambda_0$ is absent and the whole map is zero. In either case,

$$
\ker(4)=\bigoplus_{\substack{i\ge1\\\lambda_i\text{ nonzero}}}\mathbb S_{\lambda_i}W.
\tag{9}
$$

To show that the coherent cycles detect every summand in (9), set

$$
v_0=e_1\wedge\cdots\wedge e_q,
\qquad
\alpha_i=(e_1\wedge\cdots\wedge e_i)
\wedge(e_{q+1}\wedge\cdots\wedge e_{q+r-i}),
\qquad
\tau_i=v_0^b\otimes\alpha_i.
\tag{10}
$$

The tensor $\tau_i$ is a coherent cycle when $i\ge1$. It is generally not a highest-weight vector. The following explicit projection proves that its $\lambda_i$ component is nonzero.

Polarize its first factor, apply exterior coproduct to its second factor, and then wedge the indicated factors:

$$
\begin{aligned}
\mathsf C_b\otimes\Lambda^rW
&\longrightarrow
\mathsf C_{b-1}\otimes\Lambda^qW\otimes
\Lambda^{r-i}W\otimes\Lambda^iW\\
&\longrightarrow
\mathsf C_{b-1}\otimes\Lambda^{q+r-i}W\otimes\Lambda^iW.
\end{aligned}
\tag{11}
$$

The target has Cartan constituent $\mathbb S_{\lambda_i}W$. Compose (11) with projection onto it. In evaluating (11) on $\tau_i$, every coproduct term vanishes after wedging with $v_0$, except the term placing all $i$ indices $1,\ldots,i$ in the last factor. The surviving tensor is

$$
\pm b\,v_0^{b-1}\otimes
(e_1\wedge\cdots\wedge e_{q+r-i})\otimes
(e_1\wedge\cdots\wedge e_i).
\tag{12}
$$

The three factors in (12) are nested highest-weight vectors. Their tensor is the nonzero highest vector of the target Cartan constituent. Its projection is therefore nonzero. Equivariance and the multiplicity-free decomposition (8) show that $\tau_i$ has a nonzero projection to $\mathbb S_{\lambda_i}W$.

The span of all coherent cycles is a $\operatorname{GL}(W)$-submodule. It lies in (9) and has a nonzero projection to every irreducible summand there; multiplicity freeness therefore makes it equal to the entire kernel. Equation (7) fills every generator of that span and proves (5). $\square$

## Secondary application

Return to

$$
q\ge7\text{ odd},\qquad N=3q-3,\qquad k=q-5,\qquad U=\Lambda^kW.
$$

In the exact [ordinary-link cokernel](secondary-even-polarization-width.md#distinguished-deletion-and-fixed-link),

$$
\mathcal Q_{a,b}^*\otimes\det W
\cong\operatorname{coker}\left[
\operatorname{Sym}^{a+1}U\otimes X_b
\xrightarrow{d_H}
\operatorname{Sym}^{a}U\otimes Y_b
\right],
\tag{13}
$$

the target link is exactly

$$
Y_b=\mathsf H_{b,\,2q-4}.
\tag{14}
$$

Its residual exterior degree satisfies $2q-4\ge q+1$. Thus, for every $a,b\ge0$,

$$
\boxed{
\operatorname{Sym}^{a}U\otimes
\left[\ker\partial_\eta\cap
(\mathsf C_b\otimes\Lambda^{2q-4}W)\right]
\longrightarrow
\operatorname{Sym}^{a}U\otimes Y_b
\quad\text{is the zero map}.
}
\tag{15}
$$

These ordinary-link cycles therefore contribute zero to the actual mixed cokernel (13). The primitive (7) is independent of the $H$ factors, so the cancellation uses the shared ordinary differential with its actual derivative multiplicities. It makes no replacement by independent matrices.

In the colored matching description, (7) adds one ordinary $q$-edge inside the unmatched set while leaving a vertex shared with the repeated ordinary edge outside that new edge. Deleting the new edge gives the desired chain; deleting a repeated ordinary edge gives zero because its restored exterior colors repeat that retained vertex. This supplies the concrete cancellation underlying (15).

## Shared color in the mixed complex

There is a stronger direct cancellation in the actual mixed complex, without restriction to a coefficient Cartan summand. Put $m=a+b$. After the distinguished sign projection and ordinary sign twist, the middle chain term representing $\mathcal Q_{a,b}^*\otimes\det W$ is

$$
\begin{aligned}
\mathsf M_{a,b}={}&
\operatorname{Sym}^{a}U\otimes\operatorname{Sym}^{b}V\otimes\Lambda^{2q-4}W\\
&\oplus
\operatorname{Sym}^{a+1}U\otimes\operatorname{Sym}^{b-1}V\otimes\Lambda^{2q+1}W.
\end{aligned}
\tag{16}
$$

Negative coefficient degrees give zero summands. Each summand has exactly $m$ coefficient edges. Fix a coordinate color $x=e_1$. Every individual coefficient edge contains $x$ at most once, as does the exterior factor. Hence every weight of (16) has $x$-multiplicity at most $m+1$.

**Mixed cancellation theorem.** The entire $x$-weight-$m+1$ subspace of (16) consists of boundaries. Therefore every Schur constituent $\mathbb S_\sigma W$ of the actual mixed homology satisfies

$$
\boxed{
\sigma_1\le a+b.
}
\tag{17}
$$

Equivalently, in the ordinary matching partition convention, every surviving constituent has at most $a+b$ rows, in addition to the already imposed width bound $\lambda_1\le N$.

**Proof.** A basis monomial of $x$-weight $m+1$ has the form $P\otimes e_R$, where every $H$ or $\eta$ coefficient edge in $P$ contains $x$, and $x\in R$. The two possible sizes of $R$ are $2q-4$ and $2q+1$, both at least $q+1$. Choose a $q$-set $I\subseteq R\setminus\{x\}$, put $u=e_I$, and choose $\beta$ with $u\wedge\beta=e_R$. Then $\beta$ still contains $x$.

Add the new ordinary coefficient edge $u$, leaving all distinguished edges unchanged. The incoming chain $Pu\otimes\beta$ lies respectively in

$$
\begin{aligned}
&\operatorname{Sym}^{a}U\otimes\operatorname{Sym}^{b+1}V\otimes\Lambda^{q-4}W,\\
&\operatorname{Sym}^{a+1}U\otimes\operatorname{Sym}^{b}V\otimes\Lambda^{q+1}W.
\end{aligned}
\tag{18}
$$

Deleting an old ordinary edge gives zero because both that edge and $\beta$ contain $x$. Every permitted deletion of an old distinguished edge also gives zero, since its ordinary $k$-block and $\beta$ contain $x$. Deleting the new edge gives $P\otimes e_R$, up to the fixed stage sign, which can be absorbed into the primitive. Its coefficient is exactly one: the new edge avoids $x$ and is therefore different from every old ordinary edge. Thus, for the full actual differential,

$$
\boxed{
\partial_C(\pm Pu\otimes\beta)=P\otimes e_R.
}
\tag{19}
$$

This proves the assertion on the entire maximal color-weight space. Every constituent of (16) has first row at most $m+1$. If a constituent of the homology had first row $m+1$, its highest-weight vector would belong to the maximal $e_1$-weight space just proved to consist of boundaries. This is impossible. Equivariance therefore gives (17). $\square$

The same proof with only ordinary coefficient edges gives the useful link bound

$$
\boxed{
\mathsf H_{b,r}\text{ has no constituent with first row }b+1
\quad(r\ge q+1).
}
\tag{20}
$$

In particular every constituent $\mathbb S_\mu W$ of $Y_b$ has $\mu_1\le b$. This ordinary statement also excludes all total representations of the Cartan cycle kernel (9), independently of how many copies of those representations appear in the full coefficient space. The explicit Cartan proof above additionally identifies its coherent spanning cycles and their primitives inside (6).

## Scope

The Cartan result concerns the intersection of the full cycle kernel with a specified coefficient summand. The coefficient projection of a general cycle need not itself be a cycle, so (15) does not permit deleting that coefficient summand from the full complex. The shared color statement is stronger at the level of total representations: (17) and (20) exclude all copies with the stated maximal first row.

Neither cancellation directly applies to the isolated low endpoint of even polarization, whose residual exterior degree is $q-4$. The Cartan theorem applies to the ordinary-link target (14); the mixed theorem applies directly to (16), retaining both endpoint-compatible layers. Persistent Cartan products $\mathbb S_{\mu+(a^k)}W$ in $\operatorname{Sym}^aU\otimes Y_b$ can still arise with $\mu_1\le b$. Their height remains bounded and their first row obeys (17), so they are not excluded by this argument. Their further cancellation, and the leading $H$ Hilbert coefficient, remain unresolved.
