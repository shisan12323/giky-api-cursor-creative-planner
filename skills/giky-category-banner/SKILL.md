---
name: giky-category-banner
description: "A retailer needs a visual that distinguishes a category on a collection page. Uses Giky API text-to-image with a live quote and an approval step."
---

# Category merchandising banner

Use this workflow when a user asks for the following outcome. A retailer needs a visual that distinguishes a category on a collection page.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Category, assortment traits, palette, overlay space and crop. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Design around the category rather than one promoted SKU. Avoid creating a depiction that can be mistaken for an exact item for sale.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a banner option and crop notes. Flag any image that appears to represent an actual listed SKU. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Assortment-inspired well-lit planning supplies on the lower right, simple abstract notebooks without labels, and pale green negative space.",
  "aspect_ratio": "16:9",
  "resolution": "2K"
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
