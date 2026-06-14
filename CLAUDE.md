# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

GPU cluster TPS calculator — roofline projection of LLM serving throughput. Single `.dc.html` app; no bundler, no framework install. Open `src/TPS Calculator.dc.html` in browser directly. React 18 loads from unpkg CDN at runtime.

## Run

```
# serve locally (avoid CORS issues with fetch in dc-runtime)
npx serve src
# or
python3 -m http.server 8080 --directory src
```

Then open `http://localhost:8080/TPS%20Calculator.dc.html`.

## DC Format (`.dc.html`)

`support.js` is the compiled `dc-runtime` — a React wrapper + template compiler. **Do not edit it directly.** Rebuild only if `dc-runtime/src/*.ts` changes:
```
cd dc-runtime && bun run build
```

Template lives inside `<x-dc>...</x-dc>`. Logic in `<script type="text/x-dc" data-dc-script>`. Class must extend `DCLogic`.

Key template directives:
- `{{ expr }}` — interpolate value or call handler
- `<sc-for list="{{ arr }}" as="item">` — loop
- `<sc-if value="{{ cond }}">` — conditional
- `<sc-helmet>` — inject into `<head>`
- `style-hover="..."` / `style-focus="..."` — pseudo-class styles
- `onClick="{{ handler }}"`, `onChange="{{ handler }}"` — events wired via `data-f` / `data-i` / `data-ti` on inputs

`renderVals()` returns the flat object the template renders against. `setState(patch)` triggers re-render.

## State Shape

```js
state = {
  cluster: { gpus, racks, tp, fp16, fp8, fp4, int8, hbm, bw, nvl, maxB },
  eff:     { mfuPre, mfuDec, mbu, ovh, nvlEff, util },
  nim:     { decGain, preGain, specGain, nemoBonus },
  power:   { rate, rackKW, pue, idle, hours },
  models:  [{ name, total, active, layers, dmodel, kvHeads, headDim, prec, kvPrec, kvOvr, prompt, output, stack }],
  workload:{ uMax, uAvg, burst, turns, tiers:[{name,share,think}] },
  auditIdx: 0
}
```

## Core Math (read before touching compute logic)

`compute(m)` — roofline per model, returns:
- `W` = weight bytes = `total_params × bytes/param`
- `budget` = `TP × HBM_cap × (1 − overhead)`
- `kvTok` = `2 × L × KV_heads × head_dim × bytes_kv` (or `kvOvr` for MLA models like DeepSeek/Kimi)
- `B` = batch = `min(⌊KV_budget / (kvTok × seq)⌋, maxB)`
- decode step = `max(compute_time, HBM_time) + all_reduce_time`
- MoE: FLOPs use `active` params; weight reads use `total` params

`computeLoad(r)` — demand (peak_users × duty_cycle) vs supply (replicas × util × B).

`computeCost(r)` — electricity $/Mtok at full load and at actual usage.

`buildAudit(m, r)` — full substituted-equation trace, sections A–G.

## Styles

`styles.css` defines CSS custom properties (`--accent`, `--mono`, etc.) and utility classes for a planned refactor. Current template uses **inline styles** throughout. When adding UI, either use inline styles (matching existing patterns) or add a class to `styles.css` and reference it — don't mix ad-hoc values with the token system.

Color palette root: `--accent: #0E5C4C` (green), `--bg: #F2F2EE`, `--ink: #1B1B18`. Fonts: IBM Plex Sans (UI) + IBM Plex Mono (numbers). Colors generated for model dots via `color(i)` → `oklch(0.5 0.115 ${215 + i*47})`.

## Model Library

`library()` method returns ~21 verified model specs. Models marked `*` are estimated/projected specs. `kvOvr > 0` means MLA architecture (DeepSeek, Kimi) — KV bytes/token are manually overridden, not computed from heads/dim.

## Goal

Expand into a full compute-value dashboard — help users understand what their GPU cluster is worth and what workloads it can serve. The roofline math is the foundation; new panels/views should reuse `compute()` / `computeLoad()` / `computeCost()` outputs.
