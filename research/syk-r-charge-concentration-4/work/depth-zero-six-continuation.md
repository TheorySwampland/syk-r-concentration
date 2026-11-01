# Depth zero label six completion

The full generic actual-net injection theorem on $M_{0,6}$ is complete for every physical $h\ge5$, pending independent review. There is no coefficient-rank restriction. The [entry](../ENTRY.md) was read in full, including after the context reset. No finite physical-parameter enumeration or numerical exterior-rank certificate was used.

## Durable result

* [depth-zero-six-injection.md](depth-zero-six-injection.md) states the complete theorem and its physical multiplicity: $(M_{0,6})_2\to(M_{0,6})_4$, with both body pieces of dimension fifteen and symplectic type $(h-5,6,0)$.
* [depth-zero-six-spectrum.md](depth-zero-six-spectrum.md) retains every stable block and representation boundary. The exact matched kernel consists of multiplicity-one odd roots of $t-2H-6$ and even roots of $Q=t^2-(4H+14)t+2H^2+44H+24$. The only exceptional boundary is $n=32,T=30$.
* [depth-zero-six-normal.md](depth-zero-six-normal.md) proves that the full actual spin-two self-normal is nonzero on every stable root. With $N=n(n+2)=4H$, its odd core reduces to $-4T(T-5)(T-2)(T+1)(T+3)(T+6)$; its even core reduces to $-2T(T-4)(T-3)(T+1)(T+4)(T+5)(5N-6t+12)$.
* On the even roots, the last factors have product $-8H(H-12)<0$ for $H\ge30$, so neither vanishes. The complete boundary normal is separately nonzero.
* All candidate root spins exceed four and are pairwise separated by more than two. The actual spin-two normal has no cross-root blocks. One common quadrupole direction therefore repairs the full matched kernel.

The full source quotient and all target relation multiples are realized by $\operatorname{Sym}^4 H_{\rm old}\otimes\operatorname{Sym}^2H_{\rm new}$ and its factor exchange, with body spins one, two, and three. All computations use this actual fifteen-dimensional body and the complete exterior auxiliary summands.

## Exact implementation

The matched implementation and artifacts are [depth_zero_six_spectrum.py](depth_zero_six_spectrum.py), [odd matched data](depth-zero-six-odd.json), and [even matched data](depth-zero-six-even.json). The boundary implementation and artifact are [depth_zero_six_boundary.py](depth_zero_six_boundary.py) and [depth-zero-six-boundary.json](depth-zero-six-boundary.json).

The stable literal axial jets are computed in [depth_zero_six_axial.py](depth_zero_six_axial.py), with complete [odd axial data](depth-zero-six-odd-axial.json) and [even axial data](depth-zero-six-even-axial.json). Clearing common row denominators and applying dual-number polynomial Bareiss elimination over $\mathbb Q[n,T]$ avoids rational-function gcd swell. Both original determinant recovery assertions passed. The [small normal certificate](depth_zero_six_normal_certificate.py) checks the exact core reductions against the saved actual derivatives, with [complete output](depth-zero-six-normal-certificate.json).

All symbolic processes are terminal; the coordinated heavy computation slot is free. The earlier failed rational determinant route is superseded by polynomial fraction-free elimination and should not be restarted. Completed processes include odd axial session 80817 and even axial session 52162.

## Scope

This completes the last physical relative-degree-two channel. For $h=4$, $M_{0,6}$ is absent because $a=h-5<0$; together with the other complete channels, the common-open raw-kernel ideal-cube consequence extends to odd $q\ge9$.

This is a theorem about the literal raw second compound. Full eta, its primitive correction, incoming image, spectator contribution, higher body channels, and the original all-$q$, all-$N$ RC theorem remain outside this result. The parent research thread owns the overall ideal-cube integration and subsequent direction.
