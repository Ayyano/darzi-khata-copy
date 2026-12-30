# Configuration Reference

All configuration in **Darzi Khata** (`Ayyano/darzi-khata-copy`) lives in static JSON, JavaScript, CSS, and SQL files at the repository root.

## 1. Web App Manifest (`manifest.json`)

| Key | Current Value | Purpose |
| --- | --- | --- |
| `name` | `"Darzi Khata - درزی کھاتا"` | Full installed PWA name |
| `short_name` | `"Darzi Khata"` | Home screen label |
| `description` | `"Tailor Shop Management App"` | App description |
| `start_url` | `"/"` | Launch entry URL |
| `display` | `"standalone"` | Hides browser chrome when installed |
| `background_color` | `"#F9FAFB"` | Splash screen background |
| `theme_color` | `"#2563EB"` | Status bar / toolbar tint |
| `orientation` | `"portrait"` | Locked portrait layout |
| `icons[0]` | Inline SVG (`✂`, `sizes: "any"`) | Zero-asset launcher icon |

## 2. Service Worker (`sw.js`)

- **Cache name:** `darzi-khata-v1`
- **Pre-cached URLs:** `['/']`
- **Strategy:** Network-first (`fetch(event.request).catch(() => caches.match(event.request))`)
- **Cleanup:** Deletes any cache key not equal to `CACHE_NAME` on the `activate` event.

## 3. Hosting Rewrites (`vercel.json`)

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

Routes all non-`/api/` paths to `/index.html` so client-side routes (`/grahak`, `/orders`, `/khata`, `/karigar`, `/report`) work on direct refresh.

## 4. Receipt Shop Metadata (`receipt.js`)

Update these three hardcoded placeholders before printing customer receipts:

```javascript
const shopName = "DARZI KHATA";
const shopPhone = "0300-1234567"; // Placeholder
const shopAddress = "Main Bazaar, City Name"; // Placeholder
```

## 5. Claymorphism Design Tokens (`style.css`)

Core `:root` CSS custom properties defined in `style.css` (`958` lines):

| Group | Variables | Primary Values |
| --- | --- | --- |
| Surfaces | `--bg`, `--bg-alt`, `--card-bg` | `#F0F4FF`, `#FFF8F0`, `#FFFFFF` |
| Actions | `--primary`, `--primary-light`, `--primary-dark` | `#4F7CFF`, `#8BABFF`, `#3A5FCC` |
| *Udaar* (Debit) | `--red`, `--red-light`, `--red-dark` | `#FF6B6B`, `#FF9B9B`, `#CC4F4F` |
| *Wasoli* (Credit) | `--green`, `--green-light`, `--green-dark` | `#51CF66`, `#8CE99A`, `#3DA84E` |
| Warning / Pending | `--orange`, `--orange-dark` | `#FF922B`, `#CC7422` |
| Finishing | `--purple`, `--purple-dark` | `#9775FA`, `#7A5ECC` |
| Typography | `--text-main`, `--text-secondary`, `--text-muted` | `#2D3436`, `#636E72`, `#B2BEC3` |
| Radii & Nav | `--radius`, `--radius-lg`, `--nav-height` | `24px`, `32px`, `80px` |

Note: `style.css` sets `font-family: 'Inter', sans-serif;` directly rather than via a CSS custom property.

## 6. Supabase Client Config (`js/app.js` — Missing in Repo)

`DEPLOY.md` states that Supabase API keys are configured client-side in `js/app.js`. That file is omitted from this repository copy. When restoring it:

- Initialize `@supabase/supabase-js@2` with your project URL and public `anon` key (never commit a `service_role` key).
- Enforce strict Row Level Security (RLS) policies on all six tables in `db_schema.sql`.
