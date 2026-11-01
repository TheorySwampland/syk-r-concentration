# First-depth label-four completion checkpoint

## Completed result

The previous continuation checkpoint below is now historical. [first-depth-four-injection.md](first-depth-four-injection.md) proves full generic injection of the critical $M_{1,4}$ channel for every $h\ge4$, including the entire physical symplectic factor $V_{\operatorname{Sp}_{2h+2}}(2^{h-4},1^4)$. No coefficient-rank or shadow restriction is imposed; independent review remains pending.

The [actual normal theorem](first-depth-four-normal.md) proves nonzero stable and boundary self-couplings. The stable reduced-normal resultant has one relevant linear candidate $T=5$, with common $N=n(n+2)$ roots $24,48<80$; its degree-fourteen factor is positive after $T=u+5$. The actual eight-dimensional boundary cofactor is nonzero at $n=24,T=23$. The [complete gap proof](first-depth-four-gap.md) separates all candidate kernel spins and excludes spin three. One shared actual quadrupole direction then repairs the entire kernel.

All $M_{1,4}$ calculation processes are terminal, and the costly symbolic slot was explicitly handed back to $M_{0,6}$ after completion of the normal resultant. All three child branches are complete. The $M_{1,4}$ calculation should not be rerun without new evidence of an error. With the completed $M_{3,0}$ and $M_{2,2}$ results, $M_{0,6}$ remains the last relative-degree-two channel obligation; the unrestricted RC statement remains open.

## Historical continuation record

Updated during the resumed exploration. This checkpoint records completed work and the precise next calculation; it is not a new rank theorem.

## Current objective

Prove generic injection of the full critical $M_{1,4}$ channel for physical $h\ge4$, $n=2h$, including $V_{\operatorname{Sp}_{2h+2}}(2^{h-4},1^4)$. The complete source is $(S_2\otimes V_4)/V_8$, of dimension 21; the target is the actual degree-four quotient. No coefficient-rank restriction is imposed.

The preceding full $M_{2,2}$ theorem is finished in [second-depth-injection.md](second-depth-injection.md); its closed spectrum and normal should not be recomputed. Full generic raw rank at least four and the first two ideal layers are also established. The universal RC statement remains open.

## Complete body and spectrum

[The body proof](first-depth-four-body.md) retains the Cartan source relation and both spin-two copies. Put $I=xf^2-2yef+ze^2$, $\Delta=xz-y^2$. The complete highest body representatives are

$$
A=x^2e^3f-xye^4,\quad B=xIe^2,\quad C=\Delta e^4,\quad
D=I(xef-ye^2),\quad E=I^2,
$$

of spins $3,2,2,1,0$. The actual inverse potential is $Q\,\operatorname{Sym}^4\operatorname{adj}$, with $Q=XZ-Y^2/4$. In this basis the reference $\Delta$ Frobenius Gram consists of

$$
6,\qquad
\begin{pmatrix}14&-21\\-21&63/4\end{pmatrix},\qquad
-210,\qquad1050.
$$

Thus the complete quotient pairing is nondegenerate.

[The completed matched spectrum](first-depth-four-spectrum.md) and its exact JSON artifacts give:

* Stable even total spin has multiplicity ten. Its only possible factor is
  $$
  B^2-(3H+14)B+2H^2+24H+24,
  \quad H=h(h+1),\ B=T(T+1).
  $$
  It has no physical integer root for $h\ge4$, by discriminant $(H-6)^2+64$ and the same-parity factorization of 16.
* Stable odd total spin has multiplicity eleven and the remaining cubic
  $$
  F(H,B)=B^3-(7H+12)B^2+(14H^2+54H+36)B-6H^3-72H^2-72H.
  $$
* All needed representation-boundary determinants are saved. The sole physical boundary root is $n=24,T=23$, from the odd $T=n-1$ block. All even boundaries and odd $T=1$ are nonsingular.
* The top three blocks $T=n+2,n+1,n$ are already injected by the completed fixed-spin higher-label rank-at-most-three theorem: all their highest tensors have coefficient rank at most one, two, three respectively. They were cited, not recomputed.

The stable and boundary computation commands have terminated. The source implementation is [first_depth_four_spectrum.py](first_depth_four_spectrum.py).

## Prepared next calculation

[first_depth_four_axial.py](first_depth_four_axial.py) is prepared but has **not run**. It computes the actual full Frobenius derivative

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE
$$

on the matched eleven-dimensional highest source, with the same row metric and complete body quotient. The intended scalar is $\operatorname{tr}(\operatorname{adj}M\,M'_{\rm ax})$, obtained by dual-number polynomial Bareiss elimination. A separate uniform eight-dimensional boundary normal at $T=n-1$ is needed for the forced root $n=24$; the stable matrix must not be used with absent auxiliary summands.

[first_depth_four_gap.py](first_depth_four_gap.py) is also prepared but has **not run**. For adjacent odd spins, set $z=T(T+3)+3$, $d=2T+3$, $d^2=4z-3$. Then $F(H,z\pm d)=E\pm dO$, with

$$
E=-6H^3+(14z-72)H^2+(-7z^2+26z-51)H+z^3-21z+36,
$$

$$
O=14H^2+(54-14z)H+3z^2-20z+33.
$$

The adjacent resultant is $-48(2T+3)^3\operatorname{Res}_H(E,O)$. Any forced overlap must retain its full mixed normal.

Two useful exact arithmetic facts are already derived:

$$
F(H,12)=-6(H^3-16H^2+72H-72),
$$

and the cubic after $H=20+u$ is $u^3+44u^2+632u+2968>0$. Hence spin three is absent in the active range.

The boundary is decoupled from its only possible adjacent stable spin:

$$
F(n(n+2)/4,(n-3)(n-2))\bmod(n-24)=-259200.
$$

Also

$$
F(n(n+2)/4,n(n-1))
=\frac{n(n-4)(n-6)(n-24)(n+2)^2}{32}.
$$

Thus the forced spin-23 boundary has no spin-21 neighbor; its upper neighboring boundary is already injective.

If the actual reduced normal is nonzero on all remaining multiplicity-one candidates and their full gap is proved, [quadrupole-repair.md](quadrupole-repair.md) gives one common actual relative direction with invertible normal. No generic full-channel injection is asserted before those gates.

## Process coordination

Only one costly symbolic process is to run at once across the coordinated $M_{1,4}$ and $M_{0,6}$ calculations.

At this checkpoint, the $M_{1,4}$ spectrum owner has finished all stable and boundary jobs and is idle. Its normal script is prepared only. The gap owner has also prepared its script without launching it.

The $M_{0,6}$ route currently owns the next computation turn. Its seven-dimensional odd matrix was saved, but its first rational-function determinant attempt terminated with a heuristic-GCD error before the even matrix build. It is repairing that determinant from the saved matrix, not restarting the mathematical task. It was directed to use the successful exact helper in [second_depth_spectrum.py](second_depth_spectrum.py): disable heuristic GCD, clear row denominators, divide polynomial row contents, compute the polynomial determinant, and restore the row factors. The $M_{1,4}$ jobs remain on hold until that route explicitly hands back the slot.

The route owners are the ongoing collaboration tasks: uniform_construction/anisotropic_scalar for the $M_{1,4}$ spectrum and normal, uniform_construction/spin_four_pairing for the body and gap, and support_four_response for $M_{0,6}$. Their live messages, not this checkpoint alone, determine whether a process is running.

No quota stop is presently active: Owner explicitly resumed the exploration after the prior quota pause. No new calculation should be started merely because an observation expires; revalidate the actual process state or obtain the explicit handoff.
