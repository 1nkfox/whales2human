# [NEW] Does a partner’s spatial word predict the next route term?

Owner: @SeiOkami with Codex. Pre-score reanalysis of the already-used HCRC Map Task annotations. No whale outcomes are in scope.

## Question and closest work

When a speaker next names a direction in the same dialogue, does their partner’s most recent direction word match that choice more often than the speaker’s own earlier direction word, after conditioning on the target speaker’s annotated dialogue-move class? The prediction is a positive partner-minus-self match advantage, with giver→follower and follower→giver reported separately. This is a human negative control for role-conditioned spatial-word transfer; it cannot show that whale calls have lexical meaning.

Closest work: #1533/T-1533 uses the first word of every run as an anonymous symbol in a role-pooled transition test; #2010/T-1533’s new role-direction check splits that same test by giver/follower direction and excludes move labels. #2045/T-2045 audits participant/map splits and lexical overlap, without a timed partner-word transition statistic. This plan tests an exact, predeclared spatial lexicon, aligned move labels and the target’s own prior word. All HCRC results are exploratory because the corpus was already used in T-1533 and T-2045.

## Data and eligibility

Use the pinned HCRC Map Task NXT v2.2 archive, SHA-256 `d6126b417d111233806c6319b0c3fbddf58fa0ccb9c80405ba87f760b9504416`, source S1533M, CC BY-SA 4.0. Keep the archive outside Git; publish aggregate derived counts only. Use all 128 dialogues. The dialogue’s participant group is the grouping unit (16 groups; group means reported, no claim of independent recordings). Speaker role is the corpus `who` value: `g` giver or `f` follower.

Use timed `tu` tokens with numeric start/end, `end ≥ start`, text matching lowercase `[a-z']+` after casefolding, punctuation flag not true, and POS code not `.` or `CD`, following T-1533. Spatial lexicon, fixed without corpus inspection: `left, right, straight, up, down, north, south, east, west`. Assign a token its enclosing move’s `label` only when exactly one distinct move label is aligned; drop tokens with zero or multiple labels. No audio or transcript excerpt is used or published.

An opportunity is a target spatial token t for which (a) the target has a prior spatial token b in `[t.start−30 s, t.start)`, (b) the other speaker has a spatial token a in `(b.end, t.start)`, and (c) a and b have different words. Choose the most recent a and b by end time; ties break by source file order. The pair’s candidates are the exact lower-case word in a (partner) and b (own history). Score each as 1 only if it exactly equals t’s word. Opportunity contribution is partner-match minus own-match. Stratify by `(target role, t’s move label)` and average eligible strata equally within each participant group; include strata with at least five opportunities. Require ≥20 opportunities in each of ≥12 of 16 groups and ≥4 eligible role×move strata overall, else report “inconclusive: coverage” with no relaxed rule.

## Comparison, shuffle, and decision

Primary statistic is the equal-weight mean of the 16 group means. Report each group and both role directions. As the move/context control, make 999 shuffles of partner candidate words without replacement within each dialogue × target role × partner-cue move label × target move label stratum with at least five opportunities, using `random.Random(20261223)`. Keep target words, own-history candidate, times, roles, move labels and opportunity counts fixed. Smaller-than-five shuffle cells stay fixed and do not enter group means. The shuffled statistic is the equal-weight mean of group means; the one-sided tail is `(1 + shuffles ≥ observed)/1000`.

Call this human control positive only if observed partner-minus-own advantage is >0, at least 12/16 group means are positive, and the shuffle tail is ≤0.05. Otherwise it fails to demonstrate this transfer at this corpus/lexicon/annotation resolution. The role-direction difference is descriptive, not a second success criterion. This comparison conditions on dialogue move and recent own spatial word but cannot rule out finer physical route progress, which the released annotation schema does not encode as timed direction steps. It therefore does not reproduce or supersede #2045’s route-disjoint audit.

## Replay and provenance

After plan clearance, write a standard-library parser and a separately written aggregate checker. Exact planned command: `python -I experiments/spatial_word_role.py --archive <private-path-to-hcrcmaptask.nxtformatv2-2.zip>`. Verify the archive digest before reading; a digest mismatch stops. The source has no audio in this archive. No source rows, words, names, locations or local paths may enter the public tree.

## Dated rule clarification — 2026-12-23, after an exploratory implementation check

The first exploratory script used shuffle cells without target role and included opportunities from cells smaller than five in the group means. It therefore did not implement the planned comparison and its provisional output is not a result. The script was corrected before the scored replay: include target role in each shuffle stratum so giver→follower and follower→giver candidate words cannot exchange; shuffle only strata with at least five opportunities and exclude smaller cells from group means. The corrected replay is the planned result. Both versions and the discrepancy will be reported in the result note.
