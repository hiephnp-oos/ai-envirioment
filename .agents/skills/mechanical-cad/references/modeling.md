# Modeling in mm

Define origin, axes, assembly frame, datum faces and positive travel. Use local sketches with explicit alignment, named radii and axial stations. Revolve turned profiles, cut bores through both ends and apply edge breaks last. Re-select by geometric predicates and require the expected number of matches. Avoid face indices across revisions.

Use independent gauges for critical features. For a hole check axis, end circles, depth and surrounding material as well as a clear tool envelope. A larger cut can also clear the gauge. Check shoulder and seal land continuity after chamfering. For threads record standard, class, sex, pitch, engagement, relief, lead and whether represented by envelope, cosmetic callout or modeled flank. Never infer thread acceptance from OD.

Keep the original file read-only. Work from a copy, inspect parent transforms and replace only the intended instance. Preserve unaffected names, colors, locations and geometry. Export a single part as a labeled solid. Give different designs independent underlying solids even when geometrically identical, as shared STEP definitions can alias metadata.
