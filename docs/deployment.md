# Deployment Guide

Grounded directly in the repository's [`../DEPLOY.md`](../DEPLOY.md) and [`../vercel.json`](../vercel.json).

**Darzi Khata** is a static web application with no build step, optimized for Vercel hosting.

## Option 1: Vercel CLI

1. Install the Vercel CLI if not already installed:

   ```bash
   npm i -g vercel
   ```

2. Deploy from the project root (keep default settings: no build command, output directory is root):

   ```bash
   vercel
   ```

3. Deploy to production:

   ```bash
   vercel --prod
   ```

## Option 2: Git Integration

1. Push the repository to GitHub, GitLab, or Bitbucket.
2. Open the [Vercel Dashboard](https://vercel.com).
3. Select **Add New Project** → **Import** your repository.
4. Keep the default static HTML detection settings.
5. Click **Deploy**.

## Pre-Deployment Checklist

- Confirm [`../index.html`](../index.html) script/stylesheet paths match your directory layout (flat root vs `css/` and `js/` subfolders).
- Ensure `js/app.js` is restored with your Supabase project URL and public `anon` key.
- Run [`../db_schema.sql`](../db_schema.sql) in the Supabase SQL Editor.
- Configure Supabase **Row Level Security (RLS)** policies before serving real customer records.
- Customize `shopName`, `shopPhone`, and `shopAddress` inside [`../receipt.js`](../receipt.js).
