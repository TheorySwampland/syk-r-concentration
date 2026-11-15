# Removing every depth-zero boundary from the physical raw kernel

Date: 2026-11-15. Status: the common-open physical assembly and revised weighted index set below have complete derivations, pending independent review. They use the new [all-label depth-zero injection](depth-zero-all-label-injection.md). The remaining raw kernel, eta incidence, and universal RC proposition are unresolved.

The [entry](../ENTRY.md) was read in full. The accepted [body decomposition](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md), [ideal-cube theorem](raw-third-ideal-layer.md), and [weighted budget](compound-budget.md) retain the actual physical source and all multiplicities. No finite parameter rank is computed.

## The full depth-zero isotypic component

Write $q=2h+1\ge9$ and let the actual raw second compound be

$$
K_\Omega:\Lambda^2U\otimes\Lambda^{q-1}Z
\longrightarrow\Lambda^2U^*\otimes\Lambda^{q+3}Z,
\qquad Z=E_{2h+2}\otimes H_2.
$$

The body component with physical symplectic type

$$
W_{a,c}=V_{\operatorname{Sp}_{2h+2}}(2^a,1^{2c})
$$

has actual relative module $M_{s,2c}$ with

$$
s=h+1-a-2c,\qquad d=s+c-1=h-a-c.
\tag{1}
$$

Therefore depth zero is the complete boundary

$$
\boxed{s=0\quad\Longleftrightarrow\quad a+2c=h+1.}
\tag{2}
$$

Its critical source is present only for $c\ge1$. The $c=1$ channel is the previously accepted $M_{0,2}$ injection. For every $c\ge2$ with $2c\le h+1$, the new all-label theorem applies because this is exactly $h\ge2c-1$. Tensoring its complete critical source and target with $W_{h+1-2c,c}$ gives injection on the entire physical isotypic component.

At fixed $h$, these are finitely many nonempty opens in the same irreducible actual-net coefficient space. Intersect them with the open of the ideal-cube theorem and with the accepted raw-kernel decomposition open. The resulting common open is nonempty. The raw map preserves the full symplectic isotypic decomposition, so no source mixing distinct components can evade their separate injections.

Consequently every raw source has zero projection to the complete $s=0$ boundary. Equivalently, every symplectic partition that occurs in a generic nonzero raw source has length at most $h$, rather than the ambient maximal length $h+1$. The zero-source possibility $c=0,s=0$ has $d=-1$ and contributes nothing.

## Revised exact budget

The ideal-cube theorem already removes $d=0,1,2$, which is the condition $a+c>h-3$. The new theorem independently removes $s=0$. Thus the exact remaining index set is

$$
\boxed{\mathscr J_h=
\{(a,c):a,c\ge0,\quad a+2c\le h,\quad a+c\le h-3\}.}
\tag{3}
$$

With the same actual Cartan nullities $\kappa_{a,c}(\Omega)$ as in the weighted identity, the entire raw kernel now satisfies

$$
\boxed{
\dim X_\Omega=q+
\sum_{(a,c)\in\mathscr J_h}
\dim W_{a,c}\,\kappa_{a,c}(\Omega).
}
\tag{4}
$$

The canonical incoming Pfaffian term $q$ is unchanged, and $(a,c)=(0,0)$ still accounts for any additional invariant nullity. The same sufficient eta threshold remains

$$
E_q=\binom{q+4}{4}+2\binom{q+3}{4}+\binom{q+2}{4}.
\tag{5}
$$

No upper bound meeting (5) is inferred from (4).

The boundary removal works at arbitrarily large relative source degree: on $s=0$, one has $d=c-1$. It therefore closes an unbounded family as $q$ grows, rather than one more fixed layer. In the next $d=3$ layer, $M_{0,8}$ is now closed whenever physically present. Its four other possible modules $M_{4,0}$, $M_{3,2}$, $M_{2,4}$, and $M_{1,6}$ remain.

## The primitive symplectic family remains distinct

Depth zero $s=0$ must not be identified with primitive symplectic type $a=0$. In the latter family,

$$
s=h+1-2c,\qquad
\dim W_{0,c}=\binom{2h+2}{2c}-\binom{2h+2}{2c-2}.
$$

After (3), the remaining primitive labels satisfy $c\le\lfloor h/2\rfloor$, together with the already imposed relative-degree cutoff. When $h$ is odd, the new theorem removes the previous outermost primitive label $c=(h+1)/2$; it does not remove all the other primitive types. Their dimensions can still grow exponentially when $c$ grows with $h$.

Likewise the body ideal-cube containment remains valid, but its exponent has not increased: positive-depth modules at $d=3$ remain in the index set. The sharpened statement is the intersection of that ideal-cube restriction with the symplectic length restriction (2)–(3).

The next complete raw-kernel target must address positive depth $s\ge1$ throughout the remaining two-parameter range, or establish an adequate actual eta image bound without resolving every weighted nullity. Even complete raw second-compound control would still leave its incoming images, subsequent corrected transfer, and the all-dimension objective.
