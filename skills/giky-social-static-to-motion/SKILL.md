---
name: giky-social-static-to-motion
description: "A paid social team needs a motion version of an approved static concept. Uses Giky API image-to-video with a live quote and an approval step."
---

# Campaign static-to-motion

Use this workflow when a user asks for the following outcome. A paid social team needs a motion version of an approved static concept.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Approved creative URL, platform crop, logo and text overlay rules. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Separate the motion plate from final logo or text where possible. Keep meaningful assets anchored and preview the first second for readability.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return the clip and overlay timing notes, with any brand text drift marked for review. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Begin with the approved visual, animate only the background light and keep the foreground product and its position stable.",
  "aspect_ratio": "9:16",
  "resolution": "720p",
  "duration_seconds": 5,
  "image_urls": [
    "https://example.com/approved-reference.png"
  ]
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
