---
name: giky-listing-variants
description: "A merchandising team needs mockups for approved colorways before a photo shoot. Uses Giky API image-to-image with a live quote and an approval step."
---

# SKU variant board

Use this workflow when a user asks for the following outcome. A merchandising team needs mockups for approved colorways before a photo shoot.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

One packshot, real color swatches, variant IDs and unchanged details. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Keep the reference angle and material. Use one brief per approved variant. Treat color fidelity and variant mapping as review criteria.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return images keyed to variant IDs, with a note where swatch fidelity needs human approval. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Keep the bag construction, hardware and angle. Change only the fabric to the approved navy swatch description. Keep the studio light neutral.",
  "aspect_ratio": "1:1",
  "resolution": "2K",
  "image_urls": [
    "https://example.com/approved-reference.png"
  ]
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
