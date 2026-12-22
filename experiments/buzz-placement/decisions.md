# T-1208 · Decisions and checks

1. [Plan](https://github.com/SeiOkami/whales2human/commit/7aaa457eff5cb6e080bca44ccb757561c2fc35d7)
   and [draft #1208](https://github.com/DenisSergeevitch/whales2human/pull/1208)
   before scoring. [Scorer](https://github.com/SeiOkami/whales2human/commit/2c7fb7ed373aa5e23626435386c2953fc6d3db59)
   tested against all ten placements of two marked minutes in five,
   with and without adding 40 to every logit. Then froze and pushed
   before the run. S148M for fitting, S160W for scoring. Both spent.
2. On 2,874 minutes, 76 mixed stretches in four pairs, H to D placement
   .380203 → .378862 nats per minute. Three pairs improved, resample
   range for saving −.001403 to +.003867. C to F .378418 → .376899.
   Reversing X gave .383586. Shifting A −15 / +15 s gave H minus D
   +.001700 / −.000615. **Inconclusive on the planned clock control.**
   The largest change was on 259. The split by B's last flag also
   left an apparent gain. No change to forecasts or verdict.
3. **Post hoc, before the following diagnostics.** The directional
   clock stress changes which minutes qualify and cannot describe
   one physical offset in both directions. Following
   [#1180](https://github.com/DenisSergeevitch/whales2human/pull/1180),
   intersect B targets across the three alignments and break at gaps.
   Use −15, 0, +15 s for the first tag relative to its partner and
   the opposite sign for the other direction. Enumerate all 81 settings,
   report extremes and sign reversals. Also check the same common rows
   under the original directional stresses. These are sensitivity
   calculations with no probabilities assigned to clock settings.
4. A shared dive phase could still explain placement within a long
   stretch. Keeping all original predictions and denominators, repeat
   the split inside five-minute blocks ([T-547](../../theories/current/buzz-within.md)),
   with all five origins relative to each stretch start. Report the
   range and support, including the effect of dropping pair 259.
   No scan for a winning window or claim of an independent test.
