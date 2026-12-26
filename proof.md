# Did the glass ever leave its state?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
*Proposed aging law and a partial theorem for review. Equal contributions.*

## 1. Microscopic persistence

Give each vertex $x$ of the $n$-dimensional hypercube an independent energy $-D_x$, where $D_x$ is exponential of mean one. Fix $1/2<\alpha<1$ and inverse temperature $\beta=1/\alpha$. Starting uniformly, run the continuous-time Metropolis walk $X$ with rate
$$
 q(x,y)=\min\{1,\exp[(D_y-D_x)/\alpha]\}
$$
to each single-spin neighbor $y$. Thus each spin is proposed at rate one. Rejected proposals do not count as jumps. Our observable is
$$
 P_n(t,s)=\Pr_D\{X\text{ makes no jump on }[tT,(t+s)T]\}
$$
for fixed $t,s>0$. The probability averages the initial state and walk at fixed disorder. The scale $T=T_n$ is deterministic, with
$$
 T\longrightarrow\infty,\qquad
 M=\frac{2^n}{nT^\alpha}\longrightarrow\infty . \tag{1}
$$

A glass can leave a state and come back before the second measurement. Such paths contribute to endpoint equality but not to $P_n$. Du, Carbone and Baity-Jesi [1] compare this observable with endpoint and basin correlations. Their rate with one proposal per unit time in total requires multiplying our times by $n$.

We propose a law based on **two** local conductances: one for starting an excursion and one for escaping. The two stay different even as the coordination number grows. We prove the law in a range including exponential observation times; the question concerns how early it holds.

\newpage

## 2. Question and partial theorem

Make a rooted tree. Give its root mark $+\infty$. Independently at each vertex generate its children's marks as a Poisson process on $(0,\infty)$ with intensity $\alpha z^{-1-\alpha}dz$. Give each edge the smaller of its endpoint marks as conductance. Let $S$ be the sum of conductances incident to the root and $C$ the effective conductance from the root to infinity, defined by wiring a generation and taking a limit.

Put
$$
 H_\alpha(r)=\frac{\sin(\pi\alpha)}{\pi}
 \int_0^{1/(1+r)} y^{\alpha-1}(1-y)^{-\alpha}\,dy.
$$
**Question.** For every sequence in (1), does the following convergence in probability over disorder hold for each fixed $t,s>0$?
$$
 P_n(t,s)\ \longrightarrow\
 \frac{\mathbb E[C^{1-\alpha} H_\alpha(sS/(tC))]}
      {\mathbb E[C^{1-\alpha}]} . \tag{2}
$$
The expectation uses the two marks on the **same** tree. In particular the question allows $T=\log n$ or $T=n^p$ for any fixed $p>0$.

**Partial theorem.** Equation (2) holds under (1) with the extra assumption
$$
 \frac{\log T}{(\log n)^2}\ \longrightarrow\infty . \tag{3}
$$
The right side is strictly between zero and $H_\alpha(s/t)$. The theorem does not assume renewal dynamics or any statement about the endpoint observable. We give a proof using a variational problem for the walk observed at an exponential time, followed by a separate step to recover deterministic ages.

The main scale restriction in this proof pays for disjoint neighborhoods out to a logarithmic number of spin flips. That restriction is not an assertion about the onset of aging.

\newpage

## 3. Scales and the random network

Let $V=2^n$ and
$$
 v_x=n^{-1/\alpha} e^{D_x/\alpha},\qquad u_x=v_x/T,
 \qquad c_{xy}=\min(v_x,v_y)\quad(x\sim y).
$$
Write $S_x=\sum_{y\sim x}c_{xy}$ and
$$
 L f(x)=\sum_{y\sim x}c_{xy}(f(x)-f(y)),\qquad
 \mathcal E(f)=\sum_{\{x,y\}:x\sim y} c_{xy}(f(x)-f(y))^2 .
$$
The sum is over unordered edges. The generator on observation time is $G=-u^{-1}L$ (diagonal division). Conditional on being at $x$ at age $tT$, persistence has probability $\exp(-sS_x/u_x)$.

For $b\ge n^{-1/\alpha}$ one has $\Pr(v_x>b)=b^{-\alpha}/n$. In particular the expected empirical measure of $u_x$, with counts divided by $M$, is
$$
 \mu(du)=\alpha u^{-1-\alpha}\,du
$$
above the scaled lower cutoff and zero below. Roots with $u$ of order one occur about $M$ times.

Uniformly in the central mark, $S_x$ is bounded by the sum of the $n$ independent neighboring marks. A union bound above $b$ and a truncated first moment below $b$ give
$$
 \Pr(S_x>b\mid u_x)\le \min(1,K b^{-\alpha}) \tag{4}
$$
for a constant $K$. The same bound holds for $S$. We will use $\mathbb E[\min(S_x,\lambda u_x)\mid u_x]\le K_\lambda u_x^{1-\alpha}$ for $u_x\ge1$. Its integral against $\mu$ at infinity is finite precisely in the range needed here, $\alpha>1/2$. No finite mean for the untruncated $S$ is assumed.

\newpage

## 4. Conductance on the infinite tree

Each vertex has finite incident sum almost surely by Poisson integration below one and finite count above one. Write $C_r$ for the root conductance to generation $r$, with potential zero there, and $R_r=1/C_r$. At an interior vertex, a branch with first edge $c$ and downstream conductance $d$ contributes $cd/(c+d)$, using $d=\infty$ at the boundary. Sum branches in parallel. These recursions apply also to countably many branches by summability. The flow minimizing unit-current energy splits in proportion to branch conductances by Cauchy–Schwarz; its energy is $R_r$. This gives existence by finite-depth recursion and also proves the Dirichlet characterization with potentials in $[0,1]$.

$C_r$ decreases to $C$. For small $b>0$, keeping only children of mark at least $b$ gives a Poisson offspring law with mean $b^{-\alpha}$. The probability of a full binary subtree of depth $r$ is bounded below by $1/2$ uniformly in $r$: use induction with the probability of at least two successes from a Poisson mean $b^{-\alpha}/2$. Finite branching gives an infinite such tree with positive probability. Its unit flow splitting equally at every fork has finite energy. Among the infinitely many root children, some almost surely have such descendants. The first edge and the first two outgoing edges of a successful child may have smaller but positive conductance. Thus
$$
 0<C\le C_2<S<\infty\quad\text{almost surely}.
$$
Strictness holds since every downstream sum is finite. From (4), $\mathbb E C^{1-\alpha}$ is finite and positive.

There is almost surely no infinite ray of finite resistance. Otherwise marks eventually exceed a fixed large threshold $B$ along it. The descendants retained above $B$ have subcritical mean $B^{-\alpha}<1$, and there are only countably many possible starting vertices.

\newpage

## 5. Spreading the current

Let $p_i$ denote the terminal masses of the minimizing unit flow at generation $r$; $z_i$ are the corresponding vertex marks. Then almost surely
$$
 \sum_i p_i^2/z_i\to0,\qquad \sum_i p_i^2\to0 . \tag{5}
$$
Indeed, truncating the flow at $r-1$ costs at least $R_{r-1}$, so last-edge energy is at most $R_r-R_{r-1}\to0$; the last edge has conductance at most $z_i$. If some $p_i\ge\epsilon>0$ at arbitrarily large depths then all currents on that path are at least $\epsilon$. Its resistance is at most $1/(C\epsilon^2)$. Paths of bounded resistance form a finitely branching subtree, since every edge used must have conductance bounded below. Arbitrary depth would give a forbidden ray. Thus $\max p_i\to0$, which suffices for the second limit.

For fixed $r$, one can truncate the tree to finitely many children per vertex by retaining marks above small positive cutoffs at each level. As the cutoffs decrease to zero, finite-tree conductances increase to $C_r$ by the series and parallel recursion. The minimizing unit flows, extended by zero, converge in energy norm. In fact the squared distance to the full minimizer is the difference of the two resistances: the full minimizer is orthogonal in energy to their difference, by the voltage representation and zero net flow difference at the root. Telescoping against bounded voltages is justified by finite depth and unit mass through each cut.

At fixed depth the terminal currents thus converge coordinatewise and in total variation since they are nonnegative and sum to one. Their norms weighted by $1/z_i$ converge by the last-edge estimate on the difference. Hence both small quantities in (5) can be realized with arbitrarily high probability on a sufficiently deep but **finite** retained tree. Cutoffs at different levels need not be equal.

\newpage

## 6. Local convergence at a deep site

Condition on $u_x$ in a fixed compact subinterval of $(0,\infty)$ or fix its value there. For fixed $r$, let $C_{n,r}(x)$ be the conductance from $x$ to the wired Hamming sphere of radius $r$ in the ball. Uniformly in these central marks,
$$
 (S_x,C_{n,r}(x))\ \Rightarrow\ (S,C_r). \tag{6}
$$
We give the approximation details because the unweighted neighborhoods are not trees.

At level $j<r$ look at all neighbors one level farther from the root and retain those with mark above a fixed cutoff $b_{j+1}>0$. Explore by increasing levels. At fixed depth and cutoffs the retained exploration is tight in size. Indeed the number of outward paths passing the successive tests has expectation at most $\prod_{i\le j} b_i^{-\alpha}$ at level $j$, by distinct vertices along each path.

For any fixed size cap, the retained graph is an outward tree with probability tending to one. At a new level the sets to be tested are determined by past levels. Any two distinct parents have at most two common neighbors, so retaining any shared candidate has probability $O(1/n)$ in total under the cap. Also with probability tending to one no successful outward coordinate is repeated anywhere: only boundedly many earlier coordinates could be reused, and two distinct new vertices using a common coordinate cost $O(1/n)$ after summing over coordinates. For this last count, candidate tests for distinct vertices are independent.

Removing shared candidates changes the exploration with vanishing probability and leaves independent samples of size $n-O(1)$ per parent. The successful mark lists converge to independent Poisson lists above the cutoffs by the binomial limit with the exact Pareto conditional marks. The root mark tends to infinity. Removing the size cap gives convergence of the finite retained networks, including their flows whenever there is a surviving path. Distinct successful coordinates ensure there are no extra induced edges between retained vertices.

\newpage

## 7. The cost of omissions

The retained conductance is a lower bound for $C_{n,r}$. For the upper bound extend its minimizing unit-voltage potential by zero on omitted vertices. This costs at most the sum of omitted conductances incident to retained internal vertices, since the voltages lie in $[0,1]$.

Outward omitted edges lead to marks below the next cutoff. The expected sum for each parent, given the earlier levels, is at most $K b_{j+1}^{1-\alpha}$ by truncated integration. Multiply by the expected parent count of Section 6. Thus the cutoffs may be chosen successively, starting at the root, to make the total expectation arbitrarily small. Each cutoff can also be kept below any prescribed bound required for the limiting tree approximation. This first-level estimate bounds the missing contribution to $S_x$ as well.

Inward edges other than the parent edge require care. An inward neighbor obtained by deleting a coordinate from the path to a retained vertex may have failed a test earlier, or it may never have been examined. We must not count it as an independent fresh outward neighbor.

Reveal only the successes, their values and the tested sets. Conditional on this information, every omitted vertex is unexamined or has an independent original mark conditioned to be below a cutoff. In either case its upper tail at fixed $\epsilon>0$ is bounded by $\epsilon^{-\alpha}/n$. The retained structure depends only on this revealed information. There are a tight number of inward neighbors to consider and at most $r$ per retained vertex. Their omitted conductance therefore vanishes in probability. Combining these estimates proves (6), jointly with any fixed retained part used in the approximation.

\newpage

## 8. A flow out of a logarithmic ball

Fix $K_0>1/\alpha$ and $l=\lceil K_0\log_2 n\rceil$. We need a flow into many different endpoints, since the voltages there need not agree exactly. For any $0<c_0<c_1<\infty$ and tolerances $\xi,\gamma>0$, for all sufficiently large fixed $r$ and then sufficiently large $n$, except with conditional probability below $\gamma$, the following holds:
$$
 \begin{gathered}
 c_0\le C_{n,r}(x)\le c_1\ \Longrightarrow\
 \text{there is a unit flow in the ball of radius }r+l\\
 \text{from }x\text{ to its outer sphere, of energy }\le
 1/C_{n,r}(x)+\xi,\qquad \sum_y p_y^2\le2^{-l}.
 \end{gathered} \tag{7}
$$
Here $p_y$ are the new endpoint masses. The exceptional probability is uniform on compact central ranges as before.

Start with a finite retained tree of depth $r$. At each terminal vertex attempt a binary continuation of length $l$, using new marks at least $b>0$. For any prescribed small $p>0$, $b$ can be fixed so each terminal has failure probability at most $p$, conditional on the retained exploration with bounded size. The choice is independent of $r$.

Forbid all coordinates already used by the retained tree. At each extension vertex test the allowed outward coordinates, recruit at most $B_0$ successful children, and forbid **all** recruited sibling coordinates from that fork farther down each path. Different descendants of a fork remain distinct, since they retain different single members of this sibling set; distinct starting terminals retain different original coordinate sets. Thus the allowable child vertex sets of different active parents at a level are disjoint. The same argument prevents collisions at every later generation. At most a fixed number plus $B_0 l$ coordinates have been removed along a path.

\newpage

## 9. Energy of the continuation

At each extension parent there are at least $n/2$ independent trials of success probability $b^{-\alpha}/n$. Choose $B_0$ large so that $B_0$ trials of probability $1-p$ give at least two successes except with probability $p/2$. Next take $b$ small so the recruitment fails to reach $B_0$ with probability at most $p/2$, using the binomial limit. Induction on remaining depth gives the asserted full binary continuation probability. Independence for the induction follows by using exactly $\lfloor n/2\rfloor$ allowed candidates per parent and the disjointness just proved. All tests are beyond the original sphere and are fresh.

Delete the current to unsuccessful terminals. Their expected mass is at most $p$, so outside an event of probability $\sqrt p$ we retain at least $1-\sqrt p$. On the retained tree deletion of those paths only decreases currents and energy. At each successful terminal $i$ of original mark $z_i$, extend mass $p_i$ by equal binary splitting. The added energy is at most
$$
 \sum_i p_i^2(1/z_i+1/b).
$$
The first generation uses edges of conductance at least $\min(z_i,b)$ and later ones at least $b$; the squared mass halves at each step. Normalize the full flow by the retained mass. The energy factor is at most $(1-\sqrt p)^{-2}$ and the endpoint squared sum is at most $2^{-l}$.

First choose $p$ to control the failure probability and normalization loss for initial resistance at most $2/c_0$, then $b$. By (5) choose $r$ large to make the displayed cost small with high probability. At this fixed $r$ the pruning and convergence of Sections 5–7 make the finite retained resistance arbitrarily close to $1/C_{n,r}$ on the specified range, and transfer the terminal estimates with arbitrarily small probability loss. One may first cap the retained size with arbitrarily small additional loss, then take $n$ large. This proves (7).

\newpage

## 10. Many separated deep sites

Fix $0<\eta<R<\infty$. Call sites with $u\ge\eta$ deep, and sites with $\eta\le u\le R$ anchors. For $d=r+l$ the number of vertices within distance $2d+2$ is at most
$$
 B_n=\exp(O((\log n)^2)).
$$
Condition (3) gives $B_n M/V=o(1)$. The expected number of deep sites having another deep site within this distance, divided by $M$, is at most $B_n(M/V)\eta^{-2\alpha}=o(1)$. Removing them gives isolated centers whose radius-$d$ balls neither meet nor have connecting edges.

**Empirical convergence.** For bounded continuous $F$,
$$
 \frac1M\sum_{x\ \mathrm{anchor}} F(u_x,S_x,C_{n,r}(x))
 \ \longrightarrow\
 \int_\eta^R \mathbb E F(u,S,C_r)\,\mu(du) \tag{8}
$$
in probability for fixed $r$. Expectations converge by (6). The variance is $O(1/M+B_n/V)$: disjoint neighborhoods use independent marks; distinct nearby sites both need central marks in range, costing $O((M/V)^2)$. This argument applies to bounded local functions even without a limiting expectation, giving concentration about their finite means. The isolation deletion costs $o_{\Pr}(1)$ in (8).

Consequently, for arbitrary prescribed small fractions, one can retain all but that fraction (in units of $M$) of the anchors with $c_0\le C_{n,r}\le c_1$ and witnesses (7), with probability tending to one. Take $c_0$ small and $c_1$ large using $C\le C_r\le S$, then take $r$ large followed by $n$ large. The witness failure event can be taken to be the failure of existence, measurable in the ball, so the same variance bound applies. Isolation can be imposed last. We use this procedure with fixed tolerances before decreasing them.

\newpage

## 11. A common reference voltage

For any real function $f$, write $\bar f=V^{-1}\sum f(x)$. The ordinary unweighted cube Laplacian has first positive eigenvalue two, by the product basis of spin monomials. Since $c_{xy}\ge n^{-1/\alpha}$,
$$
 \sum_x |f(x)-\bar f|^2\le \tfrac12 n^{1/\alpha}\mathcal E(f).
$$
At the retained centers let $m_x$ be the average of $f$ at the flow endpoints with weights $p_y$. By disjointness and (7),
$$
 \sum_x |m_x-\bar f|^2
 \le \tfrac12\,2^{-l} n^{1/\alpha}\mathcal E(f)=o(1)\mathcal E(f). \tag{9}
$$
The left sum here and in the next inequality uses only retained centers. Telescoping along the flow and applying weighted Cauchy–Schwarz inside disjoint balls gives
$$
 \sum_x \frac{|f(x)-m_x|^2}{1/C_{n,r}(x)+\xi}
 \le\mathcal E(f). \tag{10}
$$
All three bounds are simultaneous for every $f$; in particular the voltage can depend on the entire environment.

Once, take anchors with $1\le u\le2$ and retain at least $\kappa M$ good centers for a fixed $\kappa>0$, using Section 10. Decomposing $\bar f$ as $\bar f-m_x+m_x-f(x)+f(x)$ and summing squares proves, with probability tending to one,
$$
 |\bar f|^2\le K\,\frac{\mathcal E(f)+\sum_x u_x f(x)^2}{M}, \tag{11}
$$
where the numerator uses all sites and $K$ is deterministic. This estimate is what will permit a return to fixed observation times despite the large number of shallow starting states.

\newpage

## 12. Resolvent energy

Let $0\le h(u,S)\le1$ be continuous with compact support in the first variable inside $(0,\infty)$, and put $h_x=h(u_x,S_x)$. For fixed $\lambda>0$ minimize
$$
 J(f)=\frac1M\left(\mathcal E(f)+\lambda\sum_x u_x(f(x)-h_x)^2\right).
$$
The unique minimizer $f_n$ lies in $[0,1]$ by clipping. Its equation is $(\lambda-G) f_n=\lambda h$, so $\bar f_n$ is the expected reward starting uniformly and observed at an independent exponential age of rate $\lambda$ in units of $T$. Also $J(f_n)=O_{\Pr}(1)$ by comparison with zero and the bounded range of $u$ on the support.

Write
$$
 w_\lambda(u,c)=\frac{\lambda u c}{\lambda u+c},
 \qquad
 \Phi(b)=\int_0^\infty
 \mathbb E\big[w_\lambda(u,C)(b-h(u,S))^2\big]\,\mu(du).
$$
This quadratic is finite by (4) and the bound $w_\lambda\le\lambda u$ near zero. It has a strictly positive quadratic coefficient. We will show that
$$
 \bar f_n\ \longrightarrow\
 b_\lambda=
 \frac{\int\mathbb E[w_\lambda(u,C)h(u,S)]\,\mu(du)}
      {\int\mathbb E[w_\lambda(u,C)]\,\mu(du)} \tag{12}
$$
in probability. The weight arises from the elementary minimum
$$
 \min_z\{c(z-b)^2+\lambda u(z-h)^2\}
       =w_\lambda(u,c)(b-h)^2.
$$
Here $c$ is a conductance for escaping, even though the reward for persistence will use the total conductance $S$.

\newpage

## 13. Lower and upper comparisons

**Lower.** Use (10) in $J(f_n)$ and keep only anchor penalties at retained centers. Minimize separately over each central value, taking $b=m_x$ and $c=C_{n,r}(x)/(1+\xi C_{n,r}(x))$. Replacing $m_x$ by $\bar f_n$ costs $o_{\Pr}(1)$ by (9), Cauchy–Schwarz, bounded energy per $M$ and $w_\lambda\le\lambda R$. Replacing the modified $c$ by $C_{n,r}(x)$ costs at most $\xi(\lambda R)^2$ per center since $1/w_\lambda=1/(\lambda u)+1/c$. Restoring omitted anchors costs at most $\lambda R$ per omission before dividing by $M$.

Equation (8) applies uniformly in $b\in[0,1]$ by expansion in the three coefficients of the quadratic. For the fixed compact interval one may make omissions and $\xi$ arbitrarily small and take $r$ arbitrarily large, so $C_r$ can be replaced in the integral by $C$ by dominated convergence. Then exhaust the $u$ axis using the integrability in Section 12. This gives
$$
 J(f_n)\ge \Phi(\bar f_n)-o_{\Pr}(1).
$$
Here and below one-sided notation means the probability of losing more than any fixed tolerance tends to zero.

**Upper on isolated anchors.** Fix $b\in[0,1]$, and an interval $[\eta,R]$ containing the support in the first variable. Use background voltage $b$. For every isolated anchor, set the value at the center to the scalar minimizer with $c=C_{n,r}(x)$ and interpolate harmonically to background on its radius-$r$ sphere. The values stay in $[0,1]$. The edge energy and central penalty then contribute exactly $w_\lambda(u_x,C_{n,r})(b-h_x)^2$. None of the other deep sites touch these modified regions. The remaining penalties and edges require tail estimates.

\newpage

## 14. Tails and identification of the average

At nonisolated anchors simply keep $b$. Their penalties divided by $M$ are $o_{\Pr}(1)$ at fixed cutoffs. For every $u_x>R$ choose between $b$ and $h_x$ as follows: switch to $h_x$ if $S_x<\lambda u_x$, otherwise keep $b$. Any new edge cost is at most its conductance, and each changed edge touches a switched vertex. There is no edge to a modified anchor ball. Thus the added penalties and energy at these extreme sites, even for adjacent sites, are at most
$$
 \frac1M\sum_{u_x>R}\min(S_x,\lambda u_x).
$$
By (4) the expectation is bounded by a constant times
$\int_R^\infty u^{1-\alpha}\mu(du)=O(R^{1-2\alpha})$. For $u_x<\eta$ anywhere, even inside interpolation balls, the penalties cost at most $\lambda\sum_{u_x<\eta}u_x/M$ with expectation $O(\eta^{1-\alpha})$.

The isolated-anchor contribution is bounded above by summing the nonnegative formula over all anchors. By (8) it converges at fixed cutoffs and $r$ to the truncated integral with $C_r$. Let $r$ increase, then take $\eta$ small and $R$ large. Markov's inequality on the two tails gives $J(f_n)\le \Phi(b)+o_{\Pr}(1)$, since $f_n$ minimizes. Using $b=b_\lambda$ and the lower bound in Section 13 proves (12) by strict quadratic growth.

This step does not replace $S_x$ with an independent copy of the escape conductance. The same local landscape controls how long the walk stays on its first visit and how many times it returns. Formula (8) is used for their joint distribution.

\newpage

## 15. Recovering deterministic ages

Use the inner product with masses $\pi_x=u_x/M$, not necessarily normalized. The operator $A=-G$ is self-adjoint and nonnegative, with quadratic form $\mathcal E/M$. The density of the uniform starting law is $g_x=M/(V u_x)$. Equation (11) is exactly the high-probability bound
$$
 \|(1+A)^{-1/2}g\|_\pi\le\sqrt K
$$
by duality. In this inner product $\|h\|_\pi$ is bounded by a deterministic constant with probability tending to one, by compact support in $u$ and concentration of the anchor count. Therefore
$$
 H_n(t)=\langle g,e^{-tA}h\rangle_\pi
$$
takes values in $[0,1]$ and is equicontinuous on compact subintervals of $t>0$ on these events. Indeed the derivative is bounded there by $\sqrt K\|h\|_\pi$ times
$\sup_{x\ge0} x\sqrt{1+x}\,e^{-tx}$.

Its exponential-age averages converge in probability to (12). To see why these determine the fixed-age limit, take any subsequence and extract one on which (11), the reward norm bound and convergence of all positive rational rate averages hold almost surely eventually or in the limit, respectively. This follows by a diagonal choice with summable failure probabilities. Each further locally uniform limit on $t>0$ has the prescribed averages by dominated convergence, hence agrees with every other such limit by continuity in rate and uniqueness of Laplace transforms. Compactness on time intervals gives convergence in probability at every fixed positive age once the continuous inverse is identified.

For this inversion let $Z=\mathbb E C^{1-\alpha}$. The denominator of (12) is
$$
 \frac{\alpha\pi}{\sin(\pi\alpha)}\,\lambda^\alpha Z
$$
by setting $u=Cv/\lambda$ and evaluating the beta integral.

\newpage

## 16. The distribution seen by the walk

Divide (12) by $\lambda$ for the ordinary Laplace transform. Apart from the constant and the reward, the integrand becomes
$$
 \lambda^{-\alpha}\,\frac{C}{\lambda+C/u}.
$$
Convolution gives the following limiting expectation at time $t$:
$$
 \mathcal L_t h=
 \frac{\sin(\pi\alpha)}{\alpha\pi Z\Gamma(\alpha)}
 \int_0^\infty\mathbb E\!\left[
 h(u,S) C\int_0^t y^{\alpha-1}e^{-(t-y)C/u}\,dy
 \right]\mu(du). \tag{13}
$$
All terms are nonnegative. Its total mass is one: set $h=1$ and use
$$
 \int_0^\infty u^{-1-\alpha}e^{-A/u}\,du=\Gamma(\alpha)A^{-\alpha}
 \quad(A>0)
$$
followed by the beta integral. It is continuous in $t>0$ for bounded continuous rewards by rescaling $y=t v$, $u=t w$, since the rescaled measure no longer depends on $t$. Thus it is the continuous inverse required by Section 15.

The support restriction in the first variable can now be removed. Multiply a bounded continuous $[0,1]$-valued reward by continuous compact cutoffs increasing to one on $u>0$. The difference of finite-system expectations is at most one minus the expectation of the cutoff alone. The latter expectation converges to its value in (13), which increases to one. This proves the convergence in probability for the original reward as well.

In particular (13) describes the joint observation of the rescaled central weight and the total outward conductance. The local conductance bias is a result of sampling at a physical time. Choosing a uniformly random deep site instead would not implement this bias.

\newpage

## 17. The return correction

Insert $h(u,S)=e^{-sS/u}$ in (13), as dictated by Section 3. Integration over $u$ gives
$$
 \frac{\sin(\pi\alpha)}{\pi Z}
 \mathbb E\left[
 C^{1-\alpha}\int_0^t
       y^{\alpha-1}(t-y+s S/C)^{-\alpha}\,dy
 \right].
$$
Rescaling by $t+s S/C$ proves (2) under (3). Because $S/C>1$ almost surely and $H_\alpha$ decreases strictly, this is strictly below the uncorrected arcsine prediction and strictly positive.

For the limiting function $F_\alpha(r)$ on the right of (2), $r=s/t$, the two ends give further checks:
$$
 \begin{aligned}
 1-F_\alpha(r)
 &\sim \frac{\sin(\pi\alpha)}{\pi(1-\alpha)}
 \frac{\mathbb E S^{1-\alpha}}{Z}\,r^{1-\alpha}
 &&(r\downarrow0),\\
 F_\alpha(r)
 &\sim \frac{\sin(\pi\alpha)}{\pi\alpha}
 \frac{\mathbb E[C S^{-\alpha}]}{Z}\,r^{-\alpha}
 &&(r\to\infty).
 \end{aligned}
$$
Indeed the corresponding asymptotics for $H_\alpha$ follow immediately from its defining integral, and the normalized scalar ratios are bounded over positive arguments. Domination uses (4) and $C\le S$. These are successive limits, after the large-system limit at fixed $r$. They need not describe lags varying with system size.

The conductance ratio also has a direct finite-network meaning. In the jump chain on a ball, the probability, upon departing its center, of hitting the wired sphere before returning is the conductance to that sphere divided by the total conductance there at the center. This follows by evaluating the unit-voltage current at the root using the hitting-probability harmonic extension.

\newpage

## 18. Tests and the unresolved scale

The proof uses no simulation. We include small checks of the normalizations and separate derivations of the transforms.

**Finite walks.** The script **cube.py** constructs the row generator directly from depths. It separately constructs the symmetric conductance matrix using scaled weights and binary adjacency. A direct matrix exponential followed by the no-departure reward agrees with a Poisson mixture of proposals that explicitly includes rejections. An exponential-age resolvent solve agrees with geometric mixing of the proposal chain. The maximum absolute differences in 32 trials were below $2\cdot10^{-15}$ on the tested machine. Changing the rate by a factor $n$ or $1/n$ failed the comparison. In these trials the probability of endpoint agreement exceeded no-jump persistence by between 0.0088 and 0.180.

**Local networks and transforms.** The script also compares series and parallel reduction of finite marked trees with the inverse wired Laplacian and a return probability calculation. These small truncations test identities, not accuracy of an infinite-tree approximation. The separate **transform.py** checks (13) after inserting the persistence reward by averaging the beta formula over an exponential age and comparing with direct integration of (12). It uses finite joint mark laws, which test the inversion without sampling a tree.

**What remains.** Condition (1) alone still guarantees many sites on the observation scale and a diverging weight at a typical such site in the local units. It does not justify discarding centers with overlapping logarithmic neighborhoods by the volume argument in Section 10. Even many polynomial scales are much smaller than the cost of this estimate. One needs a replacement for the separated-flow comparisons, or a mechanism changing (2). Agreement of endpoint correlations alone would not answer the question. No claim about the range $\alpha\le1/2$ is intended.

\newpage

## 19. Background and references

[1] X. Du, M. R. Carbone and M. Baity-Jesi, [Beyond Activation: The Emergence of Trap-Model Aging in Random Energy Models](https://arxiv.org/abs/2612.29154v1), especially Sections III–V and Figure 6. Their comparison of microscopic persistence, basin persistence and endpoint agreement motivates the question. We formulate (2) here.

[2] M. R. Carbone and M. Baity-Jesi, [Competition between Barrier- and Entropy-Driven Activation in Glasses](https://arxiv.org/abs/2201.01208). With critical inverse temperature one our range is $1<\beta<2$. The energetic and entropic descriptions motivate testing the scale dependence of a microscopic observable.

[3] V. Gayrard, [Aging in Metropolis dynamics of the REM: a proof](https://arxiv.org/abs/1602.06081v1), equation (1.8) and Theorem 1.1. This is endpoint equality in the **Gaussian** REM. The law studied here uses exponential depths and forbids even departures followed by immediate returns.

[4] M. Jara, C. Landim and A. Teixeira, [Universality of trap models in the ergodic time scale](https://arxiv.org/abs/1208.5675v1). Their underlying simple random walk chooses neighbors uniformly. Here the jump probabilities as well as the holding rates depend on the neighboring landscape.

[5] S. C. Bezerra, L. R. G. Fontes, R. J. Gava, V. Gayrard and P. Mathieu, [Scaling limits and aging for asymmetric trap models on the complete graph and K processes](https://arxiv.org/abs/1202.4101v2). The present graph and local Metropolis rule are different.

The proof above is independent of the aging theorems in these references. We did not find the all-scales formula (2) established or refuted in the sources checked. See the guide for search scope and numerical reproduction.
