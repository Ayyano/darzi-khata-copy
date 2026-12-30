# Installation, Remediation & Deployment Guide

This guide preserves the original setup and Vercel deployment instructions from the repository and adds a verification checklist for the current flat-root repository layout.

## Prerequisites

- A [Supabase](https://supabase.com/) project (PostgreSQL database)
- Node.js (for `npx serve .` or the Vercel CLI)
- A modern browser (Chrome, Edge, or Safari) for testing and PWA installation

## 1. Create the Supabase Database Schema

1. Open your **Supabase Dashboard**.
2. Go to **SQL Editor** (terminal icon `>_` in the sidebar).
3. Click **New Query**.
4. Copy the entire contents of [`../db_schema.sql`](../db_schema.sql), paste into the editor, and click **Run**.
5. Confirm that the following objects exist in the `public` schema:
   - Tables: `customers`, `measurements`, `karigars`, `orders`, `khata_entries`, `karigar_payments`
   - Views: `dashboard_stats`, `today_deliveries`
   - Function & trigger: `update_customer_balance()`, `on_khata_entry_created`

> **Security Note:** `DEPLOY.md` notes that Supabase keys are configured client-side in `js/app.js`. Enable and test Row Level Security (RLS) policies in Supabase before deploying to production.

## 2. Pre-Run Repository Checklist

Because files were uploaded flat to the root of `Ayyano/darzi-khata-copy`, review these items before serving the app:

1. **Match the paths expected by `index.html`** (or update the `<link>` / `<script>` paths in `index.html` to point to root files):
   - `css/style.css` ← `style.css`
   - `js/modules/receipt.js` ← `receipt.js`
   - `js/pages/dashboard.js` ← `dashboard.js`
   - `js/pages/customers.js` ← `customers.js`
   - `js/pages/orders_v6.js` ← `orders_v6.js`
   - `js/pages/khata.js` ← `khata.js`
   - `js/pages/karigars.js` ← `karigars.js`
   - `js/pages/reports.js` ← `reports.js`
2. **Provide `js/app.js`:** `index.html` loads `js/app.js?v=4`, which is missing from this repository. It needs to initialize the Supabase client and supply the router and shared helpers (`debounce`, `showConfirm`, etc.) expected by the page modules.
3. **Update thermal receipt shop details:** Replace the placeholders in `receipt.js` (`shopName`, `shopPhone`, `shopAddress`).
4. **Optional cleanup:**
   - Align `/customers/new` links in `dashboard.js` and `khata.js` with `/grahak/new` (registered in `customers.js`).
   - Archive or remove unused order iterations (`orders.js`, `orders_v3.js`, `orders_v4.js`, `orders_v5.js`).

## 3. Run Locally

From the project root:

```bash
npx serve .
```

Open `http://localhost:3000` in your browser.

## 4. Install as a Progressive Web App (PWA)

- **Desktop (Chrome / Edge):** Click the install icon in the address bar.
- **Android (Chrome):** Tap the menu (three dots) → **Add to Home Screen**.
- **iOS (Safari):** Tap **Share** → **Add to Home Screen**.

## 5. Deploy to Vercel

Optimized for static hosting via [`../vercel.json`](../vercel.json) (no build command; output directory is root).

### Option A: Vercel CLI

```bash
npm i -g vercel
vercel
# Production deployment:
vercel --prod
```

### Option B: Git Integration

1. Push the repository to GitHub, GitLab, or Bitbucket.
2. Open the [Vercel Dashboard](https://vercel.com) and select **Add New Project** → **Import**.
3. Keep the default static settings (no build command) and click **Deploy**.
