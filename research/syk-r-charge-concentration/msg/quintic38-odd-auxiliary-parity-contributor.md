# Quintic dimension-38 odd auxiliary parity contributor report

Date: 2026-10-06. Contributor: `/root/higher_critical_probe/replay/casimir_form`. This report records an independent derivation of the exact block criterion, scalar arithmetic, parity exclusions, and role-exchanged sufficient construction. The contributor then read the complete assembled [main source](quintic38-odd-auxiliary-parity.md), SHA-256 `34c40e71c9aec0a9fc2dd8f79fc01c179eeca1405c67fa17def27291b556a11b`, for transcription and scope consistency. That readback is a contribution, **not** a fresh whole-source review. The main source and all earlier sources were left untouched.

No exterior matrix, coefficient trial, numerical rank, or historical certificate replay was used. All arithmetic below was evaluated directly from integer binomial coefficients, retaining the incoming images.

## Actual family and degree condition

Let $D$ be a strong quintic on $V_n$, where $n=2m+3$, with actual bottom-injective quadratic $L$. Write its cohomology profile as $(a,b,b,a)$ in degrees $m,m+1,m+2,m+3$. For each accepted old dimension used below, $a>0$ and $b-a>0$.

For $s=38-n$ auxiliary variables, the complete family in this one quadratic is

$$
F=D+\rho+L\Psi+L^2\tau,
\qquad
(\rho,\Psi,\tau)\in\Lambda^5X_s\oplus\Lambda^3X_s\oplus X_s.
$$

The accepted one-even-operator exact model applies to all these coefficients together. On old cohomology, $t=L$ has degree two and satisfies $t^2=0$. Duality gives

$$
H_D\cong aR_2[m]\oplus aR_2[m+1]
\oplus(b-a)R_1[m+1]\oplus(b-a)R_1[m+2],
\qquad R_r=\mathbb C[t]/(t^r).
$$

Thus the model uses $\rho$ on each singleton and $\delta=\rho+t\Psi$ on each length-two string. The $L^2\tau$ term disappears by the exact model theorem and the actual identity $t^2=0$, not by an unproved truncation of an arbitrary contraction.

Set $d=(s-3)/2$. The target GCW38 window is $[17,21]$, and $m+d=16$. Therefore the two length-two starts require vanishings through degrees $d$ and $d-1$, while the two singleton starts require vanishings through degrees $d-1$ and $d-2$. Positivity of all multiplicities and exterior duality prove the equivalence

$$
F\text{ has GCW38}
\iff
\left[H_\rho^k=0\ (k\le d-1)ight]
\ \text{and}\
\left[H_\delta^k=0\ (k\le d)\right].
$$

Since $s=2d+3$, the singleton condition is exactly strongness of $\rho$, with support contained in $[d,d+3]$.

The literal differential on the length-two block is

$$
\delta(\alpha+t\beta)=\rho\alpha+t(\Psi\alpha+\rho\beta).
$$

Its cone sequence, including both incoming maps, is

$$
0\longrightarrow\operatorname{coker}
\left(\Psi:H_\rho^{k-5}\to H_\rho^{k-2}\right)
\longrightarrow H_\delta^k
\longrightarrow\ker
\left(\Psi:H_\rho^k\to H_\rho^{k+3}\right)
\longrightarrow0.
$$

Under strongness, the cokernel term is zero for $k\le d$, all other terms vanish for $k<d$, and

$$
H_\delta^d\cong\ker(\Psi:H_\rho^d\to H_\rho^{d+3}).
$$

Duality makes these source and target dimensions equal. Hence the exact remaining condition is an **actual cubic isomorphism** on bottom cohomology. Realizing $t=xy$ also identifies the combined condition with strongness of the restricted form $\rho+xy\Psi$ on $s+2$ variables; this does not characterize arbitrary strong forms in that dimension.

## Old multiplicity check

The profile entries were independently evaluated by the residue Euler sum

$$
h_p=\sum_{j\in\mathbb Z}(-1)^j\binom n{p+5j},
$$

under the specified strong-support premise. The resulting numbers agree with the accepted seed data:

| $n$ | $m$ | $a$ | $b$ | $b-a$ |
| --- | --- | --- | --- | --- |
| 5 | 1 | 5 | 10 | 5 |
| 9 | 3 | 75 | 125 | 50 |
| 13 | 5 | 1,000 | 1,625 | 625 |
| 15 | 6 | 3,625 | 5,875 | 2,250 |
| 17 | 7 | 13,125 | 21,250 | 8,125 |
| 21 | 9 | 171,875 | 278,125 | 106,250 |

These counts verify that neither the singleton nor the length-two condition can be omitted in any listed branch.

## Incoming quotient and literal binomial arithmetic

Let

$$
E_k=\Lambda^kX_s\oplus t\Lambda^{k-2}X_s,
\qquad e_k=\binom sk+\binom s{k-2}.
$$

The Frobenius top degree is $s+2=2d+5$. The degree-$d$ critical form

$$
B(u,v)=[t\operatorname{vol}_{X_s}]((\rho+t\Psi)uv)
$$

is alternating when $d$ is odd and symmetric when $d$ is even. Its radical contains the actual incoming image $I=\delta E_{d-5}$. If the necessary lower exactness holds, rank-nullity gives

$$
\dim I=e_{d-5}-e_{d-10}+e_{d-15}-\cdots,
\qquad
\kappa_s=\dim(E_d/I)=e_d-e_{d-5}+e_{d-10}-\cdots.
$$

Exactness at degree $d$ would make the descended form nondegenerate. If lower exactness fails, GCW38 already fails, so this computation does not add an unsupported hypothesis to an exclusion.

The individual positive binomial terms were computed by the exact recurrence $\binom n0=1$, $\binom nk=\binom n{k-1}(n-k+1)/k$, with integer arithmetic. Their full expansions are:

| $s$ | $e_d$ | $e_{d-5}$ | $e_{d-10}$ | $e_{d-15}$ |
| --- | --- | --- | --- | --- |
| 33 | $1,037,158,320+573,166,440=1,610,324,760$ | $92,561,040+13,884,156=106,445,196$ | $237,336+5,456=242,792$ | $1$ |
| 29 | $67,863,915+34,597,290=102,461,205$ | $4,292,145+475,020=4,767,165$ | $3,654+29=3,683$ | $0$ |
| 25 | $4,457,400+2,042,975=6,500,375$ | $177,100+12,650=189,750$ | $25$ | $0$ |
| 23 | $1,144,066+490,314=1,634,380$ | $33,649+1,771=35,420$ | $1$ | $0$ |
| 21 | $293,930+116,280=410,210$ | $5,985+210=6,195$ | $0$ | $0$ |
| 17 | $19,448+6,188=25,636$ | $136+1=137$ | $0$ | $0$ |

Subtracting the actual required incoming ranks gives:

| Old $n$ | $s$ | $d$ | Required incoming rank | $\kappa_s$ | Parity consequence |
| --- | --- | --- | --- | --- | --- |
| 5 | 33 | 15 | $106,445,196-242,792+1=106,202,405$ | 1,504,122,355 | Alternating odd quotient: excluded |
| 9 | 29 | 13 | $4,767,165-3,683=4,763,482$ | 97,697,723 | Alternating odd quotient: excluded |
| 13 | 25 | 11 | $189,750-25=189,725$ | 6,310,650 | Alternating even quotient: no exclusion |
| 15 | 23 | 10 | $35,420-1=35,419$ | 1,598,961 | Symmetric quotient: no length-two exclusion |
| 17 | 21 | 9 | $6,195$ | 404,015 | Alternating odd quotient: excluded |
| 21 | 17 | 7 | $137$ | 25,499 | Alternating odd quotient: excluded |

For old15/aux23, the singleton condition would require strong23. Its critical degree-nine form is alternating. Lower exactness would make the incoming rank equal to $\binom{23}{4}=8,855$, whereas $\binom{23}{9}=817,190$. The quotient dimension is therefore

$$
817,190-8,855=808,335,
$$

which is odd. Strong23 is impossible and this fifth branch is excluded.

These five exclusions also hold throughout the full old $(D,L)$ parameter space in the corresponding dimension. The strong full-depth locus is a nonempty open there; GCW of the polynomial family is open in the full irreducible product parameter space. Any hypothetical GCW point would supply a nonempty open meeting the strong full-depth locus, contradicting the pointwise exclusion for all auxiliary coefficients on that locus. This does not exclude arbitrary ambient quintics outside the one-quadratic family.

## The surviving twenty-five-variable condition

For $s=25,d=11$, the length-two incoming map is the actual map

$$
(u,v)\in\Lambda^6X_{25}\oplus\Lambda^4X_{25}
\longmapsto(\rho u,\Psi u+\rho v)
\in\Lambda^{11}X_{25}\oplus\Lambda^9X_{25}.
$$

Under lower exactness its kernel is the actual image from $E_1=X_{25}$, of dimension 25, so its rank is $189,750-25=189,725$. The critical quotient has even dimension $6,310,650$. This count does not replace the shared-coefficient map by a freely chosen matrix.

The singleton condition separately requires strong25. Its symmetric critical form has source dimension $\binom{25}{10}=3,268,760$. The incoming degree-five map must have kernel exactly the boundary line $\mathbb C\rho$ and thus rank $\binom{25}{5}-1=53,129$. Its required quotient dimension is

$$
3,268,760-53,129=3,215,631.
$$

That odd dimension causes no obstruction for a symmetric form. It does not supply strongness or lower exactness.

Conditional on strong25, the residue sums give the profile

$$
(h_{11},h_{12},h_{13},h_{14})
=(2,250,000,3,640,625,3,640,625,2,250,000).
$$

For a direct bottom check, strongness gives

$$
\operatorname{rank}(\rho:\Lambda^6\to\Lambda^{11})
=177,100-25=177,075,
$$

$$
\operatorname{rank}(\rho:\Lambda^{11}\to\Lambda^{16})
=\operatorname{rank}(\rho:\Lambda^9\to\Lambda^{14})
=2,042,975-12,650=2,030,325.
$$

Hence $h_{11}=4,457,400-177,075-2,030,325=2,250,000$. The remaining requirement is

$$
\mu_\Psi:
\frac{\ker(\rho:\Lambda^{11}\to\Lambda^{16})}{\rho\Lambda^6}
\overset{\sim}{\longrightarrow}
\frac{\ker(\rho:\Lambda^{14}\to\Lambda^{19})}{\rho\Lambda^9}.
$$

Under cohomology duality, this is the pairing $[\operatorname{vol}](\Psi\alpha\beta)$ on $H_\rho^{11}$. It is well defined on boundary classes and alternating because $11$ is odd. The dimension $2,250,000$ is even, so parity leaves this branch undecided.

## Exchanging the old and auxiliary block

The accepted [quadratic inheritance theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md) has an explicit separate strong-existence premise. If strong25 exists, apply it to the already accepted strong21 pair. The four-spectator coefficient supplies a nonempty weighted-cone vanishing open for a fixed rank-24 quadratic $L_{25}=L_{21}+\omega_4$. Its intersection with the assumed strong25 open produces an actual pair satisfying

$$
L_{25}:H_{D_{25}}^{11}\hookrightarrow H_{D_{25}}^{13}.
$$

The accepted thirteen-variable auxiliary pair $(E_{13},P_{13})$ has strong support $[5,8]$ and actual cubic isomorphism $P_{13}:H_{E_{13}}^5\to H_{E_{13}}^8$. The [actual quadratic-cubic gluing theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-actual-quadratic-cubic-block-gluing-and-conditional-range.md) then applies to

$$
G=D_{25}+E_{13}+L_{25}P_{13}.
$$

The exact transferred differential removes the bottom and top of initial tensor support $[16,22]$, leaving support inside $[17,21]$. Thus mere strong25 existence would give GCW38 and its generic full-coefficient and RC consequences under the accepted bridge.

This uses old25/aux13, not old13/aux25. It does not prove an actual cubic isomorphism on strong25. The input required for this role-exchanged construction is therefore only strong25 existence, while the surviving branch of the original accepted old seed bank requires both strong25 and its additional cubic isomorphism.

## Tiny zero-form scope

The six-branch table concerns accepted nonzero old quintics with $n\ge q=5$. A zero old form on three variables has the bottom-zero depth-one module, but its singleton condition requires strong35. Independently, the hypothetical strong35 critical degree-fifteen alternating quotient has dimension

$$
\binom{35}{15}-\binom{35}{10}+\binom{35}{5}-\binom{35}{0}
=3,247,943,160-183,579,396+324,632-1
=3,064,688,395,
$$

which is odd. The incoming alternating sum is forced by lower exactness exactly as above. Thus the ancillary $3+35$ branch also fails.

On one variable the old quintic and old quadratic are both zero, so the construction is simply a spectator of a quintic on 37 variables. GCW38 would require its support inside $[17,20]$, precisely the unproved strong37 condition. This is outside the accepted nonzero old seed bank and supplies no established construction.

## Main-source readback verdict

The complete main source at the hash in this report's header is consistent with the independently derived criterion and literal arithmetic above. The incoming ranks, both quotient dimensions at $s=25$, the conditional strong25 profile, the five family exclusions, the openness extension, the role-exchanged sufficient construction, and the ancillary tiny-seed scope all check out. No transcription or mathematical scope issue was found. No source change is requested.

This contribution adds no RC dimension, does not construct strong25, and does not turn even quotient dimension into a rank certificate. The separate fresh whole-source reviewer must assess the assembled source independently of this contributor's derivation.
