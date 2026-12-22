#!/usr/bin/env python3
"""Synchronize review/main.md and review/SM.md from main.tex and SM.tex.

Resolves exact compiled equation, section, theorem, figure, table, and citation
numbers from .build/main.aux, converts all custom TeX macros to standard KaTeX,
and highlights blocks that are MODIFIED or NEW relative to a Git baseline
(default: main, or arxiv-v1 when already on main) using GitHub-style colored
alerts and KaTeX status badges.
"""

from __future__ import annotations

import argparse
import difflib
import pathlib
import re
import subprocess
import sys

BADGE_MOD = r"$\colorbox{#FEF3C7}{\textcolor{#92400E}{\textsf{\small MODIFIED}}}$"
BADGE_NEW = r"$\colorbox{#DCFCE7}{\textcolor{#166534}{\textsf{\small NEW}}}$"
BADGE_MIX = r"$\colorbox{#DBEAFE}{\textcolor{#1E40AF}{\textsf{\small UPDATED}}}$"


def git_output(repo: pathlib.Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), *args],
        text=True,
        encoding="utf-8",
    )


def default_base_ref(repo: pathlib.Path) -> str:
    branch = git_output(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()
    return "arxiv-v1" if branch == "main" else "main"


def parse_aux(aux_text: str) -> tuple[dict[str, str], dict[str, str]]:
    labels: dict[str, str] = {}
    for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux_text):
        labels[m.group(1)] = m.group(2).replace(r"\,", " ")
    bibcites: dict[str, str] = {}
    for m in re.finditer(r"\\bibcite\{([^}]+)\}\{\{([^}]*)\}", aux_text):
        bibcites[m.group(1)] = m.group(2)
    return labels, bibcites


def format_cite_numbers(keys: list[str], bibcites: dict[str, str]) -> str:
    nums: list[int | str] = []
    for k in keys:
        k = k.strip()
        if not k:
            continue
        if k not in bibcites:
            raise ValueError(f"Missing bibcite for key: {k}")
        val = bibcites[k]
        nums.append(int(val) if val.isdigit() else val)
    if all(isinstance(x, int) for x in nums):
        uniq = sorted(set(nums))  # type: ignore[type-var]
        ranges: list[str] = []
        i = 0
        while i < len(uniq):
            j = i
            while j + 1 < len(uniq) and uniq[j + 1] == uniq[j] + 1:
                j += 1
            if j - i >= 2:
                ranges.append(f"{uniq[i]}–{uniq[j]}")
            elif j - i == 1:
                ranges.append(f"{uniq[i]}, {uniq[j]}")
            else:
                ranges.append(str(uniq[i]))
            i = j + 1
        return "[" + ", ".join(ranges) + "]"
    return "[" + ", ".join(str(x) for x in nums) + "]"


def replace_macro_with_arg(text: str, macro: str, fn) -> str:
    out: list[str] = []
    i = 0
    n = len(text)
    pat = "\\" + macro
    plen = len(pat)
    while i < n:
        idx = text.find(pat, i)
        if idx == -1:
            out.append(text[i:])
            break
        after = idx + plen
        if after < n and text[after].isalpha():
            out.append(text[i:after])
            i = after
            continue
        out.append(text[i:idx])
        j = after
        while j < n and text[j] in " \t":
            j += 1
        if j < n and text[j] == "{":
            depth = 1
            k = j + 1
            while k < n and depth > 0:
                if text[k] == "{" and (k == 0 or text[k - 1] != "\\"):
                    depth += 1
                elif text[k] == "}" and (k == 0 or text[k - 1] != "\\"):
                    depth -= 1
                k += 1
            out.append(fn(text[j + 1 : k - 1]))
            i = k
        else:
            if j < n and text[j] == "\\":
                k = j + 1
                while k < n and text[k].isalpha():
                    k += 1
                out.append(fn(text[j:k]))
                i = k
            elif j < n:
                out.append(fn(text[j]))
                i = j + 1
            else:
                out.append(pat)
                i = after
    return "".join(out)


def convert_math_expr(expr: str) -> str:
    expr = replace_macro_with_arg(expr, "ket", lambda a: f"|{a}\\rangle")
    expr = replace_macro_with_arg(expr, "bra", lambda a: f"\\langle {a}|")
    expr = replace_macro_with_arg(expr, "mc", lambda a: f"\\mathcal{{{a}}}")
    expr = replace_macro_with_arg(expr, "bb", lambda a: f"\\boldsymbol{{{a}}}")
    expr = re.sub(r"\{\\rm\s+([^{}]+)\}", r"{\\mathrm{\1}}", expr)
    expr = re.sub(r"\\rm\s+([A-Za-z0-9]+)", r"\\mathrm{\1}", expr)

    def sub_cmd(s: str, cmd: str, repl: str) -> str:
        return re.sub(rf"\\{cmd}(?![A-Za-z])", lambda _: repl, s)

    expr = sub_cmd(expr, "Tr", r"\operatorname{Tr}")
    expr = sub_cmd(expr, "diag", r"\operatorname{diag}")
    expr = sub_cmd(expr, "dd", r"\mathrm{d}")
    expr = sub_cmd(expr, "ee", r"\mathrm{e}")
    expr = sub_cmd(expr, "ii", r"\mathrm{i}")
    expr = sub_cmd(expr, "hc", r"\dagger")
    expr = sub_cmd(expr, "trans", r"\mathsf{T}")
    expr = re.sub(r"\\mathbb\s+([A-Za-z])", r"\\mathbb{\1}", expr)
    expr = re.sub(r"\\frac([0-9])([0-9])", r"\\frac{\1}{\2}", expr)
    expr = re.sub(r"\\sqrt([0-9])", r"\\sqrt{\1}", expr)
    return expr


def convert_inline_prose(
    text: str,
    labels: dict[str, str],
    bibcites: dict[str, str],
    keep_cites: bool = True,
) -> str:
    text = re.sub(r"\\\((.*?)\\\)", lambda m: "$" + m.group(1) + "$", text, flags=re.S)
    parts = re.split(r"(\$(?:\\.|[^$])+\$)", text)
    out: list[str] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            out.append("$" + convert_math_expr(part[1:-1]) + "$")
        else:
            p = part

            def repl_eqref(m: re.Match[str]) -> str:
                key = m.group(1)
                if key not in labels:
                    raise ValueError(f"Missing label in \\eqref: {key}")
                return f"({labels[key]})"

            def repl_ref(m: re.Match[str]) -> str:
                key = m.group(1)
                if key not in labels:
                    raise ValueError(f"Missing label in \\ref: {key}")
                return labels[key]

            p = re.sub(r"\\eqref\{([^}]+)\}", repl_eqref, p)
            p = re.sub(r"\\ref\{([^}]+)\}", repl_ref, p)
            if keep_cites:
                p = re.sub(
                    r"~?\\cite\{([^}]+)\}",
                    lambda m: " " + format_cite_numbers(m.group(1).split(","), bibcites),
                    p,
                )
            else:
                p = re.sub(r"~?\\cite\{([^}]+)\}", "", p)

            p = replace_macro_with_arg(p, "emph", lambda a: f"*{a}*")
            p = replace_macro_with_arg(p, "textbf", lambda a: f"**{a}**")
            p = p.replace("~", " ")
            p = p.replace(r"\ ", " ")
            p = p.replace(r"\,", " ")
            p = p.replace("---", "—")
            p = p.replace("--", "–")
            p = p.replace("``", "“").replace("''", "”")
            p = re.sub(r"  +", " ", p)
            out.append(p)
    res = "".join(out)
    res = re.sub(r" +([.,;:)\]])", r"\1", res)
    res = res.replace("( [", "([")
    return res.strip()


def normalize_tex_for_diff(raw_tex: str) -> str:
    """Normalize a TeX unit so label/whitespace changes do not trigger false diffs."""
    s = re.sub(r"(?<!\\)%[^\n]*", "", raw_tex)
    s = re.sub(r"\\label\{[^}]+\}", "", s)
    s = re.sub(r"\\phantomsection\b", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def split_align_rows(inner: str) -> list[str]:
    rows: list[str] = []
    buf: list[str] = []
    depth = 0
    i = 0
    n = len(inner)
    while i < n:
        if inner.startswith(r"\begin{", i):
            depth += 1
            buf.append(r"\begin{")
            i += 7
        elif inner.startswith(r"\end{", i):
            depth -= 1
            buf.append(r"\end{")
            i += 5
        elif depth == 0 and inner.startswith(r"\\", i):
            rows.append("".join(buf))
            buf = []
            i += 2
            if i < n and inner[i] == "[":
                end_b = inner.find("]", i)
                if end_b != -1:
                    i = end_b + 1
        else:
            buf.append(inner[i])
            i += 1
    if "".join(buf).strip():
        rows.append("".join(buf))
    return rows


def extract_balanced_arg(text: str, start_brace: int) -> tuple[str, int]:
    depth = 1
    k = start_brace + 1
    n = len(text)
    while k < n and depth > 0:
        if text[k] == "{" and (k == 0 or text[k - 1] != "\\"):
            depth += 1
        elif text[k] == "}" and (k == 0 or text[k - 1] != "\\"):
            depth -= 1
        k += 1
    return text[start_brace + 1 : k - 1], k


def extract_caption(block: str) -> str:
    idx = block.find(r"\caption{")
    if idx == -1:
        return ""
    arg, _ = extract_balanced_arg(block, idx + len(r"\caption"))
    return arg


def roman(n: int) -> str:
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = []
    for v, s in vals:
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)


def sanitize_math_lines_for_blockquote(lines: list[str]) -> list[str]:
    """Prevent CommonMark from parsing a wrapped math line starting with '>' as a nested blockquote."""
    out: list[str] = []
    for ln in lines:
        s = ln.rstrip()
        if not s.strip():
            continue
        if s.lstrip().startswith(">"):
            s = re.sub(r"^(\s*)>", r"\1\\gt ", s)
        out.append(s)
    return out


def classify_unit(
    norm_tex: str,
    base_set: set[str],
    base_list: list[str],
    in_new_section: bool = False,
) -> str:
    if norm_tex in base_set:
        return "SAME"
    if in_new_section:
        return "NEW"
    best = 0.0
    nlen = len(norm_tex)
    sm = difflib.SequenceMatcher(None, norm_tex, "")
    for b in base_list:
        blen = len(b)
        if blen == 0:
            continue
        ratio_ub = 2.0 * min(nlen, blen) / (nlen + blen)
        if ratio_ub <= best:
            continue
        sm.set_seq2(b)
        if sm.quick_ratio() <= best:
            continue
        sim = sm.ratio()
        if sim > best:
            best = sim
    return "MODIFIED" if best >= 0.55 else "NEW"


def blockquote_alert(alert_type: str, blocks_md: list[str]) -> str:
    lines = [f"> [!{alert_type}]"]
    for idx, blk in enumerate(blocks_md):
        if idx > 0:
            lines.append(">")
        for ln in blk.splitlines():
            lines.append(f"> {ln}" if ln.strip() else ">")
    return "\n".join(lines)


def group_and_render_section_items(items: list[dict]) -> list[str]:
    """Render items within a single section/subsection, grouping contiguous
    changed items into one GitHub Alert box (never consecutive, never nested).
    """
    out: list[str] = []
    run: list[dict] = []

    def flush_run() -> None:
        if not run:
            return
        # Check if any non-equation item exists for alert color choice
        statuses = {it["status"] for it in run if it["kind"] != "eq"} or {
            it["status"] for it in run
        }
        if statuses == {"NEW"}:
            alert_type = "TIP"
        elif statuses == {"MODIFIED"}:
            alert_type = "WARNING"
        else:
            alert_type = "NOTE"

        blocks_md: list[str] = []
        for it in run:
            badge = BADGE_NEW if it["status"] == "NEW" else BADGE_MOD
            if it["kind"] == "eq":
                blocks_md.append(it["md"])
            else:
                blocks_md.append(f"{badge} {it['md']}")
        out.append(blockquote_alert(alert_type, blocks_md))
        run.clear()

    for it in items:
        if it["kind"] == "table_raw":
            flush_run()
            out.append(it["md"])
            continue
        if it["status"] == "SAME":
            flush_run()
            if it["kind"] in ("theorem", "figure"):
                # Keep original clean quote style for unchanged theorems/figures
                out.append("> " + it["md"])
            else:
                out.append(it["md"])
        else:
            run.append(it)

    flush_run()
    return out


def parse_main_units(tex: str, labels: dict[str, str] | None, bibcites: dict[str, str] | None):
    """Parse main.tex into structured sections/items. When labels is None, returns
    only normalized TeX units for baseline comparison."""
    items_for_base: list[str] = []

    # Extract abstract
    m_abs = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if not m_abs:
        raise ValueError("Could not find abstract in main.tex")
    abs_tex = m_abs.group(1).strip()

    # Extract body from first \runinsection after \maketitle to \bibliography
    mk_idx = tex.find(r"\maketitle")
    if mk_idx == -1:
        raise ValueError("Could not find \\maketitle in main.tex")
    m_start = re.search(r"\\runinsection(?:\[[^\]]*\])?\{", tex[mk_idx:])
    m_end = re.search(r"\\pdfbookmark\[1\]\{References\}|\\bibliography\{", tex[mk_idx:])
    if not m_start or not m_end:
        raise ValueError("Could not find body boundaries in main.tex")
    body = tex[mk_idx + m_start.start() : mk_idx + m_end.start()].strip()

    # Tokenize main.tex body
    pat = re.compile(
        r"((?:\\phantomsection\\label\{[^}]+\}\s*)?\\runinsection(?:\[[^\]]*\])?\{[^}]+\}"
        r"|\\begin\{theorem\}(?:\[[^\]]*\])?.*?\\end\{theorem\}"
        r"|\\begin\{figure\*?\}.*?\\end\{figure\*?\}"
        r"|\\begin\{equation\}.*?\\end\{equation\}"
        r"|\\begin\{align\}.*?\\end\{align\})",
        re.S,
    )
    tokens = pat.split(body)

    if labels is None or bibcites is None:
        items_for_base.append(normalize_tex_for_diff(abs_tex))
        for tok in tokens:
            s = tok.strip()
            if not s or re.match(r"(?:\\phantomsection\\label\{[^}]+\}\s*)?\\runinsection", s):
                continue
            if s.startswith(r"\begin{figure"):
                items_for_base.append(normalize_tex_for_diff(extract_caption(s)))
            elif s.startswith(r"\begin{theorem"):
                inner = re.sub(
                    r"^\\begin\{theorem\}(?:\[[^\]]*\])?|\\end\{theorem\}$", "", s
                ).strip()
                items_for_base.append(normalize_tex_for_diff(inner))
            elif s.startswith(r"\begin{equation}"):
                inner = re.sub(r"^\\begin\{equation\}|\\end\{equation\}$", "", s).strip()
                items_for_base.append(normalize_tex_for_diff(inner))
            elif s.startswith(r"\begin{align}"):
                inner = re.sub(r"^\\begin\{align\}|\\end\{align\}$", "", s).strip()
                for row in split_align_rows(inner):
                    if row.strip():
                        items_for_base.append(normalize_tex_for_diff(row))
            else:
                for para in re.split(r"\n\s*\n", s):
                    p = " ".join(ln.strip() for ln in para.splitlines() if ln.strip())
                    if p:
                        items_for_base.append(normalize_tex_for_diff(p))
        return items_for_base

    # Build structured sections for rendering
    sections: list[dict] = []
    # Abstract section
    sections.append(
        {
            "level": 1,
            "title": "Abstract",
            "items": [
                {
                    "kind": "prose",
                    "norm": normalize_tex_for_diff(abs_tex),
                    "md": convert_inline_prose(abs_tex, labels, bibcites, keep_cites=True),
                }
            ],
        }
    )

    eq_num = 0
    thm_num = 0
    fig_num = 0
    cur_sec: dict | None = None

    for tok in tokens:
        s = tok.strip()
        if not s:
            continue
        m_run = re.search(r"\\runinsection(?:\[[^\]]*\])?\{([^}]+)\}", s)
        if m_run:
            title = convert_inline_prose(m_run.group(1), labels, bibcites)
            cur_sec = {"level": 1, "title": title, "items": []}
            sections.append(cur_sec)
            continue

        assert cur_sec is not None
        if s.startswith(r"\begin{theorem}"):
            thm_num += 1
            m_opt = re.match(r"\\begin\{theorem\}\[([^\]]*)\]", s)
            opt_title = f" ({m_opt.group(1)})" if m_opt else ""
            inner = re.sub(
                r"^\\begin\{theorem\}(?:\[[^\]]*\])?|\\end\{theorem\}$", "", s
            ).strip()
            for m_lbl in re.finditer(r"\\label\{([^}]+)\}", inner):
                if labels.get(m_lbl.group(1)) != str(thm_num):
                    raise ValueError(
                        f"Theorem label mismatch {m_lbl.group(1)}: {thm_num} vs {labels.get(m_lbl.group(1))}"
                    )
            inner_clean = re.sub(r"\\label\{[^}]+\}", "", inner).strip()
            md = f"**Theorem {thm_num}{opt_title}.** *{convert_inline_prose(inner_clean, labels, bibcites)}*"
            cur_sec["items"].append(
                {"kind": "theorem", "norm": normalize_tex_for_diff(inner_clean), "md": md}
            )
        elif s.startswith(r"\begin{figure"):
            fig_num += 1
            cap = extract_caption(s)
            for m_lbl in re.finditer(r"\\label\{([^}]+)\}", s):
                if labels.get(m_lbl.group(1)) != str(fig_num):
                    raise ValueError(
                        f"Figure label mismatch {m_lbl.group(1)}: {fig_num} vs {labels.get(m_lbl.group(1))}"
                    )
            cap_conv = convert_inline_prose(cap, labels, bibcites)
            if cap_conv.startswith("**"):
                md = f"**FIG. {fig_num}. " + cap_conv[2:]
            else:
                md = f"**FIG. {fig_num}.** " + cap_conv
            cur_sec["items"].append(
                {"kind": "figure", "norm": normalize_tex_for_diff(cap), "md": md}
            )
        elif s.startswith(r"\begin{equation}"):
            eq_num += 1
            tag = str(eq_num)
            inner = re.sub(r"^\\begin\{equation\}|\\end\{equation\}$", "", s).strip()
            for m_lbl in re.finditer(r"\\label\{([^}]+)\}", inner):
                if labels.get(m_lbl.group(1)) != tag:
                    raise ValueError(
                        f"Main eq label mismatch {m_lbl.group(1)}: {tag} vs {labels.get(m_lbl.group(1))}"
                    )
            inner_clean = re.sub(r"\\label\{[^}]+\}", "", inner).strip()
            conv = convert_math_expr(inner_clean)
            lines = sanitize_math_lines_for_blockquote(conv.splitlines())
            md = "$$\n" + "\n".join(lines) + f" \\tag{{{tag}}}\n$$"
            cur_sec["items"].append(
                {"kind": "eq", "norm": normalize_tex_for_diff(inner_clean), "md": md}
            )
        else:
            for para in re.split(r"\n\s*\n", s):
                p = " ".join(ln.strip() for ln in para.splitlines() if ln.strip())
                if not p:
                    continue
                cur_sec["items"].append(
                    {
                        "kind": "prose",
                        "norm": normalize_tex_for_diff(p),
                        "md": convert_inline_prose(p, labels, bibcites),
                    }
                )

    return sections, eq_num


def parse_sm_units(tex: str, labels: dict[str, str] | None, bibcites: dict[str, str] | None):
    toc_idx = tex.find(r"\tableofcontents")
    if toc_idx == -1:
        raise ValueError("Could not find \\tableofcontents in SM.tex")
    body = tex[toc_idx + len(r"\tableofcontents") :].strip()

    pat = re.compile(
        r"(\\section\{[^}]+\}(?:\s*\\label\{[^}]+\})*"
        r"|\\subsection\{[^}]+\}(?:\s*\\label\{[^}]+\})*"
        r"|\\begin\{equation\}.*?\\end\{equation\}"
        r"|\\begin\{align\}.*?\\end\{align\}"
        r"|\\begin\{table\}.*?\\end\{table\})",
        re.S,
    )
    tokens = pat.split(body)

    if labels is None or bibcites is None:
        base_units: list[str] = []
        for tok in tokens:
            s = tok.strip()
            if not s or s.startswith(r"\section{") or s.startswith(r"\subsection{"):
                continue
            if s.startswith(r"\begin{table}"):
                base_units.append(normalize_tex_for_diff(extract_caption(s)))
            elif s.startswith(r"\begin{equation}"):
                inner = re.sub(r"^\\begin\{equation\}|\\end\{equation\}$", "", s).strip()
                base_units.append(normalize_tex_for_diff(inner))
            elif s.startswith(r"\begin{align}"):
                inner = re.sub(r"^\\begin\{align\}|\\end\{align\}$", "", s).strip()
                cur_grp: list[str] = []
                for row in split_align_rows(inner):
                    r = row.strip()
                    if not r:
                        continue
                    is_un = bool(re.search(r"\\(?:notag|nonumber)\b", r))
                    r_clean = re.sub(r"\\(?:notag|nonumber)\b", "", r).strip()
                    cur_grp.append(r_clean)
                    if not is_un:
                        base_units.append(normalize_tex_for_diff(" \\\\ ".join(cur_grp)))
                        cur_grp = []
            else:
                for para in re.split(r"\n\s*\n", s):
                    p = " ".join(ln.strip() for ln in para.splitlines() if ln.strip())
                    if p:
                        base_units.append(normalize_tex_for_diff(p))
        return base_units

    sections: list[dict] = []
    cur_sec: dict | None = None
    sec_num = 0
    sub_num = 0
    eq_num = 0
    label_checks = 0

    for tok in tokens:
        s = tok.strip()
        if not s:
            continue
        if s.startswith(r"\section{"):
            sec_num += 1
            sub_num = 0
            rsec = roman(sec_num)
            m_title = re.match(r"\\section\{([^}]+)\}", s)
            assert m_title
            title = convert_inline_prose(m_title.group(1), labels, bibcites)
            for m_lbl in re.finditer(r"\\label\{([^}]+)\}", s):
                if labels.get(m_lbl.group(1)) != rsec:
                    raise ValueError(
                        f"SM section label mismatch {m_lbl.group(1)}: {rsec} vs {labels.get(m_lbl.group(1))}"
                    )
                label_checks += 1
            cur_sec = {"level": 1, "title": f"{rsec}. {title}", "items": []}
            sections.append(cur_sec)

        elif s.startswith(r"\subsection{"):
            sub_num += 1
            sub_letter = chr(ord("A") + sub_num - 1)
            expected = f"{roman(sec_num)} {sub_letter}"
            m_title = re.match(r"\\subsection\{([^}]+)\}", s)
            assert m_title
            title = convert_inline_prose(m_title.group(1), labels, bibcites)
            for m_lbl in re.finditer(r"\\label\{([^}]+)\}", s):
                if labels.get(m_lbl.group(1)) != expected:
                    raise ValueError(
                        f"SM subsection label mismatch {m_lbl.group(1)}: {expected} vs {labels.get(m_lbl.group(1))}"
                    )
                label_checks += 1
            cur_sec = {"level": 2, "title": f"{roman(sec_num)}.{sub_letter}. {title}", "items": []}
            sections.append(cur_sec)

        elif s.startswith(r"\begin{table}"):
            assert cur_sec is not None
            if "tab:trs_boson_fermion" not in s:
                raise ValueError("Unexpected table in SM.tex")
            cap = extract_caption(s)
            cap_conv = convert_inline_prose(cap, labels, bibcites)
            if cap_conv.startswith("**"):
                cap_md = "**TABLE S1. " + cap_conv[2:]
            else:
                cap_md = "**TABLE S1.** " + cap_conv
            cur_sec["items"].append(
                {"kind": "figure", "norm": normalize_tex_for_diff(cap), "md": cap_md}
            )
            table_md = "\n".join(
                [
                    "| No. of TRS | Bosonic sign-free classes (convergent) | Fermionic sign-free classes |",
                    "| :---: | :---: | :---: |",
                    "| 0 | None | None |",
                    r"| 1 | **All: $\{+\}$, $\{-\}$ (Theorem 2)** | None |",
                    r"| 2 | All: $\{+,+\}$, $\{+,-\}$, $\{-,-\}$ | **$\{-,-\}$ = Kramers class**<br>**$\{+,-\}$ = Majorana class** |",
                    r"| 3 | All | $\{+,+,-\}$, $\{+,-,-\}$, $\{-,-,-\}$ |",
                    r"| $\ge 4$ | All | All |",
                ]
            )
            cur_sec["items"].append({"kind": "table_raw", "norm": "", "md": table_md})

        elif s.startswith(r"\begin{equation}"):
            assert cur_sec is not None
            eq_num += 1
            tag = f"S{eq_num}"
            inner = re.sub(r"^\\begin\{equation\}|\\end\{equation\}$", "", s).strip()
            for m_lbl in re.finditer(r"\\label\{([^}]+)\}", inner):
                if labels.get(m_lbl.group(1)) != tag:
                    raise ValueError(
                        f"SM eq label mismatch {m_lbl.group(1)}: {tag} vs {labels.get(m_lbl.group(1))}"
                    )
                label_checks += 1
            inner_clean = re.sub(r"\\label\{[^}]+\}", "", inner).strip()
            conv = convert_math_expr(inner_clean)
            lines = sanitize_math_lines_for_blockquote(conv.splitlines())
            md = "$$\n" + "\n".join(lines) + f" \\tag{{{tag}}}\n$$"
            cur_sec["items"].append(
                {"kind": "eq", "norm": normalize_tex_for_diff(inner_clean), "md": md}
            )

        elif s.startswith(r"\begin{align}"):
            assert cur_sec is not None
            inner = re.sub(r"^\\begin\{align\}|\\end\{align\}$", "", s).strip()
            eq_groups: list[tuple[str, list[str], list[str]]] = []
            cur_raw: list[str] = []
            cur_conv: list[str] = []
            for row in split_align_rows(inner):
                r = row.strip()
                if not r:
                    continue
                is_un = bool(re.search(r"\\(?:notag|nonumber)\b", r))
                r_clean = re.sub(r"\\(?:notag|nonumber)\b", "", r)
                m_lbls = list(re.finditer(r"\\label\{([^}]+)\}", r_clean))
                r_clean = re.sub(r"\\label\{[^}]+\}", "", r_clean).strip()
                cur_raw.append(r_clean)
                cur_conv.append(convert_math_expr(r_clean))
                if not is_un:
                    eq_num += 1
                    tag = f"S{eq_num}"
                    for m_lbl in m_lbls:
                        if labels.get(m_lbl.group(1)) != tag:
                            raise ValueError(
                                f"SM align label mismatch {m_lbl.group(1)}: {tag} vs {labels.get(m_lbl.group(1))}"
                            )
                        label_checks += 1
                    eq_groups.append((tag, cur_raw, cur_conv))
                    cur_raw = []
                    cur_conv = []
            if cur_raw:
                raise ValueError("Trailing unnumbered row in SM align")
            for tag, raw_grp, conv_grp in eq_groups:
                norm = normalize_tex_for_diff(" \\\\ ".join(raw_grp))
                if len(conv_grp) == 1:
                    single = (
                        conv_grp[0].replace("={}&", "=").replace("&=", "=").replace("&", "")
                    )
                    md = f"$$\n{single} \\tag{{{tag}}}\n$$"
                else:
                    aligned_body = " \\\\\n".join(conv_grp)
                    md = f"$$\n\\begin{{aligned}}\n{aligned_body}\n\\end{{aligned}} \\tag{{{tag}}}\n$$"
                cur_sec["items"].append({"kind": "eq", "norm": norm, "md": md})

        else:
            assert cur_sec is not None
            for para in re.split(r"\n\s*\n", s):
                p = " ".join(ln.strip() for ln in para.splitlines() if ln.strip())
                if not p:
                    continue
                cur_sec["items"].append(
                    {
                        "kind": "prose",
                        "norm": normalize_tex_for_diff(p),
                        "md": convert_inline_prose(p, labels, bibcites),
                    }
                )

    return sections, eq_num, label_checks


def extract_sm_section_titles(tex: str) -> set[str]:
    titles: set[str] = set()
    for m in re.finditer(r"\\(?:sub)?section\{([^}]+)\}", tex):
        titles.add(re.sub(r"\s+", " ", m.group(1)).strip().lower())
    return titles


def annotate_sections(
    sections: list[dict],
    base_units: list[str],
    base_titles: set[str] | None = None,
) -> tuple[int, int, int]:
    base_set = set(base_units)
    n_same = 0
    n_mod = 0
    n_new = 0
    for sec in sections:
        sec_statuses: set[str] = set()
        raw_t = re.sub(r"^[IVX]+(?:\.[A-Z])?\.\s*", "", sec["title"]).strip().lower()
        in_new_sec = (
            base_titles is not None
            and raw_t not in base_titles
            and not any(difflib.SequenceMatcher(None, raw_t, bt).ratio() >= 0.72 for bt in base_titles)
        )
        for it in sec["items"]:
            if it["kind"] == "table_raw":
                it["status"] = "NEW"
                continue
            st = classify_unit(it["norm"], base_set, base_units, in_new_section=in_new_sec)
            it["status"] = st
            sec_statuses.add(st)
            if st == "SAME":
                n_same += 1
            elif st == "MODIFIED":
                n_mod += 1
            else:
                n_new += 1
        sec["statuses"] = sec_statuses
    return n_same, n_mod, n_new


def render_document(
    title: str,
    subtitle_repo: str,
    subtitle_artifact: str,
    sections: list[dict],
    base_ref: str,
    base_sha: str,
    counts: tuple[int, int, int],
) -> tuple[str, str]:
    n_same, n_mod, n_new = counts
    legend = (
        f"**Diff highlight baseline:** `{base_ref}` (`{base_sha}`) — "
        f"{n_mod} modified {BADGE_MOD}, {n_new} new {BADGE_NEW}, {n_same} unchanged blocks.\n"
        f"- **Plain text**: unchanged relative to `{base_ref}`.\n"
        f"- **Amber alert box** ({BADGE_MOD}): modified relative to `{base_ref}`.\n"
        f"- **Green alert box** ({BADGE_NEW}): newly added or substantially rewritten relative to `{base_ref}`.\n"
        f"- **Blue alert box** ({BADGE_MIX}): contiguous section containing both modified and new blocks."
    )

    # Build TOC with per-section diff badges
    toc_lines = ["## Review Map", ""]
    for sec in sections:
        indent = "" if sec["level"] == 1 else "  "
        sts = sec["statuses"]
        if not sts or sts == {"SAME"}:
            badge = ""
        elif "SAME" not in sts and sts == {"NEW"}:
            badge = f" {BADGE_NEW}"
        elif "NEW" not in sts:
            badge = f" {BADGE_MOD}"
        elif "MODIFIED" not in sts and "SAME" in sts:
            badge = f" {BADGE_NEW}"
        else:
            badge = f" {BADGE_MIX}"
        toc_lines.append(f"{indent}- {sec['title']}{badge}")
    toc_md = "\n".join(toc_lines)

    body_parts: list[str] = []
    for idx, sec in enumerate(sections):
        if sec["level"] == 1 and idx > 0:
            body_parts.append("---")
        prefix = "##" if sec["level"] == 1 else "###"
        body_parts.append(f"{prefix} {sec['title']}")
        body_parts.extend(group_and_render_section_items(sec["items"]))

    body_md = "\n\n".join(body_parts) + "\n"

    common_meta = (
        "**Authors:** Yin-Kai Yu, Zhong-Chao Wei, and Zi-Xiang Li\n\n"
        + legend
        + "\n\n---\n\n"
        + toc_md
        + "\n\n---\n\n"
    )
    repo_doc = f"# {title}\n\n{subtitle_repo}\n\n{common_meta}{body_md}"
    art_doc = f"# {title}\n\n{subtitle_artifact}\n\n{common_meta}{body_md}"
    return repo_doc, art_doc


def audit_markdown(name: str, text: str) -> None:
    bad = re.findall(
        r"\\(?:ee|ii|dd|Tr|diag|mc|bb|hc|trans|ket|bra|rm|Eq|Fig|notag|nonumber|emph|textbf|ref|eqref|cite|label|textminus)\b",
        text,
    )
    if bad:
        raise ValueError(f"{name}: leftover custom/LaTeX macros: {sorted(set(bad))}")

    # Check balanced $ and $$ (stripping leading '> ' inside blockquotes)
    in_display = False
    for lineno, raw_ln in enumerate(text.splitlines(), 1):
        ln = re.sub(r"^>\s?", "", raw_ln)
        if ln.strip() == "$$":
            in_display = not in_display
            continue
        if not in_display:
            if len(re.findall(r"(?<!\\)\$", ln)) % 2 != 0:
                raise ValueError(f"{name}:{lineno}: unbalanced $ in line: {raw_ln[:100]}")
    if in_display:
        raise ValueError(f"{name}: unclosed $$ display math block")

    # Check no nested blockquotes (> >) and no consecutive alert blocks
    lines = text.splitlines()
    prev_was_alert_end = False
    in_alert = False
    for lineno, ln in enumerate(lines, 1):
        if re.match(r"^>\s*>", ln):
            raise ValueError(f"{name}:{lineno}: nested blockquote detected: {ln[:80]}")
        if re.match(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", ln):
            if prev_was_alert_end:
                raise ValueError(f"{name}:{lineno}: consecutive alert blocks detected")
            in_alert = True
            prev_was_alert_end = False
        elif ln.startswith(">"):
            pass
        elif ln.strip() == "":
            if in_alert:
                in_alert = False
                prev_was_alert_end = True
        else:
            in_alert = False
            prev_was_alert_end = False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=None, help="Git ref for diff highlights (default: main or arxiv-v1)")
    parser.add_argument("--artifact-dir", default=None, help="Optional directory to write main_review.md and SM_review.md")
    args = parser.parse_args()

    repo = pathlib.Path(__file__).resolve().parent.parent
    aux_path = repo / ".build" / "main.aux"
    if not aux_path.exists():
        print("Error: .build/main.aux not found; run build-manuscript first.", file=sys.stderr)
        return 1

    base_ref = args.base or default_base_ref(repo)
    base_sha = git_output(repo, "rev-parse", "--short", base_ref).strip()
    labels, bibcites = parse_aux(aux_path.read_text(encoding="utf-8"))

    # --- main.tex ---
    main_new_tex = (repo / "main.tex").read_text(encoding="utf-8")
    main_old_tex = git_output(repo, "show", f"{base_ref}:main.tex")
    main_base_units = parse_main_units(main_old_tex, None, None)
    main_sections, main_eqs = parse_main_units(main_new_tex, labels, bibcites)
    main_counts = annotate_sections(main_sections, main_base_units)

    repo_uri = repo.as_posix()
    main_repo_md, main_art_md = render_document(
        title="Sign-problem-free Bosonic Auxiliary Field Quantum Monte Carlo",
        subtitle_repo=(
            "*Synchronized KaTeX review mirror of [`main.tex`](../main.tex) with diff highlights "
            f"against `{base_ref}` (`{base_sha}`). Highlight any sentence or formula to leave inline "
            "comments; canonical edits are applied to `main.tex`, compiled to `pdf/main.pdf`, "
            "`pdf/main-diff-round.pdf`, and `pdf/main-diff-main.pdf`, and refreshed via "
            "`scripts/sync-review.py` (see [`review/README.md`](README.md)).*"
        ),
        subtitle_artifact=(
            "*Synchronized KaTeX review copy matching "
            f"[main.tex](file:///{repo_uri}/main.tex) and the tracked repository mirror "
            f"[review/main.md](file:///{repo_uri}/review/main.md), with diff highlights against "
            f"`{base_ref}` (`{base_sha}`). You can highlight and comment either here or directly in "
            "`paper_BAFQMC/review/main.md`.*"
        ),
        sections=main_sections,
        base_ref=base_ref,
        base_sha=base_sha,
        counts=main_counts,
    )
    audit_markdown("review/main.md", main_repo_md)
    audit_markdown("main_review.md", main_art_md)

    # --- SM.tex ---
    sm_new_tex = (repo / "SM.tex").read_text(encoding="utf-8")
    sm_old_tex = git_output(repo, "show", f"{base_ref}:SM.tex")
    sm_base_units = parse_sm_units(sm_old_tex, None, None)
    sm_base_titles = extract_sm_section_titles(sm_old_tex)
    sm_sections, sm_eqs, sm_labels = parse_sm_units(sm_new_tex, labels, bibcites)
    sm_counts = annotate_sections(sm_sections, sm_base_units, sm_base_titles)

    sm_repo_md, sm_art_md = render_document(
        title="Supplemental Material: Sign-problem-free Bosonic Auxiliary Field Quantum Monte Carlo",
        subtitle_repo=(
            "*Synchronized KaTeX review mirror of [`SM.tex`](../SM.tex) with diff highlights "
            f"against `{base_ref}` (`{base_sha}`). Highlight any sentence or formula to leave inline "
            "comments; canonical edits are applied to `SM.tex`, compiled to `pdf/main.pdf`, "
            "`pdf/main-diff-round.pdf`, and `pdf/main-diff-main.pdf`, and refreshed via "
            "`scripts/sync-review.py` (see [`review/README.md`](README.md)).*"
        ),
        subtitle_artifact=(
            "*Synchronized KaTeX review copy matching "
            f"[SM.tex](file:///{repo_uri}/SM.tex) and the tracked repository mirror "
            f"[review/SM.md](file:///{repo_uri}/review/SM.md), with diff highlights against "
            f"`{base_ref}` (`{base_sha}`). You can highlight and comment either here or directly in "
            "`paper_BAFQMC/review/SM.md`.*"
        ),
        sections=sm_sections,
        base_ref=base_ref,
        base_sha=base_sha,
        counts=sm_counts,
    )
    audit_markdown("review/SM.md", sm_repo_md)
    audit_markdown("SM_review.md", sm_art_md)

    # Write LF-only outputs
    (repo / "review" / "main.md").write_bytes(main_repo_md.encode("utf-8"))
    (repo / "review" / "SM.md").write_bytes(sm_repo_md.encode("utf-8"))
    print(
        f"review/main.md: {main_eqs} eqs | vs {base_ref} ({base_sha}): "
        f"{main_counts[1]} modified, {main_counts[2]} new, {main_counts[0]} unchanged"
    )
    print(
        f"review/SM.md:   S{sm_eqs} eqs ({sm_labels} labels verified) | vs {base_ref} ({base_sha}): "
        f"{sm_counts[1]} modified, {sm_counts[2]} new, {sm_counts[0]} unchanged"
    )

    if args.artifact_dir:
        adir = pathlib.Path(args.artifact_dir)
        adir.mkdir(parents=True, exist_ok=True)
        (adir / "main_review.md").write_bytes(main_art_md.encode("utf-8"))
        (adir / "SM_review.md").write_bytes(sm_art_md.encode("utf-8"))
        print(f"Synced artifacts in {adir}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
