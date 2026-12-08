# Tanay Vasishtha

**Independent AI builder.** I ship agents and tools for problems where a wrong answer costs money or a life: duplicate payments, drug shortages, snakebite first aid at 2am in a village.

Every project below has a demo you can run or watch, an eval script, and a README that shows the numbers, including where it falls short.

21 · India · building in public on [X](https://x.com/TanayVasishtha)

### Selected work

| Project | What it does | Result |
|---|---|---|
| [**Provenance**](https://github.com/tanayvasishtha/provenance) | When a drug runs short, checks whether the substitute a pharmacist picks is made in the same plant, using a graph of FDA records. | For 14 of 18 drugs in shortage, the substitute with the most similar label shares a plant with the original. [Demo](https://youtu.be/jQsp9cDahSg) |
| [**Reckon**](https://github.com/tanayvasishtha/Reckon) | Reviews duplicate-payment alerts before a payment run and dismisses the false ones with evidence, so finance teams read a short queue instead of thousands. | Precision 0.40 → 0.72 against a rules-only baseline on the same public ledgers. [Devpost](https://devpost.com/software/reckon) |
| [**Farm Emergency Line**](https://github.com/tanayvasishtha/farm-emergency-line) | Voice first aid for rural Maharashtra. Say what happened in Marathi, Hindi or Kannada and hear what to do, plus the nearest hospital that can treat it. | Covers 15 emergencies. Medical text is fixed from national guidelines; no model writes advice. [Live](https://farm-emergency-line.onrender.com) · [Demo](https://youtu.be/FuI7I5Y7Hdk) |
| [**Porch Ledger**](https://github.com/tanayvasishtha/porch-ledger) | Turns Ring doorbell events into visits you can read on Fire TV. Strands agents on Amazon Bedrock, MCP, AWS SAM. | About 60% fewer notifications than alerting on every event, across 1,200 scripted scenarios. Opened an [upstream pull request](https://github.com/AmazonAppDev/ring-api-helloworld/pull/42) with a tested example for the Ring API sample. |
| [**Sidework**](https://github.com/tanayvasishtha/Sidework) | Splits a restaurant tip pool under federal tip law and pays staff the same night with PayPal Payouts. An agent proposes the split; a rules engine checks it to the cent. | [Live](https://sidework-0i01.onrender.com) |
| [**Relisted**](https://github.com/tanayvasishtha/Relisted) | Finds US-recalled products still on sale by running the recall photo through Google Lens. | 1,716 store listings on 453 stores across 44 recalls. [Live](https://tanayvasishtha.github.io/Relisted/) |

More: [Onhand](https://github.com/tanayvasishtha/Onhand-G2) (a Google Sheet queried by voice on Even Realities G2 glasses), [Waterline](https://github.com/tanayvasishtha/waterline) (reads river gauges from USGS cameras with OpenCV 5 and flags sensor drift), [Bowdle](https://github.com/tanayvasishtha/Bowdle) (multiplayer browser bow shooter), [FileGizmo](https://filegizmo.com) (PDF and image tools that run in the browser, no uploads).

### Stack

Python, TypeScript, React, FastAPI, Node. AWS (Lambda, Bedrock, DynamoDB), OpenAI API, OpenCV, FalkorDB, Postgres.

### Elsewhere

[X](https://x.com/TanayVasishtha) · [LinkedIn](https://linkedin.com/in/tanayvasishtha) · [YouTube](https://youtube.com/@TanayVasishtha) · tanayvasishtha@gmail.com
