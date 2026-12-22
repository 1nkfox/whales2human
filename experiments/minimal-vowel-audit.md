# Post-selection checks for #1312

The frozen screen found six eligible edges, all using one of two i
calls on 085a. The two disjoint examples include three starts before
the decision. Inspection of their source locators shows overlap. This
motivates the following diagnostics, after seeing outcomes. Keep the
original rule and scores. No new forecast or reserved data.

1. Enumerate all six edges, independent of the chosen matching. Recompute
   the gap, duration, depth, pitch and follow-up timing from the original
   files. Count all valid next-role comparisons and all edges without
   another marked series overlapping either cue, including a series that
   started earlier. Stress depth and pitch alignment by one sample each way.
2. Check whether a single unusual click carries the spectral contrast.
   Recompute centered log spectral RMS separately at every position
   (same band as #215), compare with same-label pairs passing the primary
   limits in that REC and timing type. Descriptive only. Labels already
   depend on spectrum. A clean recording or independent ear cannot be
   inferred from the absence of an overlapping annotation.
