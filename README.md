<div align="center">

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="docs/assets/branding/hero-mobile-dark.svg?v=ultra7">
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="docs/assets/branding/hero-mobile-light.svg?v=ultra7">
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/branding/hero-dark.svg?v=ultra7">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/branding/hero-light.svg?v=ultra7">
  <img alt="Darzi Khata — tailor mascot measuring a customer at a clay shop counter with ceiling fan, mannequin, steam iron, chai cup, speech bubbles and phone app. Conceptual illustration, not a screenshot." src="docs/assets/branding/hero-light.svg?v=ultra7" width="100%">
</picture>

<br>

[![Vanilla JavaScript](https://img.shields.io/badge/JavaScript-88.0%25-F7DF1E?style=for-the-badge&logo=javascript&logoColor=2D3436)](docs/assets/charts/stats.svg?v=ultra7)
[![CSS Claymorphism](https://img.shields.io/badge/CSS-Claymorphism-1CB0F6?style=for-the-badge&logo=css3&logoColor=white)](style.css)
[![Supabase PostgreSQL](https://img.shields.io/badge/Backend-Supabase%20PostgreSQL-58CC02?style=for-the-badge&logo=supabase&logoColor=white)](db_schema.sql)
[![PWA Ready](https://img.shields.io/badge/App-PWA%20(manifest%20%2B%20sw.js)-FFC800?style=for-the-badge)](manifest.json)
[![Vercel Config](https://img.shields.io/badge/Deploy-Vercel%20SPA-3C3C3C?style=for-the-badge&logo=vercel&logoColor=white)](vercel.json)
[![3D Showcase](https://img.shields.io/badge/Interactive-3D%20Showcase-CE82FF?style=for-the-badge)](docs/showcase/index.html)
[![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey?style=for-the-badge)](#license--credits)

<br>

**A mobile-first, zero-build Progressive Web App for Pakistani tailor shops to manage customers (*Grahak*), measurements (*Naap*), orders, credit ledgers (*Udaar / Wasoli*), workers (*Karigars*), and 80mm thermal receipts — backed by Supabase PostgreSQL.**

[Meet the Shop](#meet-the-shop) · [Inside the Shop](#inside-the-shop) · [A Day in the Shop](#a-day-in-the-shop) · [The Story](#the-story-in-one-strip) · [Features](#key-features) · [Order Pipeline](#order-pipeline) · [Khata Ledger](#khata-ledger) · [Measurements](#measurements-naap) · [App Screens](#app-screens) · [WhatsApp Flow](#whatsapp-flow) · [Receipt](#receipt-close-up) · [Eid Rush](#eid-rush) · [Architecture](#architecture) · [Tech Stack](#tech-stack) · [Glossary](#glossary) · [Roadmap](#roadmap) · [Quick Start](#quick-start) · [Known Gaps](#known-repository-gaps)

</div>

<p align="center"><img src="docs/assets/decorations/divider.svg?v=ultra7" alt="Measuring-tape divider with needle thread and scissors" width="100%"></p>

## Overview

Tailor shops routinely juggle paper measurement books, loose order slips, and informal credit (*udaar*) notebooks. **Darzi Khata** (`درزی کھاتا`) replaces those scattered records with a Roman Urdu-friendly web app built in plain HTML, CSS, and JavaScript with no bundler or build step.

The UI follows a **Claymorphism** visual style (`style.css`) with a five-tab bottom navigation bar (`Home`, `Grahak`, `Orders`, `Khata`, `Report`), WhatsApp (`wa.me`) and `tel:` quick actions, a network-first service worker (`sw.js`), and a PostgreSQL schema (`db_schema.sql`) that computes order totals and updates customer ledger balances automatically via database triggers.

> **Honest Visual & Repo Status Note:** All banners, animations, and 3D views below are **conceptual / architectural visualizations** generated from the verified codebase—not live app screenshots. Because this repository is a flat root upload (`20` files, `0` subdirectories) and omits the router/Supabase bootstrap file (`js/app.js`) referenced by `index.html`, the live app cannot be executed directly without restoring `js/app.js` and aligning paths. See [Known Repository Gaps](#known-repository-gaps).

## Meet the Shop

<p align="center"><img src="docs/assets/branding/shopfront.svg?v=ultra7" alt="Conceptual Darzi Khata evening shopfront with neon DARZI KHATA signboard, striped awning, window-display kurtas, street lamps, passing rickshaw, chai dhaba sign, and tailor, customer and karigar characters" width="100%"></p>

<p align="center"><img src="docs/assets/diagrams/character-cards.svg?v=ultra7" alt="Conceptual mascot cards: Darzi the tailor, Grahak the customer, and Karigar the worker, labelled as illustrated mascots, not real people" width="100%"></p>

The Darzi, Grahak, and Karigar above are **conceptual mascots** for the real roles in the app (`customers.js`, `orders_v6.js`, `karigars.js`, `khata.js`) — illustrated characters, not real people and not live screenshots.

## Inside the Shop

<p align="center"><img src="docs/assets/diagrams/isometric-shop.svg?v=ultra7" alt="Isometric cutaway dollhouse of the conceptual Darzi Khata shop: kapra shelf, cutting table, silai row with two machines, fitting corner with mirror and parda, counter, and khata desk" width="100%"></p>

An isometric cutaway of the workflow the modules serve: kapra shelf → cutting table → silai row (karigars) → fitting corner → counter (udaar/wasoli) → khata desk. Conceptual dollhouse, not a floor plan of a real shop.

## A Day in the Shop

<p align="center"><img src="docs/assets/diagrams/day-in-shop.svg?v=ultra7" alt="Illustrative day timeline: subah shutter open, grahak arrives, naap, silai, wasoli, delivery, raat shutter band, with clock faces and sky changing per panel" width="100%"></p>

Subah shutter khulta hai, grahak kapra lata hai, naap hota hai, silai chalti hai, wasoli khate mein likhi jati hai, delivery hoti hai — aur raat ko shutter band. Times are illustrative; the steps map to the real modules below.

## The Story in One Strip

<p align="center"><img src="docs/assets/diagrams/at-a-glance.svg?v=ultra7" alt="Four steps: paper khata, phone app with five tabs, Supabase trigger brain, happy delivery with WhatsApp and receipt" width="100%"></p>

| Visual Asset | Type | Open / Inspect |
| --- | --- | --- |
| **Animated Hero (Dark / Light / Mobile)** | Clay skeuomorphic SVG scene, CSS motion | Automatically switches via `<picture>` above |
| **Shopfront + Character Cards** | Evening clay shopfront (neon sign, rickshaw, chai dhaba) and Darzi/Grahak/Karigar mascot cards | [`docs/assets/branding/shopfront.svg`](docs/assets/branding/shopfront.svg) |
| **Isometric Shop + Day Timeline** | Cutaway dollhouse of six shop corners and a subah-to-raat day strip | [`docs/assets/diagrams/isometric-shop.svg`](docs/assets/diagrams/isometric-shop.svg) · [`docs/assets/diagrams/day-in-shop.svg`](docs/assets/diagrams/day-in-shop.svg) |
| **Pipeline Animation** | Animated SVG (text never clips) | [`docs/assets/animations/pipeline-demo.svg`](docs/assets/animations/pipeline-demo.svg) |
| **Interactive 3D Showcase** | Three.js rotating spool, clay buttons, tech chips | [`docs/showcase/index.html`](docs/showcase/index.html) |

## Key Features

<p align="center"><img src="docs/assets/diagrams/features.svg?v=ultra7" alt="Eight module cards: Dashboard, Grahak, Naap, Orders, Khata, Karigars, Reports, Receipt, each with its source file" width="100%"></p>

Every feature below is verified directly against the source modules in this repository:

| Module | Source File | Verified Capabilities |
| --- | --- | --- |
| **Dashboard** | `dashboard.js` | Loads `dashboard_stats` KPI cards (*Aaj Ki Wasoli*, *Total Udaar*, pending/ready counts), today's deliveries from `today_deliveries`, and the 5 most recent `udaar` entries. |
| **Customers (*Grahak*)** | `customers.js` | Debounced search (`300 ms`), add/edit/delete forms, duplicate phone handling (Postgres error `23505`), direct `tel:` calling, and `wa.me` WhatsApp links. |
| **Measurements (*Naap*)** | `customers.js` | Dedicated `10`-field forms for `shalwar_kameez` and `kurta_pajama` (`lambai`, `chaati`, `kamar`, `kandha`, `bazoo`, `gala`, `teera`, `daaman`, `shalwar_lambai`, `paaincha`), plus a `6`-field generic fallback. |
| **Orders Pipeline** | `orders_v6.js` | Lists, filters, creates, updates, and deletes orders across 6 statuses (`pending` → `cutting` → `stitching` → `finishing` → `ready` → `delivered`). Supports shop cloth (`is_shop_cloth`, `cloth_rate`), karigar assignment, and WhatsApp sharing. |
| **Credit Ledger (*Khata*)** | `khata.js` | Splits customers into pending *Udaar* (`balance > 0`) and clear (`balance <= 0`), records `udaar` (debit) and `wasoli` (credit) entries, and formats Pakistani numbers (`0…` → `92…`) for `wa.me` reminders. |
| **Workers (*Karigars*)** | `karigars.js` | Manages tailors/workers by specialty (`gents`, `ladies`, `coat_pant`, `all`), views assigned orders, and tracks payments (*Tankhwah*, *Per Piece*, *Peshgi*, *Bonus*). |
| **Reports** | `reports.js` | Time-range tabs (`today`, `week`, `month`, `all`) summarizing order revenue, *wasoli*, *udaar*, top 5 pending *udaar* customers, monthly karigar payments, and a pure-CSS horizontal bar chart for top items. |
| **Thermal Receipts** | `receipt.js` | Exposes `window.printOrderReceipt(order)` to render an `80mm` monospace thermal receipt popup (`@media print`) with remaining balance calculation and auto-triggered printing. |
| **PWA & SPA Hosting** | `manifest.json`, `sw.js`, `vercel.json` | Installable portrait PWA shell with inline SVG scissor icon, network-first caching (`darzi-khata-v1`), and Vercel SPA rewrites (`/*` → `/index.html`). |

## Order Pipeline

<p align="center"><img src="docs/assets/diagrams/order-journey.svg?v=ultra7" alt="Six order stages on a stitched thread path: Pending, Cutting, Stitching, Finishing, Ready, Delivered" width="100%"></p>

## Khata Ledger

<p align="center"><img src="docs/assets/diagrams/khata-ledger.svg?v=ultra7" alt="Open khata book with Udaar credit page and Wasoli payment page, rupee coins and WhatsApp reminder" width="100%"></p>

## Measurements (Naap)

<p align="center"><img src="docs/assets/diagrams/measurements.svg?v=ultra7" alt="Kurta illustration with measuring tape and ten Naap field callouts" width="100%"></p>

## App Screens

<p align="center"><img src="docs/assets/diagrams/app-screens.svg?v=ultra7" alt="Five conceptual app screens Home Grahak Naap Orders Khata with demo data" width="100%"></p>

The five tabs illustrated from the verified modules (`dashboard.js`, `customers.js`, `orders_v6.js`, `khata.js`). Conceptual UI with demo values — not live screenshots.

## WhatsApp Flow

<p align="center"><img src="docs/assets/diagrams/whatsapp-flow.svg?v=ultra7" alt="WhatsApp demo chat order ready and udaar reminder masked number" width="100%"></p>

Order-ready pings and udaar reminders go through `wa.me` links (Pakistani numbers formatted `0…` → `92…`), with `tel:` calling beside them. Demo conversation, masked number, no real customer.

## Receipt Close-Up

<p align="center"><img src="docs/assets/diagrams/receipt-closeup.svg?v=ultra7" alt="Giant 80mm thermal receipt demo lines barcode PAID demo stamp" width="100%"></p>

`receipt.js` renders an 80mm monospace thermal receipt popup with remaining balance. Every amount here is demo; the hardcoded placeholder shop details are a known gap below.

## Eid Rush

<p align="center"><img src="docs/assets/diagrams/eid-rush.svg?v=ultra7" alt="Eid rush order board customer queue karigars sewing demo" width="100%"></p>

Season rush illustrated from the six-stage order pipeline — demo board and queue, no real orders.

## Architecture

<p align="center"><img src="docs/assets/diagrams/architecture.svg?v=ultra7" alt="Phone PWA connected through JavaScript modules to a Supabase PostgreSQL cylinder with triggers" width="100%"></p>

### Glowing Data Flow

<p align="center"><img src="docs/assets/diagrams/data-flow.svg?v=ultra7" alt="Order created, khata entry, trigger fires, balance sync, receipt and WhatsApp ping" width="100%"></p>

### Database Schema ER Map (`db_schema.sql`)

<p align="center"><img src="docs/assets/diagrams/database-er.svg?v=ultra7" alt="Five stitched table cards: customers, measurements, orders, khata_entries, karigars" width="100%"></p>

<details>
<summary><strong>View Mermaid ER Diagram (inline GitHub rendering)</strong></summary>

```mermaid
erDiagram
    customers ||--o{ measurements : "has"
    customers ||--o{ orders : "places"
    customers ||--o{ khata_entries : "records"
    karigars ||--o{ orders : "assigned to"
    karigars ||--o{ karigar_payments : "receives"
    orders ||--o{ khata_entries : "links"

    customers {
        uuid id PK
        text name
        text phone UK
        numeric balance
        numeric total_udaar
        numeric total_wasoli
    }
    orders {
        uuid id PK
        serial order_number
        uuid customer_id FK
        uuid karigar_id FK
        text status
        numeric total_amount "STORED generated"
    }
    khata_entries {
        uuid id PK
        uuid customer_id FK
        uuid order_id FK
        text type "udaar | wasoli"
        numeric amount
        numeric balance_after "Trigger snapshot"
    }
```

</details>

## Tech Stack

<p align="center"><img src="docs/assets/diagrams/tech-stack.svg?v=ultra7" alt="Verified tech stack clay bricks HTML CSS JavaScript Supabase PLpgSQL PWA Vercel WhatsApp" width="100%"></p>

Only verified technologies: zero-build HTML/CSS/JavaScript, Supabase PostgreSQL with PLpgSQL triggers, PWA shell, Vercel SPA rewrites, WhatsApp `wa.me`/`tel:` actions. CDN: `@supabase/supabase-js@2` and Google Fonts.

## Glossary

<p align="center"><img src="docs/assets/diagrams/glossary.svg?v=ultra7" alt="Roman Urdu glossary Grahak Naap Udaar Wasoli Karigar Tankhwah Peshgi Khata" width="100%"></p>

The Roman Urdu words the app actually uses, with plain-English meanings — *Tankhwah* (salary) and *Peshgi* (advance) come from `karigars.js` payment types.

## Verified Code Snippets (Extracted from Repo)

<details>
<summary><strong><code>db_schema.sql</code> — Automatic Customer Balance Trigger (PL/pgSQL)</strong></summary>

```sql
create or replace function public.update_customer_balance()
returns trigger as $$
begin
  if NEW.type = 'udaar' then
    update customers set
      balance = balance + NEW.amount,
      total_udaar = total_udaar + NEW.amount,
      updated_at = now()
    where id = NEW.customer_id;
  elsif NEW.type = 'wasoli' then
    update customers set
      balance = balance - NEW.amount,
      total_wasoli = total_wasoli + NEW.amount,
      updated_at = now()
    where id = NEW.customer_id;
  end if;

  update khata_entries
  set balance_after = (select balance from customers where id = NEW.customer_id)
  where id = NEW.id;

  return NEW;
end;
$$ language plpgsql;
```

</details>

<details>
<summary><strong><code>sw.js</code> — Network-First Service Worker</strong></summary>

```javascript
const CACHE_NAME = 'darzi-khata-v1';
const urlsToCache = ['/'];

self.addEventListener('fetch', event => {
    event.respondWith(
        fetch(event.request).catch(() => caches.match(event.request))
    );
});
```

</details>

<details>
<summary><strong><code>vercel.json</code> — Static SPA Rewrite</strong></summary>

```json
{
    "rewrites": [
        {
            "source": "/((?!api/.*).*)",
            "destination": "/index.html"
        }
    ]
}
```

</details>

## Quick Start

<p align="center"><img src="docs/assets/diagrams/terminal.svg?v=ultra7" alt="Terminal quick start: run schema, restore bootstrap, serve locally" width="100%"></p>

1. **Create database objects:** Open Supabase Dashboard → SQL Editor → New Query → run [`db_schema.sql`](db_schema.sql).
2. **Restore paths & bootstrap file:** See [`docs/installation.md`](docs/installation.md) for aligning `css/` + `js/` paths referenced by `index.html` and restoring the missing `js/app.js`.
3. **Run locally:**
   ```bash
   npx serve .
   ```
   Open `http://localhost:3000`.
4. **Deploy to Vercel:** See [`docs/deployment.md`](docs/deployment.md) (`vercel` / `vercel --prod`).

More detail: [Architecture](docs/architecture.md) · [Configuration](docs/configuration.md) · [Installation](docs/installation.md) · [Deployment](docs/deployment.md)

## Language & File Composition

<p align="center"><img src="docs/assets/charts/stats.svg?v=ultra7" alt="Language donut: JavaScript 88.0 percent, CSS 8.2, PLpgSQL 2.4, HTML 1.4, plus verified repo facts" width="100%"></p>

## Known Repository Gaps

Verified directly in the source code and documented honestly:

- **Missing `js/app.js` & flat root upload:** `index.html` references `css/style.css?v=4`, `js/app.js?v=4`, `js/modules/receipt.js?v=4`, and `js/pages/*.js?v=4`, while the repo stores files flat at root and omits `app.js`.
- **Route mismatch (`/customers/new` vs `/grahak/new`):** `dashboard.js` and `khata.js` link to `/customers/new`, whereas `customers.js` registers `/grahak/new`.
- **Legacy order module copies:** `orders.js`, `orders_v3.js`, `orders_v4.js`, and `orders_v5.js` account for ~104 KB (~47% of repo size) alongside the active `orders_v6.js`.
- **Hardcoded receipt placeholders:** `receipt.js` ships with `"DARZI KHATA"`, `"0300-1234567"`, and `"Main Bazaar, City Name"`.
- **Reports initial tab highlight:** `reports.js` references the implicit global `event?.target?.classList.add('active')`, clearing the active highlight on initial load until clicked.
- **HTML escaping & Supabase RLS:** Several templates interpolate database fields directly into `innerHTML`. Configure strict Row Level Security (RLS) policies in Supabase as noted in `DEPLOY.md`.
- **Duplicate helper:** `getRandomColor(name)` is defined separately in `customers.js`, `khata.js`, and `reports.js`.

## Roadmap

<p align="center"><img src="docs/assets/diagrams/roadmap.svg?v=ultra7" alt="Roadmap stitched road restore bootstrap align paths route fix RLS receipt settings tests" width="100%"></p>

The known gaps below as roadmap stops — restore `js/app.js`, align paths, one `/grahak/new` route, Supabase RLS hardening, real receipt shop details, module tests. No dates and no invented promises; order is illustrative.

## License & Credits

- **License:** No `LICENSE` file is present in the repository. All rights remain with the repository authors unless a license is added.
- **Repository:** [`Ayyano/darzi-khata-copy`](https://github.com/Ayyano/darzi-khata-copy) (commits by `M-Ayan-Ali` and `Ayyano`, Feb 13, 2026).
- **Author:** Muhammad Ayan Ali · [@Ayyano](https://github.com/Ayyano)
- **Runtime Dependencies:** Loaded via CDN in `index.html` — [`@supabase/supabase-js@2`](https://github.com/supabase/supabase-js) and Google Fonts (`Inter`, `Poppins`).

<p align="center"><img src="docs/assets/decorations/footer.svg?v=ultra7" alt="Darzi Khata shopfront footer with tailor and customer under a striped awning" width="100%"></p>
