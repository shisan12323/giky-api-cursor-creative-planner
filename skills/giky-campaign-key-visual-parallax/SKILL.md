---
name: giky-campaign-key-visual-parallax
description: "A brand editor needs restrained parallax from an approved key visual for an email or homepage teaser. Uses Giky API image-to-video with a live quote and an approval step."
---

# Campaign key visual parallax

Use this workflow when a user asks for the following outcome. A brand editor needs restrained parallax from an approved key visual for an email or homepage teaser.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Rights-cleared key visual, foreground and background separation, crop and logo rules. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Describe which layer may move and hold the focal mark stationary. Keep motion away from the approved artwork at the crop edges.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a motion draft with a stable-frame recommendation for static fallback and a list of visible drift issues. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Use approved key visual as the opening composition, subtle background parallax only, keep the central subject locked and avoid revealing unseen areas.",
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
