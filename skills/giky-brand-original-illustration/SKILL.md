---
name: giky-brand-original-illustration
description: "A marketing team needs an original article illustration for an abstract concept. Uses Giky API text-to-image with a live quote and an approval step."
---

# Editorial brand illustration

Use this workflow when a user asks for the following outcome. A marketing team needs an original article illustration for an abstract concept.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

Article thesis, target reader, approved palette and concepts to depict. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Translate one key relationship into a visual composition. Remove fabricated charts, numbers and quoted text from the prompt.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a visual, a caption option and alt text. Treat depicted imagery as illustration. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "Editorial illustration with three folded strips connecting separate workstations, muted cobalt and cream, graphic shadows, no text.",
  "aspect_ratio": "3:2",
  "resolution": "2K"
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
