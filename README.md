<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/branding/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/branding/hero-light.svg">
  <img alt="Darzi Khata — Tailor Shop Management PWA (animated banner)" src="docs/assets/branding/hero-light.svg" width="100%">
</picture>

<br>

[![Vanilla JavaScript](https://img.shields.io/badge/JavaScript-88.0%25-F7DF1E?style=flat-square&logo=javascript&logoColor=2D3436)](docs/assets/charts/languages.svg)
[![CSS](https://img.shields.io/badge/CSS-Claymorphism-4F7CFF?style=flat-square&logo=css3&logoColor=white)](style.css)
[![Supabase PostgreSQL](https://img.shields.io/badge/Backend-Supabase%20PostgreSQL-3ECF8E?style=flat-square&logo=supabase&logoColor=white)](db_schema.sql)
[![PWA Ready](https://img.shields.io/badge/App-PWA%20(manifest%20%2B%20sw.js)-51CF66?style=flat-square)](manifest.json)
[![Vercel Config](https://img.shields.io/badge/Deploy-Vercel%20SPA-000000?style=flat-square&logo=vercel&logoColor=white)](vercel.json)
[![3D Showcase](https://img.shields.io/badge/Interactive-3D%20Showcase-9775FA?style=flat-square)](docs/showcase/index.html)
[![License](https://img.shields.io/badge/License-Not%20Specified-lightgrey?style=flat-square)](#license--credits)

<br>

**A mobile-first, zero-build Progressive Web App for Pakistani tailor shops to manage customers (*Grahak*), measurements (*Naap*), orders, credit ledgers (*Udaar / Wasoli*), workers (*Karigars*), and 80mm thermal receipts — backed by Supabase PostgreSQL.**

[Architecture](docs/architecture.md) · [Interactive 3D Showcase](docs/showcase/index.html) · [Installation](docs/installation.md) · [Configuration](docs/configuration.md) · [Deployment](docs/deployment.md)

</div>

<p align="center"><img src="docs/assets/decorations/divider.svg" alt="" width="100%"></p>

## Overview

Tailor shops routinely juggle paper measurement books, loose order slips, and informal credit (*udaar*) notebooks. **Darzi Khata** (`درزی کھاتا`) replaces those scattered records with a Roman Urdu-friendly web app built in plain HTML, CSS, and JavaScript with no bundler or build step.

The UI follows a **Claymorphism** visual style (`style.css`) with a five-tab bottom navigation bar (`Home`, `Grahak`, `Orders`, `Khata`, `Report`), WhatsApp (`wa.me`) and `tel:` quick actions, a network-first service worker (`sw.js`), and a PostgreSQL schema (`db_schema.sql`) that computes order totals and updates customer ledger balances automatically via database triggers.

> **Honest Visual & Repo Status Note:** All banners, animations, and 3D views below are **conceptual / architectural visualizations** generated from the verified codebase—not live app screenshots. Because this repository is a flat root upload (`20` files, `0` subdirectories) and omits the router/Supabase bootstrap file (`js/app.js`) referenced by `index.html`, the live app cannot be executed directly without restoring `js/app.js` and aligning paths. See [Known Repository Gaps](#known-repository-gaps).

## Interactive Preview & Pipeline Animation

<p align="center">
  <img src="docs/assets/animations/pipeline-demo.gif" alt="Conceptual animated GIF of Darzi Khata 6-stage order pipeline and ledger trigger sync" width="100%">
</p>

| Visual Asset | Type | Open / Inspect |
| --- | --- | --- |
| **Animated Hero (Dark / Light)** | Responsive SVG with CSS/SMIL motion | Automatically switches via `<picture>` above |
| **Pipeline & Trigger Demo** | Conceptual animated GIF (36 frames, 94.8 KB) | [`docs/assets/animations/pipeline-demo.gif`](docs/assets/animations/pipeline-demo.gif) |
| **Interactive 3D Architecture Showcase** | Self-contained HTML5 3D Canvas app (zero CDN) | [`docs/showcase/index.html`](docs/showcase/index.html) |

## Key Features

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

## Architecture & Technical Diagrams

### System Architecture

<p align="center">
  <img src="docs/assets/diagrams/architecture.svg" alt="Darzi Khata System Architecture Diagram" width="100%">
</p>

### 6-Stage Order Pipeline & Pricing Model

<p align="center">
  <img src="docs/assets/diagrams/order-pipeline.svg" alt="Darzi Khata 6-Stage Order Pipeline Diagram" width="100%">
</p>

### Order Creation to Ledger Balance Sync

<p align="center">
  <img src="docs/assets/diagrams/data-flow.svg" alt="Darzi Khata Order and Ledger Data Flow" width="100%">
</p>

### Database Schema ER Map (`db_schema.sql`)

<p align="center">
  <img src="docs/assets/diagrams/database-er.svg" alt="Darzi Khata PostgreSQL ER Diagram" width="100%">
</p>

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

1. **Create database objects:** Open Supabase Dashboard → SQL Editor → New Query → run [`db_schema.sql`](db_schema.sql).
2. **Restore paths & bootstrap file:** See [`docs/installation.md`](docs/installation.md) for aligning `css/` + `js/` paths referenced by `index.html` and restoring the missing `js/app.js`.
3. **Run locally:**
   ```bash
   npx serve .
   ```
   Open `http://localhost:3000`.
4. **Deploy to Vercel:** See [`docs/deployment.md`](docs/deployment.md) (`vercel` / `vercel --prod`).

## Language & File Composition

<p align="center">
  <img src="docs/assets/charts/languages.svg" alt="Language composition chart: JavaScript 88.0%, CSS 8.2%, PLpgSQL 2.4%, HTML 1.4%" width="100%">
</p>

<p align="center">
  <img src="docs/assets/charts/file-composition.svg" alt="Exact measured file size chart across all 20 root files" width="100%">
</p>

## Known Repository Gaps

Verified directly in the source code and documented honestly:

- **Missing `js/app.js` & flat root upload:** `index.html` references `css/style.css?v=4`, `js/app.js?v=4`, `js/modules/receipt.js?v=4`, and `js/pages/*.js?v=4`, while the repo stores files flat at root and omits `app.js`.
- **Route mismatch (`/customers/new` vs `/grahak/new`):** `dashboard.js` and `khata.js` link to `/customers/new`, whereas `customers.js` registers `/grahak/new`.
- **Legacy order module copies:** `orders.js`, `orders_v3.js`, `orders_v4.js`, and `orders_v5.js` account for ~104 KB (~47% of repo size) alongside the active `orders_v6.js`.
- **Hardcoded receipt placeholders:** `receipt.js` ships with `"DARZI KHATA"`, `"0300-1234567"`, and `"Main Bazaar, City Name"`.
- **Reports initial tab highlight:** `reports.js` references the implicit global `event?.target?.classList.add('active')`, clearing the active highlight on initial load until clicked.
- **HTML escaping & Supabase RLS:** Several templates interpolate database fields directly into `innerHTML`. Configure strict Row Level Security (RLS) policies in Supabase as noted in `DEPLOY.md`.
- **Duplicate helper:** `getRandomColor(name)` is defined separately in `customers.js`, `khata.js`, and `reports.js`.

## License & Credits

- **License:** No `LICENSE` file is present in the repository. All rights remain with the repository authors unless a license is added.
- **Repository:** [`Ayyano/darzi-khata-copy`](https://github.com/Ayyano/darzi-khata-copy) (commits by `M-Ayan-Ali` and `Ayyano`, Feb 13, 2026).
- **Runtime Dependencies:** Loaded via CDN in `index.html` — [`@supabase/supabase-js@2`](https://github.com/supabase/supabase-js) and Google Fonts (`Inter`, `Poppins`).

<p align="center"><img src="docs/assets/decorations/footer.svg" alt="Darzi Khata footer" width="100%"></p>
