# Core Standards — Shared Rules for All DataInk Skills

These rules apply to every chart, dashboard, infographic, table, and report. Individual skills reference this file instead of restating them.

## Accessibility (non-negotiable)

- Never use color as the sole encoding — always pair with labels, patterns, markers, or position.
- WCAG AA contrast: **4.5:1** for text (3:1 for large text ≥18pt or bold ≥14pt); **3:1** for data marks (lines, bars, points) against background and adjacent colors. This includes *muted* series — de-emphasized is not invisible. Use `#8C8C8C` (3.4:1 on white) as the default muted grey, not lighter greys like `#B0B0B0` (2.2:1). Purely structural ink (axis lines, gridlines, panel rules) is exempt and can stay lighter.
- Default to CVD-safe palettes — see `accessible-palettes.md`. Verify programmatically with `check_palette.py '#hex1,#hex2,...'` from the plugin's `scripts/` directory (each SKILL.md gives the exact invocation path).
- For web/BI/screen-reader contexts, draft alt text stating the chart type, key pattern, and primary insight.

## Integrity (non-negotiable)

- Bar charts always have a zero baseline.
- Never use 3D graphics or secondary (right-hand) y-axes — split into two charts sharing the x-axis instead.
- Avoid pie/donut charts. If the user insists: ≤5 slices, direct labels, sorted by size — and suggest a sorted bar chart as the preferred alternative.
- Annotate uncertainty where applicable. Define metrics clearly. Never imply causation from correlation.

## Emphasis and hierarchy

- **10% rule:** highlight at most 10% of the visual surface; mute everything else to grey. Over-highlighting = no highlighting.
- **Action titles:** state the insight ("Sales dropped 12% after stockout"), not the topic ("Q3 Sales").
- Direct-label series instead of legends when ≤5 series. Label axes with units and time grain.
- Horizontal text only — no diagonal labels. Left-justify text — no center alignment.

## Branding workflow

1. Check `brand-colors.md` and `brand-fonts.md` (this directory). They ship with `[Insert …]` placeholders — treat placeholders as "no brand defined."
2. **If filled in:** use 1–2 brand highlight colors; mute everything else. If the brand color is too light against the background, substitute bold black or a complementary dark color.
3. **If not filled in:** muted grey `#8C8C8C` + one highlight `#0072B2` (CVD-safe blue). For multiple categories, use the white-background-safe subset in `accessible-palettes.md`.
4. Dark backgrounds reverse the contrast rules: dark baseline, white/bright highlights.

## Validation

- **"Where are your eyes drawn?" test:** look away, look back — your gaze must land on the intended insight first. If not, reduce competing elements and strengthen the focal point.
- Verify contrast deterministically with `check_contrast.py '#FG' '#BG'` from the plugin's `scripts/` directory (each SKILL.md gives the exact invocation path).
