---
name: giky-catalog-detail-motion
description: "A merchandising editor needs a gentle movement shot of an approved texture or feature closeup. Uses Giky API image-to-video with a live quote and an approval step."
---

# Product detail macro clip

Use this workflow when a user asks for the following outcome. A merchandising editor needs a gentle movement shot of an approved texture or feature closeup.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Approved closeup URL, feature to preserve, framing and prohibited claims. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Limit motion to focus or a shallow camera slide. Compare texture, sheen and geometry with the reference when reviewing.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a feature clip with timecodes where the intended detail is visible and flag invented detail. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "From the supplied product detail photo, a very slow focus transition across the stitching while preserving the cloth pattern and stitch spacing.",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration_seconds": 5,
  "image_urls": [
    "https://example.com/approved-reference.png"
  ]
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
