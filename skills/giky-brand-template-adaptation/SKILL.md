---
name: giky-brand-template-adaptation
description: "A creative operations team needs to adapt a licensed campaign visual to a new placement. Uses Giky API image-to-image with a live quote and an approval step."
---

# Brand campaign image adaptation

Use this workflow when a user asks for the following outcome. A creative operations team needs to adapt a licensed campaign visual to a new placement.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Licensed source URL, target placement, cropping and protected layout elements. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. List protected brand elements. Request reframing and composition adjustments, keeping approved text as a post-production overlay.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a placement-specific visual with side-by-side drift notes and the planned overlay area. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Extend the background up and down, preserve subject and lighting exactly, leave the upper quarter empty for approved copy.",
  "aspect_ratio": "9:16",
  "resolution": "2K",
  "image_urls": [
    "https://example.com/approved-reference.png"
  ]
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
