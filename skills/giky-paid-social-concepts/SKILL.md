---
name: giky-paid-social-concepts
description: "A media buyer needs backgrounds for an A/B test across two paid-social angles. Uses Giky API text-to-image with a live quote and an approval step."
---

# Paid social concept variants

Use this workflow when a user asks for the following outcome. A media buyer needs backgrounds for an A/B test across two paid-social angles.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Audience, placement, two test hypotheses, visual style and controlled variable. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Hold framing and product role constant. Generate separate hypotheses with space for copy that will be added after generation.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return each variation against its hypothesis and identify the changed creative variable. Keep ad copy and claims outside the asset. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Overhead arrangement of plain reusable bottles with a clean blue background and a clear upper third for approved text.",
  "aspect_ratio": "1:1",
  "resolution": "2K"
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
