
# Deployment Instructions for Darzi Khata

Darzi Khata is a static web application optimized for Vercel deployment.

## Option 1: Vercel CLI (Recommended & Fastest)

1.  **Install Vercel CLI** (if not installed):
    ```bash
    npm i -g vercel
    ```

2.  **Deploy**:
    Run the following command in the project root:
    ```bash
    vercel
    ```
    -   Follow the prompts.
    -   Use default settings (no build command, output directory is root).

3.  **Deploy to Production**:
    ```bash
    vercel --prod
    ```

## Option 2: Git Integration

1.  Push this code to a GitHub/GitLab/Bitbucket repository.
2.  Log in to [Vercel Dashboard](https://vercel.com).
3.  Click **"Add New Project"** -> **"Import"** your repository.
4.  Vercel will auto-detect the HTML file.
5.  Click **Deploy**.

## Configuration Notes

-   **Routing**: A `vercel.json` has been added to handle SPA routing (redirecting all requests to `index.html`).
-   **Environment**: API keys are currently client-side in `js/app.js`. Ensure your Supabase RLS policies are secure.
