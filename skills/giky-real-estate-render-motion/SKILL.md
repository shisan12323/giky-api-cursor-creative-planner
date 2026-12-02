---
name: giky-real-estate-render-motion
description: "A property marketer needs movement from a client-approved architectural render. Uses Giky API image-to-video with a live quote and an approval step."
---

# Property render motion concept

Use this workflow when a user asks for the following outcome. A property marketer needs movement from a client-approved architectural render.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Rights-cleared render, fixture and layout details, intended motion and disclosure. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Use a subtle movement without traversing unseen rooms. The editor must compare layout and fixtures and label the result as a visualization.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a render-based concept clip with fidelity and disclosure notes. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Use the approved rendering as the first frame. Make a restrained lateral camera move; preserve walls, windows, fixtures and floor plan.",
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
