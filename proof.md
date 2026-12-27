# Two disjoint families of periodic orbits at an exact Hénon–Heiles energy

**Mamdouh Alramadan · XTAM Inc.**  
Physics Commons · OpenPhysics Problem 30 · Post-benchmark contribution

## Statement

Consider the standard Hamiltonian
$$
H=\tfrac12(p_x^2+p_y^2+x^2+y^2)+x^2y-y^3/3
$$
at $E=11512563/250000000$. Let $P$ denote first return to $x=0$, $p_x>0$, with coordinates $(y,p_y)$ on the bounded component. Assuming the 201 dynamical coverings verified by the Problem 30 checker, the certificate gives

1. $h_{\rm top}(P)\geq\log\lambda>0.003474429521387210$ in natural units per return, where $\lambda>1$ solves $\lambda^{200}=1+\lambda$.
2. At least two distinct section orbits of each least period in
   $$\{199,200\}\ \cup\ \{199a+200b: a,b\text{ positive integers}\}.$$
   In particular, every integer $n\geq39801$ occurs as a least period in each of two disjoint families.

These statements concern a single energy. Period counts measure returns to the section. There is no estimate here of physical time, chaotic phase volume or the minimum possible energy for chaos.

## What the computer certifies

For each label $i$, the submitted region is the closed parallelogram $N_i=c_i+[-1,1]u_i+[-1,1]s_i$. The supplied arithmetic check reads the decimal strings as rationals. It checks nonsingularity, strict separation of all 19,900 pairs by projection, and positivity on each region of
$$p_x^2=2E-y^2-p_y^2+2y^3/3.$$
For the last check it uses the maximum absolute coordinates and the smallest $y$ of the enclosing rectangle, with $|y|<1$. It also checks the stronger sign fact
$$\max_{i,\,z\in N_i}p_y(z)<-0.00000042196.$$

The dynamical input is separate. The official checker verifies the one-return covering conditions for every edge in the certificate using validated integration. The static checks alone would not prove these relations. For the covering criterion and the closed-chain theorem see [Zgliczyński and Gidea, covering relations, Theorems 16 and 9](https://ww2.ii.uj.edu.pl/~zgliczyn/papers/wts/cov.pdf).

## From coverings to entropy

The graph has the 199 arrows $i\to i+1$ for $0\leq i<199$ and the two arrows $199\to0$ and $199\to1$. It is strongly connected. The two first-return paths at vertex 199 have lengths 200 and 199.

The closed-chain theorem supplies a periodic point following any closed walk with its prescribed return time. Because the regions are disjoint, the point's itinerary is unique. To see that the whole two-sided shift is realized, close each finite allowed word using strong connectivity and take a limit of the resulting periodic trajectories. Compactness of the finite union and continuity of the return map give a trajectory with the prescribed bi-infinite word. Equivalently, take the closure of these periodic trajectories on the section. Injectivity of $P$ gives a homeomorphism on this compact invariant set, and the separated regions give a continuous coding onto the graph shift. This argument allows additional transitions elsewhere.

With rows indexed by sources, the positive vector $v_i=\lambda^i$ satisfies $Av=\lambda v$ precisely when $1+\lambda=\lambda^{200}$. Irreducibility identifies this eigenvalue with the spectral radius. One can recover the entropy bound directly. The number of length-$m$ paths starting at vertex 0 is at least $\lambda^m/\max_i v_i$ by applying $A^m$ to $v$. Distinct paths separate by the positive minimum distance between different regions within $m+1$ iterates. This yields the stated lower bound by the separated-set definition of topological entropy.

The polynomial $x^{200}-x-1$ increases for $x\ge1$. Exact substitution brackets its root between 1.003480472348068452 and 1.003480472348068453. For $t=(x-1)/(x+1)$, summing $2\sum_{j=0}^4 t^{2j+1}/(2j+1)$ underestimates $\log x$ by at most $2t^{11}/(11(1-t^2))$. Rational arithmetic gives
$$0.003474429521387210<\log\lambda<0.003474429521387212.$$
The upper inequality bounds the graph entropy only. The return map may have greater entropy.

## Least periods

Call the short and long first-return paths $A$ and $B$. Each path alone gives a simple cycle. For $a,b\ge1$ repeat $A^aB^b$ cyclically. The choice of path is uniquely visible at each visit to 199. Any smaller period of the vertex itinerary would preserve visits to 199 and make the cyclic word in $A,B$ a proper power. That is impossible because there is exactly one cyclic transition from $A$ to $B$. Thus the vertex itinerary has least period $199a+200b$. The closed-chain point returns after this many iterates and cannot return earlier without repeating its itinerary.

For any $n\ge39801$, take the unique $b\in\{1,\ldots,199\}$ with $b\equiv n\pmod{199}$. Then $n-200b$ is a positive multiple of 199, so $a=(n-200b)/199$ works. At 39800 the only representations with nonnegative coefficients are pure repetitions. This limits the mixed-word argument and says nothing about other orbits of the system.

## A second family by reversibility

The transformation $(x,y,p_x,p_y)\mapsto(-x,y,p_x,-p_y)$ is time reversal composed with the spatial reflection in $x$. It preserves $H$ and maps the chosen section to itself. It induces $R(y,p_y)=(y,-p_y)$ and reverses the order of consecutive section crossings. In particular $RPR=P^{-1}$ on the invariant trajectories under consideration.

Reversing a periodic itinerary therefore produces another orbit with the same least period. All its section points have positive $p_y$, while all points of the original orbit have negative $p_y$. The two orbits are disjoint even after cyclic reindexing. This doubles the guaranteed orbit count at those periods. It does not double the entropy.

## Scope of the contribution

[Commons #243](https://github.com/OpenRSI-Foundation/physics-commons/issues/243) has the same two loop lengths. Its public certificate lies on the opposite side of $p_y=0$, so the same reasoning applies there too. [Commons #4016](https://github.com/OpenRSI-Foundation/physics-commons/issues/4016) reports a stronger least-period threshold and higher entropy at a different, higher energy. The improvement claimed here is the lower exact energy with verified coverings. The orbit count is an additional consequence at this energy, not a claim of a new covering theorem.
