# Lean4Human publication

**Status: preparing**

The portal freezes the statement below and registers the exact [Lean target](../../targets/proposition/Target.lean). The [Mathesis worksheet](../../PROPOSITION.md) describes source review and admission.

## Title

    Nonvanishing of separated Pascal minors under real Hadamard powers greater than one

## Original statement

    Let $n$ be any nonnegative integer and let $A=(\binom{i}{j})_{0\le i,j\le n}$ be the $(n+1)\times(n+1)$ lower triangular Pascal matrix, with $\binom{i}{j}=0$ for $j>i$. Choose any positive integer $k$ and integer row indices $\alpha_1,\ldots,\alpha_k$ and column indices $\beta_1,\ldots,\beta_k$ satisfying
    $$0\le\beta_1<\cdots<\beta_k<\alpha_1<\cdots<\alpha_k\le n.$$
    For every real $r>1$, is the determinant of this $k\times k$ minor of the entrywise power $A^{\circ r}$ nonzero? Equivalently, does
    $$\det\bigl[\binom{\alpha_i}{\beta_j}^{\,r}\bigr]_{i,j=1}^{k}\ne 0$$
    hold for every such choice?

## Source or original work

    Adapted from VSP, “Total positivity of Hadamard powers of binomial matrix,” MathOverflow 515594, first posted on 28 September 2026. VSP added the follow-up on 30 September 2026 in revision 5. This adaptation presents that question on its own and restates the inherited bounds and index order. It is licensed under CC BY-SA 4.0.

## Definitions and assumptions

    Choose $k$ increasing row indices and $k$ increasing column indices, with every column index strictly less than every row index. The real exponent is strictly greater than one.
