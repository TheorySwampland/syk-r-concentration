# The source defect at the origin

Date: 2026-10-28. Status: the translation reduction, the faithful origin test on every highest source, and the complete first extension equation below are proved. The all-$\Theta$ implication to this origin test is not proved. The unit entry was reread in full; no finite parameter enumeration or numerical rank computation was used.

The source-square detector and its exact kernel are fixed in [source-square-incidence-defect.md](source-square-incidence-defect.md). This note reduces that detector at a genuine translation-highest source and retains the first equation needed to extend the origin slice. The source multiplier remains arbitrary throughout.

## Highest source and origin slice

Use $n\ge2$, $N=n+1$, and the actual power maps $\alpha^{[n]}$ and $\alpha^{[N]}$ from the preceding note. Let

$$
L_G=\sum_{j=1}^{N}(N-j+1)g_{j-1}\partial_{g_j},
\qquad L_GQ=0,\qquad Q\in(R_G)_n.
\tag{1}
$$

For a binary form $A$, put $\tau_xA(t)=A(t+x)$. Equation (1) means $Q(\tau_xG)=Q(G)$ for every $x$. For an arbitrary $H\in(R_G)_n$ define the translated multiplier

$$
H_x(G)=H(\tau_{-x}G)=\exp(-xL_G)H(G).
\tag{2}
$$

The power maps commute with translation, and their critical inverses therefore commute with translation as well. The leading coefficient is unchanged. Moreover,

$$
\tau_x\bigl((t-x)^2B(t)\bigr)=t^2\tau_xB(t).
$$

Consequently the complete defect obeys

$$
\boxed{E_{QH}(B,x)=E_{QH_x}(\tau_xB,0).}
\tag{3}
$$

For clarity, the equality holds separately for the two terms defining $E$. For the upper inverse,

$$
U_{QH}(C)=U_{QH_x}(\tau_xC),
$$

because the two degree-$N$ polynomials have the same image under the injective map $\alpha_N^{[N]}$. For the lower inverse, translation sends $(t-x)F$ to $t\tau_xF$, so

$$
K_{QH}(B,x)=K_{QH_x}(\tau_xB,0).
$$

This proves (3). No top power of $x$ has been removed: those powers are retained in the translated multiplier and the translated $B$ coefficients.

Set

$$
f_0(a)=Q(a_0,\ldots,a_n,0),\qquad
h_0(a)=H(a_0,\ldots,a_n,0),
$$

and write $\operatorname{res}_{\mathrm{tail}}$ for the substitution

$$
(C_0,\ldots,C_{2n},C_{2n+1},C_{2n+2})=(B_0,\ldots,B_{2n},0,0).
$$

The origin defect is the specified two-level operator

$$
\boxed{\Xi_Q(H):=E_{QH}(B,0)
=\operatorname{res}_{\mathrm{tail}}
(\alpha_N^{[N]})^{-1}(g_0^2QH)
-B_0(\alpha_n^{[n]})^{-1}(f_0h_0).}
\tag{4}
$$

It belongs to $I_N^{[n]}$.

**Faithful origin test.** For a source satisfying (1),

$$
\boxed{\Xi_Q(H)=0\text{ for every }H\in(R_G)_n
\quad\Longleftrightarrow\quad Q=0.}
\tag{5}
$$

Indeed, the forward premise and (3) give $E_{QH}=0$ for all $H$. The full-source separation theorem of the preceding note gives $Q=0$. The reverse implication is immediate. Translation is applied only to the multiplier after using the actual highest-source equation (1); an arbitrary source is not treated as translation invariant.

## The exact tail and head obligation

The equality requested by (5) is exactly

$$
\boxed{\operatorname{res}_{\mathrm{tail}}
(\alpha_N^{[N]})^{-1}(g_0^2QH)
=B_0(\alpha_n^{[n]})^{-1}(f_0h_0)
\quad\text{for every }H\in(R_G)_n.}
\tag{6}
$$

In particular, for every $\widetilde H\in(R_G)_{n-1}$, the multiplier $H=g_N\widetilde H$ has $h_0=0$. Equation (6) then requires the actual ambient ideal membership

$$
\boxed{(\alpha_N^{[N]})^{-1}(g_0^2Q g_N\widetilde H)
\in(C_{2n+1},C_{2n+2}).}
\tag{7}
$$

Its square pullback vanishes when $g_N=0$, but that only places its tail restriction in $I_N^{[n]}$. It does not prove the stronger zero restriction in (7).

Equivalently, the linear map

$$
H\longmapsto\operatorname{res}_{\mathrm{tail}}
(\alpha_N^{[N]})^{-1}(g_0^2QH)
$$

must first factor through the full restriction $H\mapsto h_0$, whose kernel is $g_N(R_G)_{n-1}$. On that quotient it must equal multiplication by $f_0$, followed by the actual lower critical inverse and multiplication by $B_0$. Both the tail factorization and the specified head map are part of (6).

## The truncated-unit operator

Define operators on the retained coefficient ring and the independent lower square coordinates by

$$
L_F=\sum_{j=1}^{n}(n-j+1)a_{j-1}\partial_{a_j},
\qquad U_F=\sum_{j=1}^{n}a_{j-1}\partial_{a_j},
\qquad M_F=L_F+U_F,
$$

$$
\boxed{M_B=\sum_{r=1}^{2n}(2n-r+3)B_{r-1}\partial_{B_r}.}
\tag{8}
$$

For $K\in(S_F)_n$, put

$$
\mathcal V_n(K)=\sum_{r=N}^{2n}a_{r-N}
\alpha_{n-1}^{[n]}(\partial_{B_r}K).
\tag{9}
$$

The exact product rule is

$$
\boxed{M_F\alpha_n^{[n]}(K)
=\alpha_n^{[n]}(M_BK)-2a_n\mathcal V_n(K).}
\tag{10}
$$

This is the truncated-unit correction communicated by the companion residue calculation. It follows directly on each generator: the ordinary translation part gives $L_Fb_r=(2n-r+1)b_{r-1}$, whereas

$$
U_Fb_r=2b_{r-1}-2a_n a_{r-N}
$$

with the last term zero outside $N\le r\le2n$. The chain rule proves (10) on every polynomial. Thus every upper-coordinate derivative in (9) is retained.

## The complete first extension equation

Fix an arbitrary $H\in(R_G)_n$ and abbreviate $W=QH$. Expand in the last source coefficient:

$$
W(a_0,\ldots,a_n,\varepsilon)=W_0(a)+\varepsilon W_1(a)+O(\varepsilon^2).
$$

Let

$$
U=(\alpha_N^{[N]})^{-1}(g_0^2W),\qquad
U_0=\operatorname{res}_{\mathrm{tail}}U,
\qquad U_1=\operatorname{res}_{\mathrm{tail}}\partial_{C_{2n+1}}U,
$$

$$
K_0=(\alpha_n^{[n]})^{-1}(W_0),\qquad
K_L=(\alpha_n^{[n]})^{-1}\bigl(f_0(L_GH)|_{g_N=0}\bigr),
\qquad \Xi=U_0-B_0K_0.
\tag{11}
$$

Here $U_0$ and $\Xi$ have $B$-degree $N$, while $U_1,K_0,K_L$ have $B$-degree $n$. Define the normal response of the actual minimal equation by

$$
\mathcal V_N(\Xi)
=\sum_{r=N}^{2n}a_{r-N}\alpha_n^{[n]}(\partial_{B_r}\Xi).
\tag{12}
$$

**First extension identity.** With no vanishing assumption on $\Xi$,

$$
\boxed{2a_n^2\alpha_n^{[n]}(U_1)
=a_0^2\alpha_n^{[n]}(K_L-M_BK_0)
-2a_n\mathcal V_N(\Xi).}
\tag{13}
$$

To prove it, the square coordinates of $(a_0,\ldots,a_n,\varepsilon)$ are

$$
C_r=b_r+2\varepsilon a_{r-N}\quad(0\le r\le2n),\qquad
C_{2n+1}=2\varepsilon a_n,\qquad C_{2n+2}=\varepsilon^2,
$$

where the additional term in the first expression is zero when $r<N$. The coefficient of $\varepsilon$ in $\alpha_N^{[N]}U=g_0^2W$ is therefore

$$
a_0^2W_1
=2a_0^2\mathcal V_n(K_0)
+2\mathcal V_N(\Xi)+2a_n\alpha_n^{[n]}(U_1).
\tag{14}
$$

On the other hand, restriction of the product rule for $L_G$ at $g_N=0$, using $L_GQ=0$, gives

$$
\boxed{a_nW_1=-M_FW_0+f_0(L_GH)|_{g_N=0}.}
\tag{15}
$$

The derivative of $H$ in (15) is present for every multiplier; it is not suppressed by the highest-source hypothesis on $Q$. Substitute (10) and (15) into (14), multiply by $a_n$, and cancel the two occurrences of $2a_0^2a_n\mathcal V_n(K_0)$. This gives (13).

In particular, if the origin defect vanishes for this multiplier, then (13) says exactly

$$
\boxed{B_0(K_L-M_BK_0)-2B_{2n}U_1\in I_N^{[n]}.}
\tag{16}
$$

The equation is at lower square-coordinate degree $N=n+1$, where the minimal equation space is nonzero. It cannot be replaced by an equality of independent $B$ polynomials by invoking critical injectivity at degree $n$.

There is an exact ambient version of the correction, obtained from the upper power map rather than from that invalid injectivity argument. Put

$$
L_C=\sum_{r=1}^{2N}(2N-r+1)C_{r-1}\partial_{C_r}.
$$

Equivariance and upper critical injectivity give $L_CU_{QH}=U_{Q(L_GH)}$, since $L_G(g_0^2Q)=0$. Restriction to the two-tail slice therefore gives

$$
\boxed{2B_{2n}U_1(H)
=B_0(K_L-M_BK_0)+\Xi_Q(L_GH)-M_B\Xi_Q(H).}
\tag{16a}
$$

Thus the complete minimal-equation repair is the correlated difference $\Xi_Q(L_GH)-M_B\Xi_Q(H)$. Its square pullback is precisely the normal-response correction in (13), by applying the generator calculation behind (10) to the degree-$N$ equation $\Xi$.

If one requires the extension to remain divisible by $C_0$ to first order, then $U_1=B_0V_1$ with $V_1\in(S_F)_{n-1}$. Canceling $a_0^2$ in (13) when $\Xi=0$ now puts both sides at critical lower degree $n$. Injectivity genuinely applies and gives

$$
\boxed{K_L-M_BK_0=2B_{2n}V_1.}
\tag{17}
$$

Thus literal $B_{2n}$ divisibility is a necessary condition for the specified $C_0$-divisible extension. Equation (16a) proves that this condition is forced whenever both $\Xi_Q(H)$ and $\Xi_Q(L_GH)$ vanish: coprimality of $B_0$ and $B_{2n}$ first gives $B_0\mid U_1$, and cancellation gives (17). In particular this applies if all origin defects vanish, and also to a single highest multiplier with $L_GH=0$ and $\Xi_Q(H)=0$. It does not follow for a single arbitrary multiplier from lower critical injectivity alone.

## Remaining operator bridge

The original all-$\Theta$ hypothesis continues to be

$$
\sum_{r=0}^{n}\frac{(-1)^rB_r}{\binom{2n}{r}}
(\alpha_n^{[n]})^{-1}(h f_r)=0
\qquad\text{for every }h\in(R_F)_n,
$$

where $Q((t-x)F)=\sum_rf_rx^r$. For (1), the actual highest-source identity is $f_r=L_F^rf_0/r!$, so this becomes

$$
\boxed{\sum_{r=0}^{n}\frac{(-1)^rB_r}{(2n)_{\underline r}}
(\alpha_n^{[n]})^{-1}(hL_F^rf_0)=0
\qquad\text{for every }h\in(R_F)_n.}
\tag{18}
$$

The binomial factors have only been rewritten using $r!\binom{2n}{r}=(2n)_{\underline r}$. Equations (6), (7), and (13) specify what remains to be deduced from (18). The all-multiplier quantifier does not by itself eliminate the derivative $(L_GH)|_{g_N=0}$, the normal correction $\mathcal V_N(\Xi)$, or the minimal-equation ambiguity in (16).

The new completed result is the faithful origin reduction (5), together with the full extension identity (13) and its exact ambient correction (16a). No implication from (18) to (6), full rectangle injection, or RC theorem is claimed.
