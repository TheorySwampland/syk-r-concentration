# Primitive transport and the coupled graph quotient

Date: 2026-10-28. Status: superseded duplicate, preserved as working history. The `kernel_gaudin_closure` route owns the canonical proof in [actual kernel Gaudin closure](actual-kernel-gaudin-closure.md), including the adjacent-kernel connection obstruction and the exact eventual-state compatibility test. The duplicated derivation below is not an additional result or a separate certificate. An actual corrected source-image transport for the collision square is not constructed.

The complete third repair and the finite intrinsic three-moment endpoint are frozen in [the coupled-family note](coupled-moment-third-repair.md). This continuation addresses the missing compatibility. Although every primitive lowering power has an exact Gaudin transport, those transports do not preserve their common Jordan filtration with one coupling. In particular the natural transport of the top third-power kernel does not descend through its second-power relation line. This rules out one direct route from intrinsic moment detection to an actual coupled transport, without excluding a corrected connection involving the other source fields.

## Exact power-kernel connection

On $T_N$ let $P_r=\ker f\cap(T_N)_r$, put $F=\sum_iw_if_i$, and write

$$
\mathcal K_k(w)=\ker(F^k:P_r\longrightarrow P_{r-k}).
$$

All site weights are distinct. Let $\sigma_{ab}$ exchange the two Boolean sites and use the permutation normalization

$$
G_a(w)=\sum_{b\ne a}\frac{\sigma_{ab}}{w_a-w_b}.
$$

The exact commutator proved in [the primitive transport theorem](conformal-kernel.md) is

$$
\boxed{[F^k,G_a]|_{P_r}
=-kD_k f_aF^{k-1},\qquad D_k=N-2r+k+1.}
\tag{1}
$$

Adding the usual scalar term $\sum_{b\ne a}(w_a-w_b)^{-1}$ to $G_a$ does not change this identity or any kernel-preservation assertion below. Since $\partial_{w_a}F^k=kf_aF^{k-1}$, a local section $\psi$ of $\mathcal K_k$ satisfies

$$
F^k(\partial_{w_a}-\lambda G_a)\psi
=k(\lambda D_k-1)f_aF^{k-1}\psi.
\tag{2}
$$

Thus $\nabla^{(k)}_a=\partial_{w_a}-G_a/D_k$ preserves $\mathcal K_k$. Conversely, if $\mathcal K_k/\mathcal K_{k-1}\ne0$, preservation by a common scalar coupling $\lambda$ forces $\lambda=1/D_k$. Indeed a nonzero bottom $F^{k-1}\psi$ has positive degree when $k\le r$, and some site deletion of it is nonzero. Equation (2) at that point forces the displayed value. The same argument applies on the constant-rank distinct-weight locus to rational local sections.

Consequently, whenever both successive quotients $\mathcal K_k/\mathcal K_{k-1}$ and $\mathcal K_{k-1}/\mathcal K_{k-2}$ are nonzero, no connection of the form

$$
\partial_{w_a}-\lambda G_a+b_a(w)I
\tag{3}
$$

with one common scalar coupling $\lambda$ preserves both kernels. The two forced values are $1/D_k$ and $1/(D_k-1)$. The scalar one-form $b_a(w)$ has no effect on the condition. This is a uniform obstruction for this specific connection ansatz; it does not exclude a connection with additional field-valued correction terms.

## Exact failure to descend through a lower kernel

For a section $\psi\in\mathcal K_{k-1}$, apply (2) with the $(k-1)$st power and the coupling $1/D_k$. One obtains

$$
\boxed{
F^{k-1}\nabla^{(k)}_a\psi
=-\frac{k-1}{D_k}f_aF^{k-2}\psi.}
\tag{4}
$$

The right side is the precise failure of the natural $\mathcal K_k$ connection to preserve its relation subbundle $\mathcal K_{k-1}$. It is generally nonzero, even though $F^k\nabla^{(k)}_a\psi=0$. Therefore a quotient connection on $\mathcal K_k/\mathcal K_{k-1}$ cannot simply be induced from $\nabla^{(k)}$.

More explicitly, let $z$ be a $\nabla^{(k)}$-horizontal section and put $a=F^{k-1}z$. Equations (1) and $\partial z=G_az/D_k$ give

$$
\boxed{
\left(\partial_{w_a}-\frac{G_a}{D_k}\right)a
=\frac{k-1}{D_k}f_aF^{k-2}z.}
\tag{5}
$$

The right side depends on the next field above the bottom, not just on a. Changing z by a section of $\mathcal K_{k-1}$ changes this expression by the nonzero term in (4), with the opposite sign. Any actual quotient transport must cancel that dependence with other source coordinates or a specified connection correction. A choice of unrelated primitive preimages cannot by itself establish such cancellation.

## Application to the exponential collision graph

Set $N=2q$, $r=q$, and $k=3$. The two relevant kernels satisfy

$$
\dim\mathcal K_2=1,\qquad
\dim\mathcal K_3=2^{q-1},
$$

and their nonzero quotient is the bottom-zero coupled graph parameter module from [the full second-kernel reduction](collision-kernel-closure.md). Its natural identification is

$$
\mathcal K_3/\mathcal K_2
\xrightarrow[\ F^2\ ]{\sim}K^{(3)}_{q-2}.
\tag{6}
$$

The third-power transport has coupling $1/4$; the relation line has coupling $1/3$. On a section $\psi$ of that line, formula (4) becomes

$$
\boxed{F^2\left(\partial_{w_a}-\frac14G_a\right)\psi
=-\frac12f_aF\psi.}
\tag{7}
$$

For the explicit rational line generator $R_q(w)$ from [the conformal-kernel proof](conformal-kernel.md), $FR_q=R_{q-1}\ne0$. Some site deletion $f_aR_{q-1}$ is nonzero. Hence (7) proves that the failure to descend occurs on the actual nonzero relation line for every distinct weight configuration, and not merely on a hypothetical field.

For a horizontal z in the third-power kernel, the bottom transport is

$$
\boxed{
\left(\partial_{w_a}-\frac14G_a\right)(F^2z)
=\frac12f_aFz.}
\tag{8}
$$

This displays the missing neighboring field explicitly. The coefficientwise higher moments $F_3,F_4,F_5$ detect the bottom module by the frozen note, but the direct Gaudin transport does not act on that bottom independently of its representative. The actual source graph includes exactly such neighboring D fields together with C factors and separate middle/highest coordinates. Whether their full coefficient matrix cancels (8) remains the substantive compatibility problem.

## Actual recursion boundary

These equations neither construct an exact collision kernel nor prove its elimination. A possible corrected transport must act on the full coupled source graph and preserve the simultaneous actual image, including every C², CD, D² and higher row. It could absorb (8) by mixing the other source coordinates; the obstruction above does not forbid that.

The diagonal Boolean gauge pursued in the companion normal-termination route is another concrete way to retain these neighboring fields. Its role is to produce an actual generating expression for all of them. To use either construction for closure, one still needs a verified intertwining with the true coefficient maps, or a finite source-image invariance certificate as formulated in [normal recursion termination](normal-recursion-termination.md). No common-kernel, fixed-order, or generic-matrix replacement is used here.
