---
name: giky-game-store-atmosphere
description: "An indie studio needs an original mood clip while recording actual gameplay. Uses Giky API text-to-video with a live quote and an approval step."
---

# Game store atmosphere previsualization

Use this workflow when a user asks for the following outcome. An indie studio needs an original mood clip while recording actual gameplay.

**Service** [Giky API](https://gikyapi.com/) · [Model catalog](https://gikyapi.com/api/catalog) · [Hosted MCP setup](https://gikyapi.com/mcp-server/)

## Inputs

World concept, art direction, store placement and assets cleared for use. Work from the supplied brief and ask for any missing detail that affects the quote or the review.

## Workflow

1. Prepare the brief. Generate an original environmental concept with no HUD or apparent player inputs. Clearly identify the clip as previsualization in the handoff.
2. Read the live public catalog at https://gikyapi.com/api/catalog using an HTTPS GET or [the catalog reader](../../scripts/catalog.py). Inspect a model supporting the example input operation and verify its current operation schema, price row and availability. Supply only fields allowed by the live schema.
3. Return a plan and itemized USD and credit quote before any generation. Match operation, resolution, duration and all row conditions. Multiply second-based rates by duration and include any applicable per-input-image fee. If a price or setting is ambiguous, finish the plan and resolve the mismatch before quoting a runnable task.
4. Assemble the unsubmitted input and itemized quote for the selected model. Match the creative brief, constraints and acceptance criteria to the chosen configuration.
5. Return a mood reference with an explicit asset classification and suggested cut points. For a quote-only request return the plan, live settings and quote.

## Example model input

```json
{
  "prompt": "A slow view through an original floating greenhouse on a cloudy mountainside, gentle movement of plants and hanging ropes, no interfaces.",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "duration_seconds": 5
}
```

## Cost and availability

Catalog reads and this planning workflow are free. Quote published USD prices and credits at 100 credits per USD. Current availability and applicable configuration fees determine the estimate. Finish by returning the planned input and review checks.
