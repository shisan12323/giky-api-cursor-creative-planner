---
name: giky-sku-lifestyle
description: "A merchant needs a PDP lifestyle hero using an approved packshot. Uses Giky API image-to-image with a live quote and an approval step."
---

# SKU lifestyle concept

Use this workflow when a user asks for the following outcome. A merchant needs a PDP lifestyle hero using an approved packshot.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Packshot URL, SKU, intended location and safe crop. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Match silhouette, logo and packaging colors to the packshot. Ask for the proposed scene when surface or scale would imply a product claim.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Provide a hero option and a SKU-to-image record. Reject the image if label, count or product shape changes. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "An amber hand-soap bottle on light limestone with soft natural shadows and space on the right. Preserve label layout and bottle silhouette.",
  "aspect_ratio": "1:1",
  "resolution": "2K",
  "image_urls": [
    "https://example.com/approved-reference.png"
  ]
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
