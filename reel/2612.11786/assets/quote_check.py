#!/usr/bin/env python3
"""selection-034 事实核对：把 SOURCE.md / 海报依赖的英文原句逐条在节选缓存里程序化定位（空白与标点旁空格、弯直撇号不敏感）。
缓存由 HTML 转文本，全部数学被剥离：命中只证明"这句话这样写"，被剥离的数值仍不可见。
Usage: python3 assets/quote_check.py   （在 reel/<pid>/ 下；读 research/fulltext/<pid>.txt，只读）
"""
import re, pathlib, sys
pid = pathlib.Path('.').resolve().name
cache = (pathlib.Path(__file__).resolve().parents[3] / 'research' / 'fulltext' / f'{pid}.txt').read_text(encoding='utf-8')
def norm(s):
    s = re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u2018', "'")
    s = re.sub(r'\s+([(),.;:?!\-\u2013])', r'\1', s)
    s = re.sub(r'([()])\s+', r'\1', s)
    return s.strip().lower()
C = norm(cache)
Q = [
# ---- 摘要 ----
"Reflective prompt optimizers combine three potential sources of improvement: generating many feedback-guided prompt candidates, carrying feedback information across rounds, and allowing later candidates to inherit earlier edits.",
"To separate these effects, we first compare a lineage-enabled optimizer with a budget-matched root-reset policy that generates every revision from the initial prompt.",
"independent revisions often match lineage-enabled search, showing that inheritance is not automatically responsible for the gains of reflective prompt optimization.",
"Independent revisions are typically sufficient when feedback is specific to individual examples or can be incorporated in a single step, whereas lineage helps when solving one stage reveals reusable feedback about the next.",
"we find that this benefit comes from preserving feedback across rounds: restarting from the original prompt with all feedback revealed so far matches or outperforms continuing from the latest revision.",
"These findings motivate an adaptive optimizer that allocates compute between parallel root revisions and sequential descendants based on early feedback.",
"We provide a preliminary study toward that goal using a lightweight two-round probe that shows a promising signal on our task suite.",
# ---- §1 ----
"Many optimizers retain the revisions in a candidate pool and allow a later proposal to build on an earlier one",
"This creates a lineage of edits.",
"The lineage may accumulate useful changes, but it also makes search sequential: a descendant cannot be proposed until its parent has been generated and evaluated.",
"While depth is the more intuitive way to accumulate prompt edits, breadth is useful when independent revisions can expose different solutions in parallel.",
"We implement this comparison using GEPA\u2019s Pareto-based parent-selection procedure ( Agrawal et al., 2025 ) , while holding the initial prompt, models, feedback, proposal budget, and evaluation schedule fixed.",
"its existing ablation shows that Pareto parent selection outperforms greedy and beam selection, it does not identify whether lineage itself is beneficial compared to root reset.",
"This paper examines whether (or when) the inheritance is necessary.",
"We show that on the four tasks in GEPA\u2019s candidate-selection ablation and for both mid-tier and frontier models, the lineage-enabled policy affects held-out score only modestly (Section 5.1 ).",
"This intuition is confirmed by a controlled three-arm experiment that separately varies access to the cumulative feedback transcript and access to the edited parent prompt.",
"confirm with feedback controls that matching history removes the lineage advantage",
"The paper is a preliminary empirical step toward adaptive breadth\u2013depth allocation.",
# ---- §3.1 ----
"Each arm gets the same total number of proposals.",
"After each run , it picks a final prompt on validation data.",
"The reported lineage advantage is the mean paired test-score difference on a fixed data split across runs",
"Paired arms share the initial prompt, models, decoding, feedback batches, evaluator, splits, acceptance rule, and proposal count. They differ only in the parent",
"Under root reset , every proposal revises the initial prompt , producing independent one-step alternatives that can be evaluated in parallel.",
"for each example, the highest-scoring candidates are marked as winners; dominated candidates are removed from the union of winners; and a parent is sampled from the remaining pool with probability proportional to its win count.",
"Descendants can then be selected as parents in later rounds.",
"The lineage-enabled search does not follow a single branch. It retains a pool of candidates and selects a parent from that pool at each iteration.",
"Thus, the lineage arm can combine independent root revisions with deeper refinement, whereas root reset generates every proposal from .",
"We use as a practical floor for the lineage advantage.",
"We label a configuration depth-positive if , breadth-sufficient if , and inconclusive otherwise. We call this three-way rule the directional rule .",
# ---- §3.2 ----
"First, it is shared : a revision learned from one example improves the common prompt across examples.",
"Second, it is sequentially available : later requirements become known only in later rounds.",
"Third, it is unrecoverable upfront : later requirements cannot be inferred from the initial feedback alone.",
"Its advantage over a fresh root revision may therefore come from accumulated feedback, inherited prompt state, or both.",
"Every arm sees an explicit overall task description naming the possible constraint dimensions.",
"\u2022 Root-local: revise the initial prompt with only in every round;",
"\u2022 Root-history: revise with the cumulative transcript ; and",
"\u2022 Lineage-history: revise the selected descendant with the same .",
"The two history arms receive exactly the same transcript in each round.",
"We omit all other evaluator feedback from the model\u2019s reflection context, so it only gets the requirements from the fixed transcript.",
"The first contrast measures the benefit of giving a fresh root revision all feedback revealed in previous rounds.",
"The second measures the additional benefit of starting from the edited parent rather than the initial prompt when both revisions receive the same feedback history.",
# ---- §3.3 ----
"The probe uses three disjoint data roles: a feedback pool for reflections, a selection split for choosing an intermediate parent, and an evaluation split for comparing candidate ceilings.",
"1. Generate independent children of . Select the best child on the selection split.",
"2. Generate additional children of and children of .",
"We record the signed raw gap,",
"and the fraction of remaining room for improvement that lineage can recover,",
"(requiring lineage to recover at least 15% of the remaining performance gap left by the root arm)",
"The second cutoff is an uncalibrated heuristic used only to filter out weak relative gains in this proof of concept.",
# ---- §4 ----
"First, the GEPA tasks test the central root-versus-lineage comparison. Second, two controlled tasks let us study lineage under feedback structures whose properties are known by construction.",
"We divide the additional benchmarks into local-feedback tasks, where feedback is example-specific or usually usable in one revision, and shared-structure tasks, where reusable task knowledge may be revealed over several rounds.",
"The sequential word-transformation task applies ordered rules to a list of words. Feedback reveals the rules one at a time, allowing us to separate the benefit of accumulated feedback from that of inheriting an edited prompt.",
"The other is a structured extraction task using short descriptions of a person\u2019s name, age, and city.",
"Our primary mid-tier configuration uses deepseek-v4-flash-0731 as the task model and deepseek-v4-pro-0813 as the reflector. We repeat each comparison with a frontier-tier configuration using gpt-5.6-luna as the task model and gpt-5.6-terra as the reflector.",
"The GEPA reference-suite comparisons use six proposal iterations per arm; the remaining two-arm comparisons use eight. All use feedback minibatches of three examples and paired runs per model tier.",
"Final prompts are selected using validation data and evaluated once on 100 held-out test examples. The test data are never used to generate feedback or select prompts.",
"We report mean paired test-score differences with two-sided 95% paired- intervals (Appendix C ).",
"The information-matched word-transformation experiment ( Section 5.2 ) follows a separate protocol.",
"Every run uses disjoint panels of 12 training, 12 parent-selection, 12 validation, and 20 test examples.",
"Within each cell, all arms use the same data, minibatch schedule, models, decoding settings, proposal budget, and overall task description.",
# ---- §5.1 ----
"Across the four tasks that motivate our comparison, lineage shows no consistent advantage over independent root revisions (Table 2 ).",
"No task is depth-positive for either model pair, and the average advantage is small",
"Individual effects also vary in sign and precision. For example, HotpotQA is effectively tied under both tiers, whereas PUPA has a positive but wide interval for the mid-tier pair.",
"Overall this pattern shows that inheritance does not have reliable gains on these tasks.",
"The same near-zero pattern appears when we use GEPA\u2019s stricter rule of keeping only proposals that improve on the feedback examples",
# ---- §5.2 ----
"The results are consistent across the two model configurations (Table 3 ).",
"As more requirements are introduced, however, root-local remains limited by the first requirement, whereas both history arms approach the maximum score.",
"At , root-local sees only the uppercase rule and scores approximately .",
"Carrying the feedback history therefore improves performance by about for both model configurations.",
"Once the two history arms receive the same information, no consistent additional benefit from retaining the edited parent is observed in this controlled task.",
"Both history arms operate near the score ceiling, leaving little room to detect small gains",
"and DeepSeek-V4\u2019s wide intervals at and still span positive values above",
"In the full-specification control, where all exact requirements are available from the first round, root-history and lineage-history likewise perform near the ceiling (Appendix B ).",
"Both conditions point to the same conclusion for this construction: the gain comes from carrying newly revealed feedback across rounds rather than from keeping the edited prompt.",
# ---- §5.3 ----
"For local-feedback benchmarks, we also observed the same pattern of the controlled experiment (Table 4 ).",
"Lineage adds little on MBPP, where failures are specific to individual programs, or on function calling, where the required call format can usually be learned in one revision.",
"Across these two tasks, the mean lineage advantage ranges from to .",
"By contrast, structured extraction, TOP-v2, and MASSIVE reveal later task-wide feedback only after earlier requirements pass.",
"On these three tasks, mean lineage advantage jumps to \u2013 across both model tiers.",
"Before an output is in valid JSON format with the required keys, the evaluator reports only the formatting requirement. Once that stage is satisfied, it reveals field-level corrections, such as the rule that the output should report the person\u2019s age in the following year.",
"Because this rule applies across examples, a descendant can incorporate it while retaining what was learned about the output format. A fresh root revision receives feedback only from its current round and therefore cannot use a correction discovered earlier unless it independently discovers it again.",
"In TOP-v2, the evaluator progresses from tree format to top-level intent, slot labels, and exact structure. In MASSIVE, it progresses from output format to coarse scenario and fine-grained intent.",
"Across the tasks, larger lineage gains appear when progress exposes additional reusable information that can be carried into later rounds.",
"This is an empirical pattern rather than a general decision rule, but it identifies the feedback property that a future adaptive search policy would need to detect.",
"Because both evaluators reveal later corrections only after earlier checks pass, lineage could help by retaining useful edits, gaining access to later corrections, or both.",
"we run ten fresh paired mid-tier seeds with nine usable proposals per arm and unchanged scoring under three feedback conditions",
# ---- §6 ----
"Our comparison therefore measures the additional benefit of inheritance, not the total benefit of prompt optimization.",
"For example, root reset and lineage could both substantially outperform the initial prompt while performing similarly to each other.",
"On the controlled chain, the gain appears when later requirements are carried forward, but disappears when a fresh root revision receives the same transcript, showing that inherited prompt text itself supplies no consistent additional benefit.",
"The depth-positive tasks show that depth should not be dismissed outright: lineage is one practical way to preserve information that becomes available only after earlier stages succeed.",
"The results therefore suggest that lineage should add little when feedback is specific to individual examples, when all shared requirements are available from the beginning, or when they can be inferred in one revision.",
"Giving both policies all target information for the current batch reduces , but this feedback still covers only the current batch. When both policies instead receive the same history collected by lineage, root reset has higher mean scores on both tasks, although MASSIVE\u2019s interval includes zero.",
"Thus, a fresh root revision can use accumulated feedback without inheriting earlier prompt edits.",
"We expect lineage to be most useful when satisfying an early requirement unlocks feedback about a later requirement, so what is learned must be accumulated across multiple revisions.",
"An adaptive optimizer could choose between two actions: extending a lineage or resetting to the root. It could initially try both and then devote more proposals to the choice that continues to produce useful improvements.",
"The two-round probe is a preliminary offline version of that comparison: while it does not yet solve the routing problem, it shows that early differences between independent root revisions and inherited revisions are associated with the lineage advantage observed after full optimization.",
# ---- Responsible use ----
"The exploratory diagnostic is evaluated only as an offline analysis and is not presented as a deployment-ready routing method.",
# ---- selection-034 补入（人工定位后转为程序化） ----
"All arms solve the task when",
"The task applies equally weighted rules to an ordered word list: convert all words to uppercase, reverse the word order, append END, and prepend BEGIN",
"First-failure feedback: This is the feedback rule used by our original staged evaluator where each policy receives feedback on th",
]
miss = []
for q in Q:
    if norm(q) not in C: miss.append(q)
print({'pid': pid, 'cache_chars': len(cache), 'quotes': len(Q), 'hit': len(Q) - len(miss), 'miss': len(miss)})
for m in miss: print('MISS:', m)
# 数值剥落实况：缓存正文里出现的阿拉伯数字串（证明哪些数字可见）
nums = sorted(set(re.findall(r'(?<![\w.\-])\d+(?:\.\d+)?%?', cache)))
print({'digits_visible_in_cache': nums})
sys.exit(1 if miss else 0)
