import marimo

__generated_with = "0.23.15"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""
    # Approximation-preserving coresets: an executable evidence guide

    **Observed campaign result:** five exact claim contracts are VERIFIED
    and one literal theorem is FALSIFIED. The previous live judge score is
    still **6/12** until a new revision is evaluated.

    This notebook opens with already-produced evidence. It does not ask you
    to rerun the formal suite or download repository-relative artifacts.
    """)
    return


@app.cell
def _():
    claims = [
        {
            "claim": 1,
            "paper": "Definition 1.1: every α-approximate solution lifts",
            "observed": "6/6 exact candidates satisfy the declared contract",
            "status": "VERIFIED",
            "confidence": "HIGH",
        },
        {
            "claim": 2,
            "paper": "(1+ε)-APC of size Õ(kε⁻³)",
            "observed": "4,096 factor and 4,096 probability checks",
            "status": "VERIFIED",
            "confidence": "MEDIUM",
        },
        {
            "claim": 3,
            "paper": "(4+ε)-APC of size Õ(kε⁻²)",
            "observed": "8,128 factor checks; star ratio 16/5",
            "status": "VERIFIED",
            "confidence": "MEDIUM",
        },
        {
            "claim": 4,
            "paper": "Theorem 2.2 succeeds with probability ≥1−δ",
            "observed": "Exact two-point success probability = 0",
            "status": "FALSIFIED",
            "confidence": "HIGH",
        },
        {
            "claim": 5,
            "paper": "Strong coreset size O(kε⁻² log n)",
            "observed": "32,895 independent integer-pair checks",
            "status": "VERIFIED",
            "confidence": "MEDIUM",
        },
        {
            "claim": 6,
            "paper": "Ω(log N/log log N) below β=4",
            "observed": "25 outputs exhausted; minimax 11/3 > 7/2",
            "status": "VERIFIED",
            "confidence": "MEDIUM",
        },
    ]
    return (claims,)


@app.cell
def _(claims, mo):
    mo.ui.table(claims, selection=None)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## The key distinction: strong coresets versus APCs

    A strong coreset approximates the cost of **every** candidate center
    set. An approximation-preserving coreset asks for less: whenever an
    algorithm returns an α-approximate solution on the summary, a lifting
    algorithm must turn it into an αβ-approximate solution on the original
    input.

    The quantifier over every α-approximate summary solution matters. The
    Claim 1 verifier therefore computes each candidate's smallest
    admissible α exactly and checks the lifted αβ bound, instead of merely
    comparing one selected solution.
    """)
    return


@app.cell
def _(mo):
    epsilon = mo.ui.slider(
        start=0.01, stop=0.49, step=0.01, value=0.20, label="Target ε"
    )
    epsilon
    return (epsilon,)


@app.cell
def _(epsilon, mo):
    eta_euclidean = epsilon.value / 5
    euclidean_factor = (1 + eta_euclidean) ** 2 / (1 - eta_euclidean)
    eta_metric = epsilon.value / (8 + epsilon.value)
    metric_factor = 4 * (1 + eta_metric) / (1 - eta_metric)
    mo.md(
        f"""
        ## Explore the exact factor calibration

        For target ε = **{epsilon.value:.2f}**:

        - Euclidean internal η = ε/5 gives
          `(1+η)²/(1−η) = {euclidean_factor:.6f}`,
          below `1+ε = {1 + epsilon.value:.6f}`.
        - Metric internal η = ε/(8+ε) gives
          `4(1+η)/(1−η) = {metric_factor:.6f}`,
          equal to `4+ε = {4 + epsilon.value:.6f}`.

        The formal verifier checks these identities with exact rational
        arithmetic; this slider is only a bounded explanatory view.
        """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Why Claim 4 is falsified

    On `P={0,1}`, Algorithm 1 samples 0 with probability 1/4 and 1 with
    probability 3/4. With one sample, the two relative query-cost errors
    are exactly 1 and 1/3. Both exceed ε=1/4, so success probability is
    exactly zero.

    For every proposed absolute constant C, choosing
    `δ_C=exp(−ε²/(2C))` makes the theorem's sample expression 1/2. Even a
    favorable ceiling gives one sample, but the promised probability
    `1−δ_C` is positive. The counterexample meets the paper's stated
    assumptions and contradicts its universal δ quantifier.

    This does **not** challenge a corrected theorem with an additive
    sample floor or a δ domain bounded away from one.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## What remains uncertain

    Claims 2, 3, 5, and 6 have source-level proof certificates and
    independent reconstructions, but not proof-assistant formalizations of
    every concentration or packing lemma. That is why their confidence is
    MEDIUM, not HIGH.

    The complete formal suite is intentionally separate from this
    tutorial:

    ```bash
    uv run --frozen python repro/src/verify_coresets.py
    ```

    Read the
    [illustrated report](https://github.com/MachineLearning-Nerd/icml26-repro-9YcP7zeO8h-approximation-preserving-coresets/blob/main/reports/apc-proof-campaign/report.md)
    or the
    [current Space evidence](https://huggingface.co/spaces/DineshAI/9YcP7zeO8h)
    for code, raw outputs, controls, and source audits.
    """)
    return


if __name__ == "__main__":
    app.run()
