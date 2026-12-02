---
name: giky-event-motion-backdrop
description: "An event producer needs moving background footage for a stage or livestream overlay. Uses Giky API text-to-video with a live quote and an approval step."
---

# Event motion backdrop

Use this workflow when a user asks for the following outcome. An event producer needs moving background footage for a stage or livestream overlay.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Screen crop, approved palette, title-safe area and motion intensity. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Keep the center calm and choose slow motion to preserve overlay contrast. Compare start and end frames before suggesting a loop.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a backdrop candidate and annotate title clearance, motion and loop suitability. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Slow soft fabric waves at the screen edges, charcoal gradient with blue accents, static dark center, no words.",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration_seconds": 5
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
