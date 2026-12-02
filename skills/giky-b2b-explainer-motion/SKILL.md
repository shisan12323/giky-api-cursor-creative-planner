---
name: giky-b2b-explainer-motion
description: "A B2B video editor needs a conceptual cutaway for a narrated workflow. Uses Giky API text-to-video with a live quote and an approval step."
---

# B2B explainer cutaway

Use this workflow when a user asks for the following outcome. A B2B video editor needs a conceptual cutaway for a narrated workflow.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Narration beat, approved metaphor, aspect ratio and desired transition. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Give the clip one action that tracks the narration. Use visual objects and motion without inventing a dashboard or product UI.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a cutaway with in/out cues and an editorial note describing the intended narration fit. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Three translucent tiles align in sequence on a neutral plane, subtle tracking shot, clean light, no letters or interface controls.",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration_seconds": 5
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
