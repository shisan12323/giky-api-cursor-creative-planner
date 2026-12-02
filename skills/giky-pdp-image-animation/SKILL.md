---
name: giky-pdp-image-animation
description: "An ecommerce team needs a subtle movement test from an approved product photo. Uses Giky API image-to-video with a live quote and an approval step."
---

# PDP packshot animation

Use this workflow when a user asks for the following outcome. An ecommerce team needs a subtle movement test from an approved product photo.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Packshot URL, allowed camera movement, crop and review requirements. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Start with a small motion range. Keep the first frame faithful to the packshot and assess SKU fidelity throughout.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return the clip and first/middle/last-frame review notes. Flag product or label drift. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Start from the provided packshot, slow short camera push-in, keep the product silhouette and label fixed and readable throughout.",
  "aspect_ratio": "1:1",
  "resolution": "720p",
  "duration_seconds": 5,
  "image_urls": [
    "https://example.com/approved-reference.png"
  ]
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
