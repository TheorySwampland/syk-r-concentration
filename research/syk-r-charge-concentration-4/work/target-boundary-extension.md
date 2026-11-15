# Power extension up to the first target boundary

Date: 2026-11-15. Status: the target-boundary extension theorem, complete structural-edge source, and two uniform high-power injection families below have complete derivations, pending independent review. They enlarge the actual pair-extension range without discarding the outgoing source differential. The endpoint target boundary and all-dimensional RC remain unresolved.

The [entry](../ENTRY.md) was reread in full. Inputs are the global homological perturbation model in [central-exterior-action.md](central-exterior-action.md), the [hyperbolic degeneration](hyperbolic-exterior-extension.md), and the new [endpoint-power seed](endpoint-power-response.md). The strengthened [symplectic-power range](symplectic-power-range.md) is retained separately; its seed estimate is not rederived here.

## Injection needs no incoming target, rather than a free source

Let $W=K\oplus U$, $K=\langle u,v\rangle$, and let $c\in\Lambda^qW$ be arbitrary. Suppose the actual quotient cohomology

$$
T=H_{c\bmod K}(\Lambda U)
$$

is supported in $[\ell,r]$. The full transfer is a homotopy equivalence with the finite complex

$$
(\mathcal N,D),\qquad \mathcal N=\Lambda K\otimes T.
$$

All mixed components of $c$ remain in $D$, which has physical degree $q$ and increases $K$-degree.

For an actual quadratic $\bar\beta\in\Lambda^2U$, its transferred chain map is

$$
\Gamma=\Gamma_0+\Gamma_1+\Gamma_2,\qquad
\Gamma_0=1\otimes B,\qquad B=m_{\bar\beta}|_T.
$$

These are global transferred chain maps, not only maps on the central free band. Their induced maps on cohomology are the original quadratic actions. For $\beta_\tau=uv+\tau^2\bar\beta$, the same weighted basis change as in the hyperbolic note gives

$$
\tau^{-2}G_\tau^{-1}m_{\beta_\tau}^{\rm tr}G_\tau
=uv+B+\tau\Gamma_1+\tau^2\Gamma_2,
\qquad
G_\tau|_{\Lambda^iK}=\tau^{-i}.
\tag{1}
$$

Consequently, if $(uv+B)^a$ is injective on the entire vector space $\mathcal N^j$, then the actual transferred power is also injective on that entire vector space for generic $\tau$. This rank statement uses neither $D|_{\mathcal N^j}=0$ nor a free cohomology identification in degree $j$.

To infer cohomological injection, it suffices that the target have no incoming transferred source. In particular,

$$
\boxed{
j+2a-q<\ell,\quad
(uv+B)^a:\mathcal N^j\hookrightarrow\mathcal N^{j+2a}
\quad\Longrightarrow\quad
\beta_\tau^a:H_c^j\hookrightarrow H_c^{j+2a}
\text{ for generic }\tau.
}
\tag{2}
$$

Indeed a source cohomology class is represented by an actual $D$-cycle. The image of that cycle is again closed because the transferred quadratic is a chain map. If its target class is zero, the image lies in $D(\mathcal N^{j+2a-q})=0$, and vector-space injectivity forces the cycle itself to be zero. The displayed degree inequality also removes the source incoming term, since $a>0$.

Thus the source can have a nonzero outgoing equation. It is retained by restricting to its kernel, and need not be erased to apply (2). The primitive corrections in $\Gamma_1,\Gamma_2$ remain present throughout the rank degeneration.

The free-pair criterion supplies a concrete sufficient premise: the three actual lower-body maps

$$
B^{a-1}:T^j\to T^{j+2a-2},\qquad
B^a:T^{j-1}\to T^{j+2a-1},\qquad
B^{a+1}:T^{j-2}\to T^{j+2a}
\tag{3}
$$

must be injective for one common $\bar\beta$. Power zero means the identity. This is the already proved complete free-pair kernel calculation; only its cohomological application has been enlarged.

## The odd-body edge is now included

Let

$$
q=2h+1\ge5,\qquad \dim W=2p+1,\qquad
\dim U=2p-1,
$$

and suppose the quotient coefficient is concentrated, so

$$
\ell=p-h-1,\qquad r=p+h=\ell+q.
\tag{4}
$$

For centered power $a$, put $j=p-a$. The no-incoming-target condition in (2) is exactly

$$
p+a-q<\ell
\quad\Longleftrightarrow\quad
a<h.
$$

Hence the actual propagation criterion extends to

$$
\boxed{1\le a\le h-1.}
\tag{5}
$$

It uses the same three lower centered powers $a-1,a,a+1$, centered at parameter $p-1$. Previously, requiring both endpoint degrees to lie in the completely free band only yielded $a\le h-2$. Equation (2) includes the additional edge without asserting that its whole source cohomology is free.

If $\bar\beta$ is maximal rank on the odd-dimensional quotient, then $\beta_\tau$ is maximal rank on $W$ whenever $\tau\ne0$. The resulting witness therefore transfers to a full coefficient open for any fixed maximal-rank quadratic by $\operatorname{GL}(W)$ conjugacy, on the relevant constant-rank cohomology open.

## Complete edge source equation

The additional source constraint at $a=h-1$ can be written explicitly. Decompose

$$
c=c_0+uC_1+vC_2+uvE.
$$

On $\Lambda K\otimes T$, its exact transferred differential has the form

$$
D=u b+v d+uv e,
\tag{6}
$$

where $b,d$ are the actual degree-$(q-1)$ actions and $e$ has degree $q-2$. The latter contains both the original $E$ action and the complete mixed primitive correction. All expressions are determined by the same actual coefficient.

At source degree $j=p-h+1=\ell+2$, write

$$
\xi=x+uy+vz+uv\,w,\qquad
x\in T^{\ell+2},\quad y,z\in T^{\ell+1},\quad w\in T^\ell.
$$

The terms $bx,dx$ are above the quotient support. Therefore

$$
\boxed{
H_c^{\ell+2}\simeq
\{\xi:e x+bz-dy=0\},
}
\tag{7}
$$

with no incoming quotient. The target degree is $p+h-1=r-1$. Its incoming transferred degree is $\ell-1$, so it is the free target vector space. Equation (2) applies to the actual constrained source (7), with no change to $b,d,e$.

Under injection of the lower centered powers $h-2,h-1$, the only possible kernel of the free limiting power $(uv+B)^{h-1}$ is

$$
\boxed{
w\longmapsto-\frac{Bw}{h-1}+uv\,w,\qquad
w\in\ker(B^h:T^\ell\to T^{r-1}).
}
\tag{8}
$$

To see this, the two odd source components vanish by the lower power-$h-1$ injection. The remaining equations make $B^h w=0$ and, by the lower power-$h-2$ injection, force $x=-Bw/(h-1)$. Thus the endpoint power in (3) is a precise sufficient way to remove the entire free limiting kernel. It is not a claim that every such $w$ survives the actual source equation or its higher action corrections.

The pure $uvE$ branch does have a fully corrected alternative first response, recorded in [endpoint-power-response.md](endpoint-power-response.md). Its coefficient pairing involves both primitives, not only a bare product. Nondegeneracy of that response is still open.

## Two actual high-power families

The endpoint seed in the companion note proves, for a fixed maximal-rank quadratic:

* On a quotient of dimension $q+2$, the endpoint map $B^h:T^1\to T^q$ is generically injective for every odd $q\ge3$.
* On a quotient of dimension $q+4$, the endpoint map $B^h:T^2\to T^{q+1}$ is generically injective for every odd $q\ge5$.

Intersect these full coefficient opens with the known predecessor concentration opens. The enlarged criterion (5) gives the following uniform higher-power conclusions for every odd $q\ge5$:

$$
\boxed{
\begin{aligned}
\dim W=q+4:\quad&
\beta^{(q-3)/2}:H_c^3\hookrightarrow H_c^q,\\
\dim W=q+6:\quad&
\beta^{(q-3)/2}:H_c^4\hookrightarrow H_c^{q+1},
\end{aligned}}
\tag{9}
$$

for full generic $c$ and any one fixed maximal-rank $\beta$.

For the first line, set $p=h+2$, $a=h-1$. The lower endpoint power in (3) is the first seed above. The other lower powers have sources $T^3,T^2$ and targets $T^{q-2},T^{q-1}$. They are injective by ambient Lefschetz: their targets are below degree $q$, so there is no incoming $c_0$ boundary. The power-zero case when $h=2$ is the identity.

For the second line, set $p=h+3$. The required lower power $h$ is the second endpoint seed. The lower power $h-1$ is the first line of (9), already proved on that same quotient dimension $q+4$. The remaining power $h-2$ maps $T^4\to T^{q-1}$ and again has ambient injection with no target boundary. The finite collection of opens is taken for one common maximal-rank lower quadratic, so the three hypotheses are simultaneous.

These are unbounded symbolic families in $q$, and contain genuine target-boundary exclusions. They are not finite exterior rank checks. They extend the high-power action information near the lower end of the body-size range; no extra RC concentration range is claimed.

## The true incoming-target endpoint

At $a=h$, the target degree is $r=p+h$, and its incoming transferred degree is exactly $\ell$. The no-boundary premise of (2) fails.

For clarity, the source degree is now $\ell+1$ and its full cycle space is

$$
\left\{
x+uy+vz:
x\in T^{\ell+1},\ y,z\in T^\ell,\quad
bx=dx=0,\quad ex+bz-dy=0
\right\}.
\tag{10}
$$

There is no $uv$ source term, since $T^{\ell-1}=0$. The incoming target is the actual image

$$
\boxed{
D(T^\ell)=
\{u\,bt+v\,dt+uv\,et:t\in T^\ell\}
\subseteq\mathcal N^r.
}
\tag{11}
$$

Thus an endpoint-power image must be tested modulo (11), not against zero in the target vector space. The full operator is the actual transferred power, including every $\Gamma_i$ correction. Vector-space injectivity of a limiting free operator would not by itself exclude intersection with (11).

The strengthened symplectic seed and its existing triangular propagation remain valid. The present result changes the pair-extension ceiling from $h-2$ to $h-1$, while the actual endpoint $h$ still requires its cohomological target-boundary test. It neither proves unrestricted endpoint injection nor turns the complete volume-resolvent factors into independent maps.
