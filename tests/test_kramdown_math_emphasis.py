"""Tests for kramdown GFM emphasis-in-math normalization."""

from scripts._common import normalize_kramdown_math_emphasis


def test_superscript_star_not_paired_across_inline_math():
    content = (
        "上层：$\\min_{\\mathbf{p}} \\mathcal{L}(\\mathbf{p}, \\phi^*(\\mathbf{p}))$，"
        "约束 $\\phi^*(\\mathbf{p}) = \\arg\\max_\\phi \\mathcal{R}(\\mathbf{p},\\phi)$。\n"
    )
    normalized, changed = normalize_kramdown_math_emphasis(content)
    assert changed is True
    assert "\\phi^{\\ast}(\\mathbf{p})" in normalized
    assert "\\phi^*(" not in normalized


def test_repeated_subscript_brace_gets_spaced():
    content = (
        "$\\mathrm{d}_{\\mathbf{p}}\\mathbf{s}^* \\approx \\alpha "
        "\\,\\mathrm{d}_{\\mathbf{p}}\\mathbf{g}$\n"
    )
    normalized, changed = normalize_kramdown_math_emphasis(content)
    assert changed is True
    assert "\\mathrm{d} _ {\\mathbf{p}}" in normalized
    assert "\\mathbf{s}^{\\ast}" in normalized


def test_skips_fenced_code_blocks():
    content = "```python\nexpr = 'a^* + b_{x}'\n```\n"
    normalized, changed = normalize_kramdown_math_emphasis(content)
    assert changed is False
    assert normalized == content


def test_idempotent_when_already_normalized():
    content = (
        "$\\phi^{\\ast}(\\mathbf{p})$ bar $\\phi^{\\ast}(\\mathbf{p})$\n"
        "$\\mathrm{d} _ {\\mathbf{p}}\\mathbf{s}^{\\ast} \\approx "
        "\\alpha \\,\\mathrm{d} _ {\\mathbf{p}}\\mathbf{g}$\n"
    )
    normalized, changed = normalize_kramdown_math_emphasis(content)
    assert changed is False
    assert normalized == content


def test_paired_inline_underscores_movic_pattern():
    content = (
        "参考 $\\mathbf{r}^{\\mathrm{next}}_t\\in\\mathbb{R}^{52}$ 经 "
        "$\\operatorname{MLP}_p,\\operatorname{MLP}_r$ 与共享 $\\operatorname{MLP}_\\theta$ 映射。\n"
    )
    normalized, changed = normalize_kramdown_math_emphasis(content)
    assert changed is True
    assert "\\mathbf{r}^{\\mathrm{next}} _ t" in normalized
    assert "\\operatorname{MLP} _ p" in normalized
    assert "\\operatorname{MLP} _ \\theta" in normalized
    assert normalize_kramdown_math_emphasis(normalized) == (normalized, False)


def test_paired_inline_underscores_caging_vln_patterns():
    line_goal = (
        "$C_{\\text{goal}}(\\mathbf{p})=\\lVert\\mathbf{p}-\\mathbf{p}_d\\rVert"
        "+w_\\psi\\lVert\\Delta\\psi\\rVert-w_\\phi\\phi(\\mathbf{p})$\n"
    )
    norm_goal, changed_goal = normalize_kramdown_math_emphasis(line_goal)
    assert changed_goal is True
    assert "\\mathbf{p} _ d" in norm_goal
    assert "w _ \\psi" in norm_goal
    assert "w _ \\phi" in norm_goal
    assert normalize_kramdown_math_emphasis(norm_goal) == (norm_goal, False)

    line_safety = (
        "$\\sum_k\\sum_i w_i[\\gamma h_i(\\mathbf{x}_k)-h_i(\\mathbf{x}_{k+1})"
        "+\\varepsilon_{\\text{bar}}]_+$\n"
    )
    norm_safety, changed_safety = normalize_kramdown_math_emphasis(line_safety)
    assert changed_safety is True
    assert "\\mathbf{x} _ k" in norm_safety
    assert "] _ +" in norm_safety
    assert normalize_kramdown_math_emphasis(norm_safety) == (norm_safety, False)


def test_unpaired_inline_underscores_and_code_untouched():
    content = (
        "单下标 $a_\\theta$ 与 $x_1 + x_2$ 以及 $\\mathbf{s}_n$ 和 $\\mathbf{S}_n$ 不配对。\n"
        "行内代码 `$a_b$ 与 $\\mathbf{r}_t$` 及转义 $\\text{a\\_b}_1$ 不受影响。\n"
    )
    normalized, changed = normalize_kramdown_math_emphasis(content)
    assert changed is False
    assert normalized == content
