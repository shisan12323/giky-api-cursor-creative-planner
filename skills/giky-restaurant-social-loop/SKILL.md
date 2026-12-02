---
name: giky-restaurant-social-loop
description: "A location marketer needs atmospheric footage for an event announcement. Uses Giky API text-to-video with a live quote and an approval step."
---

# Restaurant ambience loop candidates

Use this workflow when a user asks for the following outcome. A location marketer needs atmospheric footage for an event announcement.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Visual brief, placement, allowed venue details and desired motion. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Describe one stable camera move and bookend lighting. Use a fictional ambience unless the operator provides venue reference and approves the depiction.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a short clip with loop seam and visual stability notes, with space for real event details to be added later. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Slow continuous pan across an unbranded sunlit cafe table with mild steam and no people, steady exposure, no lettering.",
  "aspect_ratio": "9:16",
  "resolution": "720p",
  "duration_seconds": 5
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
