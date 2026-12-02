---
name: giky-product-launch-reveal
description: "A launch lead needs a stylized teaser before the final product footage is ready. Uses Giky API text-to-video with a live quote and an approval step."
---

# Product launch teaser

Use this workflow when a user asks for the following outcome. A launch lead needs a stylized teaser before the final product footage is ready.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Approved teaser theme, objects allowed in silhouette, runtime and disclosure rules. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Create a single reveal beat using lighting and abstract silhouettes. Reserve exact product footage for assets that come from the team.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a teaser clip candidate and timing notes for the final logo and copy overlays. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "An abstract unbranded rounded silhouette behind paper diffusion, slowly revealed by a moving band of soft light. Locked-off camera.",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration_seconds": 5
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
