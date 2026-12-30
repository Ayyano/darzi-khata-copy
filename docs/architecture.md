# Architecture & Module Reference

This document details the actual runtime design, client-side routes, database schema, and known technical caveats of **Darzi Khata** (`Ayyano/darzi-khata-copy`).

## 1. Runtime & Design System

- **Execution Model:** Zero-build static Single-Page Application (SPA) loaded from `index.html`.
- **Backend SDK:** `@supabase/supabase-js@2` loaded from jsDelivr CDN (`index.html`).
- **Fonts:** `Inter` (`400`, `500`, `600`, `700`) and `Poppins` (`600`, `700`, `800`) via Google Fonts.
- **Styling (`style.css`):** `958` lines (`828` loc, `17.8 KB`) implementing a Claymorphism palette via CSS custom properties in `:root`:
  - Primary actions: `--primary: #4F7CFF`, `--primary-dark: #3A5FCC`
  - *Udaar* (debit/credit): `--red: #FF6B6B`, `--red-dark: #CC4F4F`
  - *Wasoli* (payment received): `--green: #51CF66`, `--green-dark: #3DA84E`
  - Pending/warning: `--orange: #FF922B`, finishing: `--purple: #9775FA`
  - Surfaces: `--bg: #F0F4FF`, `--bg-alt: #FFF8F0`, `--card-bg: #FFFFFF`
- **PWA Shell:**
  - `manifest.json` (`494 B`) sets `display: "standalone"`, `orientation: "portrait"`, `theme_color: "#2563EB"`, and an inline SVG scissor icon.
  - `sw.js` (`23` lines) uses a **network-first** fetch strategy falling back to cache (`darzi-khata-v1`), caching `/` on install and deleting old cache keys on activate.
  - `vercel.json` rewrites `/((?!api/.*).*)` to `/index.html`.

## 2. Client-Side Route Map

| Route | Handler | Module | Notes |
| --- | --- | --- | --- |
| `/` | `renderDashboard` | `dashboard.js` | Bottom nav tab: **Home** |
| `/grahak` | `renderCustomerList` | `customers.js` | Bottom nav tab: **Grahak** |
| `/grahak/new` | `renderCustomerForm` | `customers.js` | Registration form |
| `/grahak/:id` | `renderCustomerDetail` | `customers.js` | Tabs: measurements, orders, khata link |
| `/grahak/:id/edit` | `renderCustomerEditForm` | `customers.js` | Edit customer details |
| `/orders` | `renderOrderList` | `orders_v6.js` | Bottom nav tab: **Orders** |
| `/orders/new` | `renderNewOrder` | `orders_v6.js` | Order creation & karigar assignment |
| `/orders/:id` | `renderOrderDetail` | `orders_v6.js` | Status pipeline, print receipt, WhatsApp |
| `/khata` | `renderKhataMain` | `khata.js` | Bottom nav tab: **Khata** |
| `/khata/:customerId` | `renderKhataDetail` | `khata.js` | Customer ledger & modal entry |
| `/karigar` | `renderKarigarList` | `karigars.js` | Worker directory |
| `/karigar/new` | `renderKarigarForm` | `karigars.js` | Add worker & specialty |
| `/karigar/:id` | `renderKarigarDetail` | `karigars.js` | Assigned orders & payment history |
| `/report` | `renderReports` | `reports.js` | Bottom nav tab: **Report** |

> **Route Mismatch:** `dashboard.js` and `khata.js` trigger navigation to `/customers/new`, while `customers.js` registers `/grahak/new`.

## 3. Active Module Breakdown

| File | Lines (LOC) | Size | Supabase Tables / Views Used | Key Exports / Functions |
| --- | --- | --- | --- | --- |
| `dashboard.js` | 184 (164) | 6.75 KB | `dashboard_stats`, `today_deliveries`, `khata_entries` | `initDashboardRoutes`, `renderDashboard`, `loadDashboardStats`, `loadTodayDeliveries`, `loadRecentUdaar` |
| `customers.js` | 422 (368) | 18.5 KB | `customers`, `measurements`, `orders` | `initCustomerRoutes`, `saveCustomer`, `updateCustomer`, `getMeasurementFields`, `window.saveMeasurement`, `window.deleteCustomer` |
| `orders_v6.js` | 583 (514) | 23.8 KB | `orders`, `customers`, `karigars`, `khata_entries` | `initOrderRoutes`, `renderPipeline`, `window.selectKapra`, `window.calculateOrderTotal`, `window.saveOrder`, `window.updateOrderStatus`, `window.shareWhatsApp` |
| `khata.js` | 347 (301) | 14.3 KB | `customers`, `khata_entries` | `initKhataRoutes`, `loadKhataCustomers`, `loadKhataEntries`, `window.openKhataModal`, `window.saveKhataEntry` |
| `karigars.js` | 256 (225) | 11.1 KB | `karigars`, `orders`, `karigar_payments` | `initKarigarRoutes`, `loadKarigarOrders`, `loadKarigarPayments`, `window.saveKarigar`, `window.saveKarigarPayment`, `window.deleteKarigar` |
| `reports.js` | 173 (147) | 7.11 KB | `orders`, `khata_entries`, `customers`, `karigars`, `karigar_payments` | `initReportRoutes`, `window.loadReportData`, `loadUdaarReport`, `loadKarigarReport` |
| `receipt.js` | 121 (108) | 4.34 KB | None | `window.printOrderReceipt` |

### Legacy Order Module Iterations

These files sit in the repository root alongside the active `orders_v6.js` (not referenced by `index.html`):

| File | Lines (LOC) | Size | Notes |
| --- | --- | --- | --- |
| `orders.js` | 641 (570) | 24.9 KB | Pre-Claymorphism (`class="page"`), inline `window.generateReceipt`. |
| `orders_v3.js` | 645 (574) | 26.3 KB | Adds debug `console.log`/`warn`/`error` statements; inline receipt. |
| `orders_v4.js` | 645 (574) | 26.3 KB | Same line count and size as `v3`; cache-busting bump. |
| `orders_v5.js` | 649 (578) | 26.5 KB | Adds `receipt.js` integration while keeping pre-Claymorphism layout. |

## 4. Database Schema (`db_schema.sql`)

### Tables

1. **`public.customers`** — `id` (UUID PK), `created_at`, `name` (NOT NULL), `phone` (UNIQUE), `address`, `balance` (`> 0` udaar receivable, `< 0` advance payable), `total_udaar`, `total_wasoli`, `updated_at`.
2. **`public.measurements`** — `id` (UUID PK), `customer_id` (FK → `customers`, ON DELETE CASCADE), `type` (e.g., `shalwar_kameez`, `pant_shirt`), common fields (`lambai`, `chaati`, `kamar`, `kandha`, `bazoo`, `gala`, `teera`, `daaman`), specific fields (`shalwar_lambai`, `paaincha`, `ghutan`, `raan`, `seat`, `mori`), `design_notes`.
3. **`public.karigars`** — `id` (UUID PK), `name`, `phone`, `specialty` (`gents`, `ladies`, `coat_pant`, `all`), `is_active`.
4. **`public.orders`** — `id` (UUID PK), `order_number` (`serial`), `customer_id` (FK, cascade), `karigar_id` (FK, set null), `status` (`pending`, `cutting`, `stitching`, `finishing`, `ready`, `delivered`), `item_type`, `quantity`, `description`, `is_shop_cloth`, `stitching_rate`, `cloth_rate`, `other_charges`, `discount`, `total_amount` (`GENERATED ALWAYS AS ((stitching_rate + cloth_rate + other_charges - discount) * quantity) STORED`), `advance_paid`, `delivery_date`, `completed_at`.
5. **`public.khata_entries`** — `id` (UUID PK), `customer_id` (FK, cascade), `order_id` (FK → `orders`, set null), `type` (`udaar` | `wasoli`), `amount`, `description`, `balance_after` (snapshot populated by trigger).
6. **`public.karigar_payments`** — `id` (UUID PK), `karigar_id` (FK, cascade), `amount`, `type` (`salary`, `per_piece`, `advance`, `bonus`), `description`.

### Views

- **`public.dashboard_stats`** — Aggregates `aaj_ki_wasoli`, `total_udaar_pending`, `pending_orders`, and `tayyar_orders`.
- **`public.today_deliveries`** — Joins `orders` and `customers` where `delivery_date = current_date` and `status != 'delivered'`.

### Trigger & Function

- **`public.update_customer_balance()`** fired by **`on_khata_entry_created`** (`AFTER INSERT ON public.khata_entries`):
  - For `NEW.type = 'udaar'`: increments `customers.balance` and `customers.total_udaar`.
  - For `NEW.type = 'wasoli'`: decrements `customers.balance` and increments `customers.total_wasoli`.
  - Updates `khata_entries.balance_after` with the resulting customer balance snapshot.

## 5. Audit Findings & Technical Debt

- **Missing `js/app.js` and folder structure mismatch:** `index.html` references `css/style.css?v=4`, `js/app.js?v=4`, `js/modules/receipt.js?v=4`, and `js/pages/*.js?v=4`, but the repository stores all files flat at the root and omits `app.js`.
- **Popup blocking risk in `receipt.js`:** `window.open('', '_blank', 'width=400,height=600')` calls `win.document.write(html)` without checking if `win` is `null`.
- **Client-side aggregation in `reports.js`:** Monthly `karigar_payments` are fetched and summed client-side (acknowledged in source comments as demo-oriented).
- **Implicit global `event`:** `window.loadReportData(range)` in `reports.js` calls `event?.target?.classList.add('active')`, leaving tabs unhighlighted on programmatic initial load.
- **Unescaped template interpolation:** Views such as `dashboard.js` interpolate database strings (e.g., `customer_name`) directly into `innerHTML`.
- **Duplicated utility:** `getRandomColor(name)` appears independently in `customers.js`, `khata.js`, and `reports.js`.
