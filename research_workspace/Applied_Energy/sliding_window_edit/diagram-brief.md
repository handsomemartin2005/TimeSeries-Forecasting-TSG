# Sliding-window replacement brief

User goal: draw the clearer sliding-window representation in the supplied editable framework.

Sources: the supplied draw.io file determines layout, labels, colors and typography. The two chat images are conceptual comparison references, not exact-replication targets. The preceding accepted proposal determines the replacement: equal overlapping 2D windows on one time series, with a rightward time axis.

Requirements: replace only window_illustration; preserve the original framework's other cells. Save a revised desktop copy. All replacement components must be editable draw.io primitives. Export and inspect the full figure and a focused crop.

Semantic model: three equal windows at increasing horizontal positions share portions of one schematic time series. A thin arrow below indicates increasing time t. The central window is emphasized. The existing scoring arrow still means window scoring and positional weighting; no new algorithmic data flow is inferred.

Style: Times New Roman; pale blue window fills, blue borders and series; dark navy scoring arrow from original. Replacement fits x=48..211, y=349..419. No window length or stride variables are added because the source does not define them and the space is small.

Assumptions: the line is schematic, not empirical data; the diagram illustrates overlap without asserting a numeric window length or stride. Source images elsewhere remain unchanged.
