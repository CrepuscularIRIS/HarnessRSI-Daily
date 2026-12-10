#!/usr/bin/env python3
"""selection-034 事实核对：把 SOURCE.md / 海报依赖的英文原句逐条在节选缓存里程序化定位（空白与标点旁空格不敏感）。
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
# ---- 摘要 / 引言 ----
"On AppWorld, the gap between them widens from 8.7 to 23.8 points over ten rounds.",
"Replaying identical saved candidate pools through different verifiers traces this loss to correct trajectories that a fixed verifier passes over",
"The solver stays frozen, ambiguous evidence is left unlabeled, and every verifier update must pass a one-use gate slice.",
"RVD improves realized accuracy over a pairwise prompted selector by a significant 4.7 points on AppWorld and 4.1 points on LiveCodeBench.",
"Routing by this boundary picked the better route in 8 of 9 prospective settings.",
"Standard evaluations report one end-to-end success rate per checkpoint, which mixes two quantities.",
"Coverage is the probability that at least one of candidates is correct, and realized accuracy is the probability that the selected candidate is correct.",
"Weaver measures the gap between them ( Saad-Falcon et al. 2025 )",
"A ten-round pilot that evolves a Qwen3-8B solver with GEPA finds this plateau on both AppWorld and LiveCodeBench, and the widening of the gap passes a prespecified paired bootstrap test.",
"Frozen-pool replay then holds the ordered candidates, their labels, and fixed and swaps only the verifier, so any recovery of is attributable to selection",
"stronger selectors on the same saved pools retrieve part of the lost accuracy",
"The loss is therefore missed rather than missing , and the selector is the component to improve.",
"A correct trajectory can already be in the pool and still be discarded by the selector, so solver progress need not become task success.",
"At task time, the current verifier commits to one candidate before any outcome is visible.",
"comes within 0.6 to 1.2 points of a closed GPT-5.5 judge using a 38M-parameter adapter",
"Recovery increases with both the initial headroom and the fraction of evidence available for labeling candidates.",
# ---- §2 平台期 ----
"We evolve a Qwen3-8B solver with GEPA for ten rounds on development tasks from AppWorld and LiveCodeBench.",
"the solver samples candidates per task with fixed decoding parameters, and we save every ordered pool and score it with one fixed self-verifier.",
"Five seeds vary generation and evolution, while task IDs, candidate count, verifier prompt, and environment version remain fixed.",
"For each pool, the official checker labels every candidate as correct or incorrect, and the fixed verifier selects one candidate.",
"With rounds 0 to 10 fixed in advance, we require the paired 95% bootstrap interval for to lie above zero.",
"On AppWorld, coverage rises from 39.0 to 57.6 while realized accuracy moves from 30.3 to 33.8, so the gap grows from 8.7 to 23.8 points.",
"On LiveCodeBench, coverage rises from 48.9 to 68.9 and realized accuracy from 43.8 to 50.9, widening the gap from 5.2 to 18.0 points.",
"The criterion holds with on AppWorld and on LiveCodeBench, and the plateau persists when the fixed verifier is the stronger GPT-5.5 judge",
"Oracle selection recovers exactly from every saved pool, which rules out checker and aggregation errors, so the loss lies in selection",
"breaking ties by the lowest index",
"Coverage depends on the solver, decoding, , task set, and checker, and realized accuracy also depends on the verifier, so we always report , , and together.",
"On a finite development slice, selection accuracy ( ) is the empirical analogue of . It guides verifier updates, while on untouched test pools remains the headline metric.",
"Frozen-pool replay fixes , , and every saved and changes only . Coverage then cannot change, so maximizing is equivalent to reducing .",
"The route comparison lacks this property, because solver adaptation changes the pools.",
"Headroom requires missed correct candidates in the pools, determinability requires enough labeled candidates, precision requires accurate labels, and transfer requires their ranking signal to carry over to untouched tasks.",
# ---- §3 RVD ----
"judges the claim that a candidate commits to, such as the player state that the Spotify request should produce, instead of overall task success.",
"It emits only if a state or test check covers that claim and every check on it passes, emits 0 only if a failure on the claim is never recovered, and abstains with otherwise.",
"a pool whose candidates all pass or all fail the official checker can still yield pairs, and such pools supply 28% of the paired development tasks",
"Two reviewers audit the emitted labels on development data.",
"Audited precision is 95.5, 96.8, and 91.4% on AppWorld, LiveCodeBench, and SWE-bench Verified.",
"Each record stores its task, pool, and trajectory identifiers, evidence source, rule, and label, and is frozen before final evaluation.",
"The verifier reads only the task and the pre-commit candidate transcript, so it never sees the outcome of the task it selects for.",
"evaluates once on a fresh gate slice of 40 labeled development tasks",
"The checkpoint replaces the current verifier only when the lower bound of the paired 95% bootstrap interval for its improvement is positive.",
"When evidence is absent or ambiguous, abstains, no pairs form, and RVD keeps its last accepted verifier.",
"After rounds, is frozen and evaluated once on untouched test pools, which no earlier stage has read.",
"The loop starts from the pairwise prompted selector.",
# ---- §4 实验 ----
"The evaluation spans AppWorld ( Trivedi et al. 2024 ) , LiveCodeBench ( Jain et al. 2025 ) , and SWE-bench Verified",
"we freeze official versions and immutable 240-, 300-, and 500-task panels",
"Official execution outcomes define checker-relative coverage.",
"Realized accuracy on untouched test pools is the primary metric, coverage caps it, and label precision and yield audit the evidence policy.",
"Qwen3-8B ( Yang et al. 2025 ) is the main solver and verifier base.",
"the RVD verifier is a rank-16 LoRA adapter with 38M trainable parameters on this frozen base",
"Static self-verification gives a naive reference, and oracle selection gives the coverage ceiling.",
"A frozen GPT-5.5 snapshot ( gpt-5.5-2026-04-23 ) ( OpenAI 2026 ) serves as a stronger closed judge.",
"GEPA ( Agrawal et al. 2026 ) and AgentFlow ( Li et al. 2026 ) are the solver and harness routes in the budget-accounted comparison of Table 3 .",
"final-test tasks never affect evidence rules, prompts, gates, or training",
"The frozen-pool table reports five-seed means and standard deviations.",
"they use a 10,000-replicate hierarchical bootstrap with Holm-adjusted -values",
"Route and cross-model results report three-seed means.",
"The pilot, frozen test, diagnostic replay, route, and ablation pools are generated separately, so values are compared within each set",
"Averages, gains, and ratios use unrounded means.",
"Table 2 replays every selector on the same candidate pools, so coverage is fixed and every difference in comes from selection.",
"Among open-weight selectors, RVD reaches the highest average accuracy, 47.4 against 44.2 for the strongest baseline, the pairwise prompted selector, and 42.9 and 43.1 for the aggregated and learned verifiers of Weaver and V-STaR.",
"Its gains of 4.7 points on AppWorld and 4.1 points on LiveCodeBench remain significant after Holm adjustment, and averaged over the three benchmarks RVD recovers 23.8% of the headroom that the prompted selector leaves below oracle coverage.",
"The gain is largest where correct candidates are rarest.",
"On AppWorld test pools with 1–2, 3–5, and 6–7 of 8 candidates correct, RVD gains 11.7, 8.6, and 4.6 points.",
"On SWE-bench Verified, sparse supervision limits the gain to 0.8 points.",
"The benchmark's headroom of 11.8 points is close to the 11.2 of LiveCodeBench, but only 18% of its eligible candidates receive labels, against 46% on AppWorld.",
"Label noise and model capacity are not the bottleneck, since precision is 91.4% and a 32B base reaches 34.9.",
"RVD comes within 0.6 to 1.2 points of the closed GPT-5.5 judge, a difference that is not statistically significant, while training only 38M parameters on an 8B base.",
"at a cost of 6.2 extra GPU-hours on AppWorld",
"Solver routes raise coverage, and AgentFlow reaches the highest coverage on every benchmark. RVD raises realized accuracy at base-solver coverage.",
"On AppWorld, it gains 9.8 points over no adaptation against 6.9 for GEPA at its own budget, whereas on LiveCodeBench and SWE-bench Verified GEPA gains more, 7.8 and 4.8 points against 6.4 and 3.4.",
"Solver evolution also widens the verification gap on these route pools, by an average of 3.3 points for GEPA and 4.0 for AgentFlow over no adaptation.",
"The two kinds of adaptation combine well, as GEPA + RVD reaches the highest realized accuracy on all three benchmarks, at 47.6, 61.4, and 35.0.",
"From the initial to the evolved solver, the gain from RVD grows from 4.5 to 10.9 points on AppWorld, from 2.1 to 10.8 on LiveCodeBench, and from 4.2 to 5.3 on SWE-bench Verified.",
"The initial verifier here is the pilot's fixed self-verifier, a weaker reference than the pairwise prompted selector of Table 2 .",
"The same pattern holds against a strong fixed judge.",
"raises yield from 46.0 to 91.0% but lowers precision from 95.5 to 84.2%",
"precise labels matter more than many labels",
"With clean labels, removing it changes by only 0.3 to 0.5 points.",
"The shuffled-evidence row disables the gate to force updates and falls to 36.2, whereas the gated run stays at the 40.5 baseline.",
"On a static pool, one-shot training already captures most of the gain",
"where full RVD reaches 45.3 and 62.3 and the pairwise prompted selector 40.5 and 58.4",
"only final-goal labels (28%) reuse checker components",
# ---- 结论 / Limitations ----
"Reporting coverage and realized accuracy together turns the choice between evolving the solver and distilling the verifier into a decision measured on development pools, and in a first prospective test this decision picked the better route in 8 of 9 settings.",
"solver evolution can produce a Verification Plateau, in which coverage rises while realized accuracy lags behind, even under a strong fixed judge",
"RVD recovers missed candidates and cannot create absent ones, so it needs pools with headroom and completed tasks whose evidence transfers to later selection.",
"Feedback without an auditable signal, such as subjective quality judgments, lies outside its scope.",
"In such settings, a prompted or closed judge remains the default, and frozen-pool diagnosis still applies on a small labeled replay subset.",
"Each benchmark needs its own evidence policy, validated on development data and frozen before testing.",
"The SWE-bench Verified gain is not statistically significant, one-shot training obtains most of the static-pool improvement, and the routing test covers three benchmarks at three budgets, which does not support general resource-allocation or cost claims.",
# ---- 海报导语 / ⑤ 图（selection-034 补入，人工定位后转为程序化） ----
"Self-evolving agents improve by rewriting the skills, prompts, memories, and workflows of the solver that generates candidate trajectories.",
"these revisions mainly strengthen generation",
"adds the new pairs to an evidence buffer, trains a candidate checkpoint on",
]
miss = []
for q in Q:
    if norm(q) not in C: miss.append(q)
print({'pid': pid, 'cache_chars': len(cache), 'quotes': len(Q), 'hit': len(Q) - len(miss), 'miss': len(miss)})
for m in miss: print('MISS:', m)
sys.exit(1 if miss else 0)
