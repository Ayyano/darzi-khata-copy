# ✂️ Darzi Khata - Setup Guide

Your tailor shop management app is ready! Follow these steps to set up the database and start using it.

## 1. Set Up Database
Since the app uses Supabase, you need to create the tables in your project.

1.  Open your [Supabase Dashboard](https://supabase.com/dashboard).
2.  Go to the **SQL Editor** (sidebar icon looking like terminal `>_`).
3.  Click **New Query**.
4.  Copy the entire content of the `db_schema.sql` file in your project folder.
5.  Paste it into the SQL Editor and click **Run**.

This will create all necessary tables (`customers`, `measurements`, `orders`, `khata_entries`, `karigars`, `karigar_payments`) and views (`dashboard_stats`, `today_deliveries`).

## 2. Run the App
To run the app on your computer:

```bash
npx serve .
```

Then open `http://localhost:3000` in your browser.

## 3. Install as App (PWA)
You can install this as a native-like app on your phone or desktop:
-   **Desktop (Chrome/Edge):** Click the install icon in the address bar.
-   **Mobile (Chrome on Android):** Tap the menu (three dots) -> "Add to Home Screen".
-   **Mobile (Safari on iOS):** Tap Share -> "Add to Home Screen".

## 4. Features Checklist
-   **Dashboard:** Quick stats, today's deliveries, recent udaar.
-   **Grahak (Customers):** searchable list, add/edit, call/whatsapp directly.
-   **Naap (Measurements):** Specific forms for Shalwar Kameez, Pant Shirt, Coat/Waistcoat, Ladies Suit.
-   **Orders:** Track status (Cutting -> Stitching -> Ready -> Delivered), generate receipts.
-   **Khata:** Record Udaar (Debit) and Wasoli (Credit), view ledger.
-   **Karigars:** Manage workers, assign orders, track payments (salary/per piece).
-   **Reports:** See daily/monthly income and expenses.

Enjoy using Darzi Khata! 🧵
