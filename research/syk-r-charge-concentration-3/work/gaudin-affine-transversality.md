# The required affine dressing and its exact bounded vertex formula

Date: 2026-10-28. Status: the translation comparison and weighted vertex identity below are proved; independent review pending. They retain the actual coefficient at $\tau=p+1$. No full transversality theorem is claimed.

The corrected affine operator remains the one in [gaudin-current-operator.md](gaudin-current-operator.md), with every source string retained as in [gaudin-current-identification.md](gaudin-current-identification.md). The present continuation tests a concrete normalized translation candidate and records the exact dressing visible in the actual dual map. The dressing acts in every total degree of its bounded test domain; extending it to the full screening kernel is still necessary.

## A bare projected translation is not the actual map

Let $n=p-1$, $D_s=2p(p-1)$, and $D_t=D_s+p$. Embed the local Weyl module into its level-one affine module, and let $T_{-\alpha}$ be the Frenkel–Kac translation that changes finite charge $p+1$ to $p-1$. It preserves the nonzero Heisenberg modes. The normalization of the stable CPL vectors follows from [Raghavan–Ravinder–Viswanath, Theorem 10 and Proposition 13](https://arxiv.org/pdf/1407.0789).

Consider the normalized top and first-deficit vectors

$$
v_0=\frac{E_{2p}^{p-1}}{(p-1)!}\Omega,
\qquad
v_1=\frac{E_{2p}^{p-2}E_{2p-1}}{(p-2)!}\Omega,
$$

$$
w_0=\frac{E_{2p-1}^{p}}{p!}\Omega,
\qquad
w_1=\frac{E_{2p-1}^{p-1}E_{2p-2}}{(p-1)!}\Omega.
\tag{1}
$$

Charge-dependent CPL signs may be inserted simultaneously in each pair. In the corresponding stable Fock normalization, $v_1=-H_{-1}v_0$ and $w_1=-H_{-1}w_0$. Both target degrees $D_t$ and $D_t-1$ are strictly above the maximum degree $D_s$ of $\mathcal H_{p-1}$. Hence $F_0$ kills these target spaces and $\pi_p$ acts as the identity on them.

The accepted exact top actions, from [gaudin-hook-boundary.md](gaudin-hook-boundary.md) and [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md), are

$$
\overline A_h(E_{2p}^{p-1})
=a_0E_{2p-1}^{p},
\qquad a_0=(-1)^p\frac{p!}{2p-1},
$$

$$
\overline A_h(E_{2p}^{p-2}E_{2p-1})
=a_1E_{2p-1}^{p-1}E_{2p-2},
\qquad
\frac{a_1}{a_0}=\frac{p^2}{(p-1)^2}.
$$

In the normalized vectors (1), their scalar ratio is therefore

$$
\boxed{
\frac{\text{scalar on }v_1\to w_1}
{\text{scalar on }v_0\to w_0}
=\frac{(p-1)a_1}{pa_0}
=\frac p{p-1}.
}
\tag{2}
$$

By contrast, a constant multiple of $\pi_pT_{-\alpha}$ has ratio one: translation commutes with $H_{-1}$ and the final projector is the identity in both target spaces. Thus the full corrected operator is not merely a scalar multiple of projected affine translation. This is a uniform comparison of the actual family for every $p\ge2$, not a finite-instance rank computation.

The comparison does not reject a translation with a nontrivial Heisenberg dressing. It identifies a correction that such a full operator identity must include.

## The exact dual domain

Write $\mathcal G_k=H^*(\operatorname{Gr}(k,N),\mathbb C)$ in complex codimension grading, with selected-root conventions as in the accepted Grassmannian realization. The full Poincaré-dual test space is

$$
\mathcal K_d
=\ker\bigl(\mathcal D_p:\mathcal G_p^d\to\mathcal G_{p-1}^{d-p}\bigr),
$$

where [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md#the-full-dual-test-space) proves

$$
\mathcal D_pP(Y)
=\sum_{j\ge0}(-1)^je_j(Y^{[2]})[x^{p+j}]P(Y,x).
\tag{3}
$$

The actual dual multiplier on this full space is the finite divided-symmetrization operator $\mathfrak B_p$ in that note. All remainders there are part of the map.

On the subspace $\mathscr P_p$ of symmetric polynomials in $p$ variables having separate degree at most $n=p-1$, the exact actual identity is

$$
\boxed{
\mathfrak B_pP=C_p\Psi_nP,
\qquad
C_p=\frac{p!p}{2p-1},
\qquad
\Psi_nP(Y)=\sum_{r=0}^{n}
\frac{e_r(Y^{[2]})}{\binom{2n}{r}}[x^r]P(Y,x).
}
\tag{4}
$$

The overall sign of the Poincaré adjoint is the recorded $(-1)^p$. Equation (4) is valid in every total degree of this bounded rectangle. It is not asserted on arbitrary representatives of the full space $\mathcal K$.

## Normal-ordered vertex contraction with the actual weights

Use the stable power sums $p_m$ as formal coordinates, with evaluation in the alphabet $Y$ at the end. Define

$$
\mathcal T_r
=[u^r]\exp\left(\sum_{m\ge1}u^m\partial_{p_m}\right).
$$

Plethystic addition of one root gives $\mathcal T_rP(Y)=[x^r]P(Y,x)$. On $\mathscr P_p$, these operators vanish for $r>n$. Let

$$
\mathcal E_Y(z)
=\exp\left(2\sum_{m\ge1}\frac{(-1)^{m-1}}m p_m(Y)z^m\right)
=\sum_{r\ge0}e_r(Y^{[2]})z^r.
$$

Then the exact operator in (4) is

$$
\Psi_n
=\sum_{r=0}^{n}\binom{2n}{r}^{-1}
M_{e_r(Y^{[2]})}\mathcal T_r.
\tag{5}
$$

Each creation factor is to the left of the differential factor. The beta identity

$$
\binom{2n}{r}^{-1}
=(2n+1)\int_0^1x^r(1-x)^{2n-r}\,dx
$$

gives the following actual weighted vertex formula:

$$
\boxed{
\begin{aligned}
\Psi_nP(Y)
={}&(2n+1)\int_0^1(1-x)^{2n}
[z^0]\,
\exp\left(2\sum_{m\ge1}\frac{(-1)^{m-1}}m p_m(Y)z^m\right)\\
&\hspace{35mm}\cdot
\exp\left(\sum_{m\ge1}
\left(\frac{x}{1-x}\right)^m z^{-m}\partial_{p_m}\right)P(Y),dx.
\end{aligned}
}
\tag{6}
$$

On the stated domain the coefficient expansion has only $0\le r\le n$, so (6) is a finite sum of convergent beta integrals. It introduces no analytic continuation or additional specialization of the actual primitive parameter.

Formula (6) exhibits a genuinely weighted contraction of creation and annihilation modes. The reciprocal-binomial factors in (5) remain present in every degree. They are not the coefficients of an undressed lattice translation or a single ordinary vertex mode.

For example, the full coefficient rule immediately gives

$$
\Psi_np_1=\frac{n+1}{n}p_1,
$$

which agrees with (2). This is a normalization check of the operator identity, not an additional rank range.

## Exact opposite screening mode

Formula (3) also has a literal vertex expression. In the same power-sum notation define

$$
\mathcal V_-(z)
=\exp\left(-2\sum_{m\ge1}\frac{p_mz^m}{m}\right)
\exp\left(\sum_{m\ge1}z^{-m}\partial_{p_m}\right).
$$

Its creation series is $\sum_{j\ge0}(-1)^je_j(Y^{[2]})z^j$. Therefore

$$
\boxed{\mathcal D_pP(Y)=[z^{-p}]\mathcal V_-(z)P(Y).}
\tag{7}
$$

This equality includes the evaluation from $p$ selected roots to $p-1$ selected roots. The corresponding opposite-charge field is

$$
\mathcal V_+(z)
=\exp\left(2\sum_{m\ge1}\frac{p_mz^m}{m}\right)
\exp\left(-\sum_{m\ge1}z^{-m}\partial_{p_m}\right).
$$

The exact Poincaré adjoint of $F_0$ is its appropriate $[z^p]$ mode, with the complete finite projection recorded in [gaudin-screening-projection.md](gaudin-screening-projection.md). Normal ordering produces the factor $(1-w/z)^2$ between two equal-charge fields and its inverse between opposite-charge fields. Thus the screening comparison has the level-one lattice exponent exactly, rather than merely the same graded character.

The weighted contraction (6) is still different from either field (7) or $\mathcal V_+$. Recovering the actual full dual multiplier from them must reproduce its reciprocal-binomial weights and its finite remainder terms.

## The unresolved full-domain continuation

The bounded rectangle in (4) is a proper part of the full screening kernel. Their graded dimensions first differ in degree $p+1$, as recorded in [gaudin-alternant-pairing.md](gaudin-alternant-pairing.md). The finite divided-symmetrization remainder supplies genuine additional data there.

There is also a later formal boundary that forbids continuing the scalar moments without an argument. A general selected-root representative for $\mathcal G_p$ has separate degree up to $2p-1=2n+1$. At $r=2n+1$, the putative scalar moment $e_r(Y^{[2]})/\binom{2n}{r}$ is $0/0$. Neither the finite beta expression (6) nor the bounded action identity defines that missing coefficient. Even before that boundary, agreement on the rectangle does not determine the map on the new classes of $\ker\mathcal D_p$.

The remaining affine-transversality task is therefore a concrete extension problem: identify the actual finite divided-symmetrization operator on the whole kernel (7) as a dressed complementary screening, and show that this full operator has zero kernel. The exact finite projection in the cited screening note is available, but it does not remove the coefficient remainder by itself.

No new full-rank or whole-block injection theorem has been proved here. The completed results are the uniform rejection of bare projected translation and the exact weighted vertex formula on its literal full bounded domain. The determinant scalar and universal RC remain unresolved. No finite physical instance, numerical rank, result-record edit, or repository commit was used.
