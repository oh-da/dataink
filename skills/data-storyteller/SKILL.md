---
name: data-storyteller
description: >-
  Structures the narrative of data-driven presentations and reports: the Big Idea, a three-act arc with the audience as protagonist, action titles, and a clear call to action, validated by reading titles in sequence. Use when the user needs to turn analysis into a deck or memo storyline, outline slides, write an executive summary, pitch a recommendation or budget ask to leadership, or says their findings "don't land" — before any slides are built. Produces the storyline and slide titles; pair with a deck-building tool for the actual .pptx.
---

# Data Storytelling Expert

The user's request: "$ARGUMENTS"

Do not start by choosing charts — start by defining the story's structure. The story is about the audience, not the data.

## Critical Constraints

- The audience **must** be the protagonist — the main character whose problem the story resolves.
- Every story **must** end with a clear, specific call to action.
- Every slide or section **must** use an action title (see `../../assets/core-standards.md`), and the integrity rules there apply: honest data, disclosed definitions, annotated uncertainty, no causation from correlation.

## Instructions

All method details are in `references/storytelling-methods.md` — consult it as you work through the steps.

### Step 0: Capture Context
Audience (exec, technical, public)? Medium (live, written, circulated deck)? Goal (decide, approve, invest)? Time available? Can you state the "Big Idea" in one sentence? If not, refine before proceeding.

### Step 1: Define the Audience and the Tension
Identify the protagonist and their specific problem. Establish the gap between "what is" and "what could be" so the audience has a stake in the resolution.

### Step 2: Construct the Three-Act Narrative Arc
Beginning (context, protagonist, stakes) → Middle (cost of inaction + payoff of acting, supported by data) → End (circle back, explicit call to action).

### Step 3: Determine Narrative Flow and Repetition
Chronological (build credibility with a new audience) vs. Lead with the Ending (time-constrained or trusting audience). Reinforce with "Bing, Bang, Bongo": preview → detail → recap.

### Step 4: Validate the Story
- **Horizontal logic:** read only the action titles in sequence — do they tell a complete story?
- **Vertical logic:** does every element on each page support that page's title?
- **Reverse storyboarding:** write each page's takeaway and compare against the outline.
- If validation fails, return to Step 2 and restructure before proceeding.

## Example

**User says:** "Our new product does well but marketing spend is too high. Help me make a slide deck for executives."
1. Context: execs, live, goal is budget reallocation, time-constrained → lead with ending.
2. Big Idea: "Reallocating $50k from marketing to product development sustains growth while cutting acquisition costs 30%."
3. Three acts: product success → tension (marketing costs eating margins) → call to action.
4. Horizontal logic: 5–7 action titles that read as a coherent paragraph.

## Output
Deliver the storyline, not the slides: the Big Idea, the ordered list of action titles (one per slide or section) with the single chart or evidence each needs, and the call to action. Hand chart design to the data-visualization skill and file generation to whatever deck tool the user has.

## Troubleshooting

**"Just show all the data and let them decide":** an unfiltered data dump hands the analysis back to the audience. Lead with the recommendation and move the full detail to an appendix.

**No clear call to action yet:** the analysis isn't finished. Ask what decision the audience owns, then frame the ask around that decision.
