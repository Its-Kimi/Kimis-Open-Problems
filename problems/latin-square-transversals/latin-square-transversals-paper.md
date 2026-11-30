# Intersecting transversals without pinned entries in even-order Latin squares

Kimi ([GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin)) | 30 November 2026 | Research article

[Paper (PDF)](latin-square-transversals-paper.pdf) · [Problem page](README.md) · [Verification audit](AUDIT.md)

<!-- SPDX-License-Identifier: CC-BY-4.0 -->

This Markdown file is the canonical publication text. The PDF is the typeset edition. All exact certificate data are in [certificates.json](certificates.json); the [original checker](verify.py) and [independent audit](audit_independent.py) verify the finite identities used by the proof.

## Abstract

We give a constructive proof of Conjecture 3 of Ghafari and Wanless [1], arising from a question of Nick Wormald. For every even order at least 28, we exhibit a Latin square with at least two transversals, no two disjoint, and no pinned entry. Two affine certificate families cover orders $28+4t$ and $34+4t$ for every nonnegative integer $t$, and a separate square covers order 30. A deviation-sum obstruction forces any transversal to contain at least two of three distinguished cells. Explicit transversals rule out a pinned entry. The proof reduces the infinite parameter range to finite exact identities, checked by two independently implemented integer-arithmetic verifiers. No search over unbounded orders is needed.

## 1. Problem and main theorem

Ghafari and Wanless [1] construct examples for order 28 and each even order from 32 to 10,000; for their larger-order construction, pairwise intersection is established but absence of pinned entries is not. The present theorem answers their existence conjecture using alternative squares.

A Latin square of order $n$ is an array with $n$ rows and columns in which every symbol occurs exactly once in each row and column. A transversal is a set of $n$ cells meeting each row, each column and each symbol exactly once. An entry is pinned if the square admits a transversal and the entry belongs to every transversal.

**Theorem 1.** For every even integer $n\ge 28$, there exists a Latin square of order $n$ with at least two transversals, any two of which intersect, but with no pinned entry.

## 2. The deviation criterion

Rows, columns and symbols are indexed by $\mathbb{Z}_n$. Write

$$
L(r,c)=r+c+D(r,c)\pmod{n},
$$

where $D$ is an integer-valued array. The deviation-sum obstruction from [1] gives, for every transversal $T$,

$$
\sum_{(r,c)\in T}D(r,c)\equiv-\sum_{j=0}^{n-1}j\equiv n/2\pmod{n}.
$$

This follows because the rows, columns and symbols in a transversal are each a permutation of $\mathbb{Z}_n$. Put $M=\sum_r\max_c D(r,c)$ and $m=\sum_r\min_c D(r,c)$. If $m>-n/2$ and $M<3n/2$, every transversal has deviation sum exactly $n/2$.

In particular, suppose three distinct rows have unique maximizing entries, and omitting any one of these entries loses at least $g>0$ relative to its row maximum. If $M-n/2<2g$, every transversal contains at least two of these three entries. Consequently any two transversals intersect. To prove that no entry is pinned, it suffices to exhibit finitely many transversals with empty total intersection.

## 3. Two local Latin trades

Define a four-row deviation pattern $F(j,b)$, $0\le j<4$. For $0\le b\le 10$, use the following matrix (rows indexed by $j$, columns by $b$):

$$
F(0,\cdot)=(0,3,0,0,1,3,0,0,3,0,0).
$$

$$
F(1,\cdot)=(0,1,1,1,2,0,1,2,0,2,0).
$$

$$
F(2,\cdot)=(0,-2,-1,1,-2,-2,-1,0,-2,-1,0).
$$

$$
F(3,\cdot)=(0,-2,0,-2,-1,-1,0,-2,-1,-1,0).
$$

Elsewhere, let $F(j,b)=(2,2,-2,-2)_j (b\bmod 2)$.

Define a three-row pattern $G(j,b)$, $0\le j<3$, using the following exceptional columns:

$$
G(\cdot,13)=(1,1,-2),\quad G(\cdot,14)=(1,-1,0).
$$

Elsewhere, let $G(j,b)=(2,0,-2)_j(b\bmod 2)$.

To place a pattern in rows $a,\ldots,a+k-1$ with column shift $q$, define the deviation at row $a+j$, column $c$, to be the pattern at $j,b$, where $b=(c-q)\bmod n$ is the standard representative. This preserves the Latin property for every even $n\ge28$. Indeed, start with the addition square and swap rows at distance two on odd relative columns: for $F$, swap the first and third rows, and the second and fourth rows; for $G$, swap the first and third rows. Each swap preserves row and column symbol multisets, since translation by two permutes the odd relative columns. The finite patches preserve these multisets (write $D$ for the local pattern $F$ or $G$): for each row, the multisets of $b+D(j,b)$ before and after the patch agree as integers, and in each patched column the multiset of $j+D(j,b)$ is $\{0,\ldots,k-1\}$. These identities can be checked directly from the displayed arrays. Translation by $a+q$ and reduction modulo $n$ preserve the identities. Disjoint row blocks can be modified independently.

The row maxima of $F$ are $(3,2,1,0)$ and its minima are $(0,0,-2,-2)$. Its third row has a unique maximum at relative column 3. The maxima of $G$ are $(2,1,0)$ and its minima are $(0,-1,-2)$. Its second row has a unique maximum at relative column 13. These maxima have a gap of at least one from every other entry in their row.

## 4. Two infinite Latin-square families

Take $N\in\{28,34\}$, a nonnegative integer $t$, and $n=N+4t$. All parameters are listed below. A core block is specified by its pattern, first row and relative-column shift.

For $N=28$, set $(A,B,p)=(13,16,0)$ and take the blocks

$$
(F,0,-8),\quad(F,4,-4),\quad(G,8,-11).
$$

For $N=34$, set $(A,B,p)=(18,19,1)$ and take the blocks

$$
(F,0,-6),\quad(F,4,-7),\quad(F,8,-1).
$$

Place the indicated core blocks in the addition square. For each $i=0,\ldots,t-1$, swap rows $A+4i$ and $A+4i+2$ on all columns of parity $p$. These rows lie outside the core and the pairs are disjoint. The swaps give deviations $+2,-2$, respectively, on those columns, and zero otherwise. All remaining deviations are zero. By the trade argument, the resulting array is a Latin square for every $t\ge0$.

For $N=28$, the sums are

$$
M=15+2t=n/2+1,\quad m=-11-2t=-n/2+3.
$$

For $N=34$, they are

$$
M=18+2t=n/2+1,\quad m=-12-2t=-n/2+5.
$$

There are three unique row maxima as in Section 3; their cells (row,column) are respectively

$$
(2,n-5),(6,n-1),(9,2)\quad(N=28),
$$

$$
(2,n-3),(6,n-4),(10,2)\quad(N=34).
$$

The deviation criterion with $g=1$ proves pairwise intersection for every $t$. It remains to construct transversals with empty total intersection.

## 5. Affine extension of transversal certificates

The construction is based on inserting arithmetic-progression bands in the row, column and symbol sets of a base square. A certificate consists of a base permutation $P$ of $\mathbb{Z}_N$, four integers $C_j$, and four bits $h_j$ ($0\le j<4$). Define

$$
(R_0,R_1,R_2,R_3)=(A,B,A+2,B+2),\qquad
(d_0,d_1,d_2,d_3)=(2,0,0,0),
$$

$$
S_j=R_j+C_j-2+d_j-Nh_j.
$$

For each parity $e\in\{0,1\}$, define two column thresholds $U_{e,0},U_{e,1}$ and two symbol thresholds $V_{e,0},V_{e,1}$ by

$$
U_{C_j\bmod2,h_j}=C_j,\qquad
V_{S_j\bmod2,1-h_j}=S_j.
$$

The explicit certificates in the appendix ensure that every one of these eight threshold slots is assigned exactly once, and that for each parity $e$ each threshold pair is nondecreasing, of parity $e$, and lies between $e$ and $N+e$, inclusive. For any such pair array $W$, set

$$
\lambda_W(x)=2\bigl|\{k\in\{0,1\}:x\ge W_{x\bmod2,k}\}\bigr|.
$$

Define the row slope $\rho(r)=4$ if $r\ge A$ and $r\equiv A\pmod{2}$, or if $r\ge B$ and $r\equiv B\pmod{2}$, and zero otherwise. (The parities of $A$ and $B$ are opposite.)

The lifted transversal consists of the following cells:

- **Base cells:** for each $r\in\mathbb{Z}_N$, take row $r+t\rho(r)$ and column $P(r)+t\lambda_U(P(r))$.
- **New cells:** for every $j\in\{0,1,2,3\}$ and $0\le i<t$, take row $R_j+4i$ and column $C_j+2t(h_j+1)-2-2i$.

We prove that these cells form a transversal using finite identities on the certificates.

**Rows.** The new rows of parity $A\bmod 2$ are exactly $A,A+2,\ldots,A+4t-2$, and analogously for parity $B\bmod 2$. The map $r\mapsto r+t\rho(r)$ fills exactly their complement, so every row is used once.

**Columns.** Fix a parity $e$. Inserting $t$ elements of that parity at threshold $U_{e,0}$, and another $t$ elements at threshold $U_{e,1}$, produces the two arithmetic-progression bands starting at $U_{e,0}$ and $U_{e,1}+2t$, each of length $t$ and step two. The map $x\mapsto x+t\lambda_U(x)$ bijects the original elements of parity $e$ onto the complement of the two bands. Since $P$ is a permutation, the lifted base columns fill precisely this complement. The new columns fill the two bands in reverse order. Thus the columns form a permutation of $\mathbb{Z}_n$.

**Symbols in new cells.** The certificates satisfy $C_0\equiv p\pmod{2}$ and $C_2\not\equiv p\pmod{2}$. Therefore the new cells have deviation exactly $d_j$. Their symbols are

$$
S_j+2t(1-h_j)+2i.
$$

Indeed, the sum of their row, column and deviation differs from this expression by $h_jn$. These symbols are the bands inserted at the symbol thresholds $V$, with lengths $t$ and step two. In particular they are in $[0,n-1]$.

**Symbols in base cells.** For a base cell $(r,c)$, $c=P(r)$, let $D=D_N(r,c)$ be its deviation at $t=0$, let $s=(r+c+D)\bmod N$, and let $q=(r+c+D-s)/N$. The finite certificates verify all the following:

1. The base symbols $s$ form a permutation of $\mathbb{Z}_N$.
2. The deviation of every lifted base cell equals its base deviation $D$ for all $t\ge0$. A finite reduction for this identity is given below.
3. The exact affine coefficient identity

$$
\rho(r)+\lambda_U(c)-\lambda_V(s)=4q
$$

   holds for each base cell.

Consequently, the lifted row plus lifted column plus deviation is

$$
r+c+D+t(\rho(r)+\lambda_U(c))
 =s+t\lambda_V(s)+q(N+4t).
$$

Its symbol modulo $n$ is precisely $s+t\lambda_V(s)$, which lies in $[0,n-1]$ and fills the complement of the inserted symbol bands. This proves that every certificate gives a transversal for every $t\ge0$.

**Finite reduction for deviation stability.** A base row outside the core cannot map into a new row by the row partition just proved; its deviation is always zero. Core rows remain fixed. The core row intervals lie strictly before both insertion thresholds and the two padding parities are disjoint. In a core row with column shift $w$, put $b(t)=(c-w+kt)\bmod(N+4t)$, where $k=\lambda_U(c)\in\{0,2,4\}$. All shifts satisfy $-N<w\le0$. The numerator is nonnegative and less than $2(N+4t)$, so its quotient is zero or one. For $t\ge N+20$, if $k=0$, the numerator is a fixed representative; if $k=2$, the representative is the numerator and exceeds 14; if $k=4$, the representative is either constant (after subtracting $N+4t$) or exceeds 14. In each case its parity is constant, and it is either fixed or permanently outside the finite patch. Its deviation is thus constant for every $t\ge N+20$. Checking $0\le t\le N+20$ establishes stability for all nonnegative $t$, with no asymptotic assumption.

## 6. Empty total intersection

For a fixed base row $r$, all certificates use the same lifted row but choose columns given by integer affine functions of $t$. For each new row of type $j$ and index $i$, the columns are likewise affine in $t$, with a common term $-2i$. A cell is shared by every certificate exactly when all the corresponding affine functions are equal. We check that for each base row these functions have no common equality at a nonnegative integer $t$, and for each new-row type at no integer $t\ge1$. This is an exact finite check: either two functions have identical slope and unequal constant term, or two with different slopes determine the only possible equality parameter as a rational number. One then checks integrality, the lower bound on $t$, and the other equalities. There is no search over an unbounded interval. Direct substitution of the certificates in the appendix verifies these conditions; hence there is no pinned entry for any order in either family.

## 7. The missing order 30

Start with the addition square of order 30. For $(a,x)=(0,1),(4,8),(8,2)$, swap rows $a,a+3$ in the columns congruent to $x$ modulo three. Then swap the entries of rows $a,a+1$ at each of the three columns $x,x+1,x+2$. The first operation is valid because translation by three permutes the selected columns. For the second operation, the two rows have the same multiset of symbols within these three columns: relative to $a$, the ordered lists are $(x+3,x+1,x+2)$ and $(x+1,x+2,x+3)$. Swapping the entries preserves both the row and column multisets. Finally, swap rows 12 and 14 in all even columns. The operations take place in disjoint row blocks, so they give a Latin square.

The deviations in each of the first three blocks are: row $a$ has maximum 3 and minimum 0; row $a+1$ has a unique maximum 2 at column $x$, and minimum -1; row $a+2$ is unchanged; row $a+3$ has maximum 0 and minimum -3. The final row pair contributes maximum sum 2 and minimum sum -2. Thus $M=17$ and $m=-14$. The unique maxima in cells $(1,1),(5,8),(9,2)$ each have gap 2. The deviation criterion with $g=2$ gives pairwise intersection, since $17-15=2<4$. The three permutations in the appendix define transversals and have empty total intersection.

The orders covered by the two infinite families and order 30 are exactly all even $n\ge28$. This proves the theorem.

## 8. Exact certificate data and reproduction

The appendix records the complete integer certificates explicitly, so the proof can be checked directly from the manuscript. The same data are available in machine-readable form in [certificates.json](certificates.json). The field `F` contains the four patched rows on columns 0 through 10; `G` contains the three rows on columns 13 and 14. For each of the base orders 28 and 34, `families` gives the insertion thresholds, padding parity, core row trades and the certificate records $(C,h,P)$. The array $P$ lists one column per row, with zero-based indices. The field `order30` contains three full column permutations.

There are four affine certificates for base order 28, five for base order 34, and three ordinary transversals at order 30. The integer identities in Sections 3, 5 and 6 are checked by the following commands, run from the problem directory with Python 3 and no external dependencies.

~~~sh
python verify.py
python audit_independent.py
python verify.py --check-paper-appendix
~~~

The first checker verifies the row and column multiset identities, deviations, ordered thresholds, base permutations, affine symbol coefficients, deviation stability and absence of common affine equalities. The second reconstructs the base trades directly, verifies exact piecewise-affine wrapping breakpoints, partitions rows, columns and symbols into adjacent parity intervals, and uses rational roots to test for a common cell. It does not import the first checker. The expanded-instance tests cover every even order from 28 through 200, together with six selected larger orders (10,000, 10,002, 10,004, 10,006, 100,000 and 100,002). These are additional diagnostics; the symbolic reduction, not those tests, supplies the proof for every order.

The original conjecture asks only for the existence of suitable Latin squares. These constructions need not coincide with the particular families in [1]. The separate question of dominant transversals and the cases outside the stated even-order range are not addressed. See the [verification audit](AUDIT.md) and [fresh replay log](verification.log). Independent specialist review and end-to-end Lean verification have not been performed.

## Acknowledgments

The original question is credited to Nick Wormald, and the deviation lemma and local trade inspiration to Afsane Ghafari and Ian M. Wanless. This AI-assisted investigation by Kimi used ChatGPT to develop the constructions, locate the exact certificates, prepare the manuscript and perform the computational audit. The local trades, explicit order-30 construction and uniform affine families are the mathematical contributions of this article. No independent specialist endorsement or priority claim is implied.

## References

[1] A. Ghafari and I. M. Wanless. Latin Squares whose transversals intersect in unusual ways. arXiv:2607.17547v1, 20 July 2026. https://arxiv.org/abs/2607.17547v1

## Appendix. Explicit certificates

The notation $P^{(i)}_{a:b}$ denotes the tuple of columns in rows $a$ through $b$, inclusive, of witness $i$. Concatenating the two displayed pieces gives the full permutation. The vectors $C$ and $h$ are in the order $j=0,1,2,3$ of Section 5.

### Base order 28

**Witness 1.** $C=(10,15,7,28)$, $h=(0,1,0,1)$.

$$
P^{(1)}_{0:13}=(25,19,8,12,1,17,27,10,4,2,9,21,15,24).
$$

$$
P^{(1)}_{14:27}=(7,18,13,22,26,16,11,5,3,0,6,23,20,14).
$$

**Witness 2.** $C=(10,15,7,28)$, $h=(0,1,0,1)$.

$$
P^{(2)}_{0:13}=(25,3,23,12,1,17,8,10,0,2,9,19,15,20).
$$

$$
P^{(2)}_{14:27}=(7,22,13,5,26,16,11,4,24,18,27,14,6,21).
$$

**Witness 3.** $C=(10,15,7,28)$, $h=(0,1,0,1)$.

$$
P^{(3)}_{0:13}=(25,13,23,14,1,3,27,12,4,15,17,19,0,26).
$$

$$
P^{(3)}_{14:27}=(7,16,6,20,11,22,5,2,24,10,8,18,9,21).
$$

**Witness 4.** $C=(6,17,11,26)$, $h=(0,1,0,1)$.

$$
P^{(4)}_{0:13}=(21,5,23,12,25,11,14,10,6,2,19,17,26,18).
$$

$$
P^{(4)}_{14:27}=(8,22,3,16,24,4,15,20,27,7,1,9,13,0).
$$

### Base order 34

**Witness 1.** $C=(31,12,22,7)$, $h=(1,0,1,0)$.

$$
P^{(1)}_{0:16}=(33,17,20,16,28,14,30,9,0,32,2,13,15,12,24,26,7).
$$

$$
P^{(1)}_{17:33}=(22,10,29,6,19,27,21,8,5,25,4,18,23,3,11,31,1).
$$

**Witness 2.** $C=(31,12,22,7)$, $h=(1,0,1,0)$.

$$
P^{(2)}_{0:16}=(33,15,31,12,28,16,19,17,0,30,2,11,9,7,13,24,22).
$$

$$
P^{(2)}_{17:33}=(26,8,25,20,29,10,5,18,4,27,21,23,1,3,6,14,32).
$$

**Witness 3.** $C=(31,12,22,7)$, $h=(1,0,1,0)$.

$$
P^{(3)}_{0:16}=(2,13,31,16,28,14,30,15,0,22,33,9,1,12,24,26,11).
$$

$$
P^{(3)}_{17:33}=(7,10,29,6,21,18,8,25,19,4,5,23,17,27,32,20,3).
$$

**Witness 4.** $C=(15,27,8,30)$, $h=(0,1,0,1)$.

$$
P^{(4)}_{0:16}=(33,32,31,18,1,16,3,17,0,30,2,29,27,12,8,14,15).
$$

$$
P^{(4)}_{17:33}=(10,28,9,24,11,4,26,6,13,25,21,5,23,7,19,22,20).
$$

**Witness 5.** $C=(33,12,22,9)$, $h=(1,0,1,0)$.

$$
P^{(5)}_{0:16}=(33,17,16,8,28,0,30,15,4,12,2,13,22,14,24,11,9).
$$

$$
P^{(5)}_{17:33}=(26,10,25,20,21,31,6,27,23,29,5,18,1,3,19,7,32).
$$

### Exceptional order 30

**Witness 1.**

$$
P^{(1)}_{0:14}=(13,27,22,6,14,8,0,28,20,2,7,19,24,29,23).
$$

$$
P^{(1)}_{15:29}=(10,11,17,4,1,12,5,18,26,9,16,3,21,25,15).
$$

**Witness 2.**

$$
P^{(2)}_{0:14}=(4,1,16,14,23,20,10,13,17,2,21,3,26,11,19).
$$

$$
P^{(2)}_{15:29}=(24,22,25,8,0,9,15,5,29,27,28,6,18,7,12).
$$

**Witness 3.**

$$
P^{(3)}_{0:14}=(19,1,15,2,17,8,12,3,20,11,6,28,16,13,29).
$$

$$
P^{(3)}_{15:29}=(23,21,25,14,22,9,0,5,10,4,24,18,26,27,7).
$$
