# Self-host demo

A Next.js app and a FastAPI app that talk to a PostHog instance you already booted. Neither project is part of the PostHog pnpm workspace or the PostHog Python project.

## Env

Copy `web/.env.example` to `web/.env.local`, and `api/.env.example` to `api/.env`. The API loads `api/.env` on startup. A value already set in the shell wins. `seed.py` still reads the shell, not the API file.

- `POSTHOG_HOST` — this instance, for example `http://localhost:8010`
- `POSTHOG_PROJECT_TOKEN` — the project API key
- `POSTHOG_PERSONAL_API_KEY`: personal API key used by `seed.py` to create the flag and the experiment. The support widget does not use it.
- `POSTHOG_PROJECT_ID`: numeric project id, also read by `seed.py`.
- `NEXT_PUBLIC_POSTHOG_KEY` — the same project API key, for the browser
- `NEXT_PUBLIC_POSTHOG_HOST` — the same host, for the browser
- `NEXT_PUBLIC_DEMO_API` — the FastAPI origin, default `http://localhost:8099`
- `DEMO_DISTINCT_ID` / `NEXT_PUBLIC_DEMO_DISTINCT_ID` — default `demo-user`. The browser and the API must use the same value.

## Run

From phrocs (`hogli start`), select `self-host-demo-api` and `self-host-demo-web` and press `s`. They stay stopped until then. The API listens on `127.0.0.1:8099`. The web app listens on port 3000. It is a Next.js 16 App Router app. `next dev` and `next build` use Turbopack, and styles use Tailwind CSS. Export `POSTHOG_PROJECT_TOKEN` before starting the web process so `NEXT_PUBLIC_POSTHOG_KEY` is set. `seed.py` reads `POSTHOG_PERSONAL_API_KEY` and `POSTHOG_PROJECT_ID` from the shell.

By hand:

```bash
cd tools/self-host-demo/web && npm install && npm run dev
cd tools/self-host-demo/api && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && uvicorn main:app --host 127.0.0.1 --port 8099 --reload
python tools/self-host-demo/seed.py
```

`seed.py` creates the flag `demo-banner` (100% on) and the experiment `demo-checkout` with a mean metric on `demo_checkout_completed`.

## What to open in PostHog

- `/` — Activity, event `demo_cta_clicked`, and a product analytics funnel of `$pageview` → `demo_cta_clicked`. The browser event and the API event share `demo-user`.
- `/flags` — the banner follows `demo-banner`.
- `/experiment` — an exposure of `demo-checkout` and the event `demo_checkout_completed`.
- `/heatmap` — click the cells, then open the heatmap for that page. Each button has a stable `data-attr`.
- `/errors` — Error tracking. The browser issue has `$lib=posthog-js`. The API issue has `posthog-python`.
- `/metrics` — Metrics, series `demo_requests_total`, `service.name=self-host-demo`.
- `/support`: opens the in-app support widget. The widget uses the project API key already loaded in the browser. The conversation shows up in Conversations. Support has to be turned on for the project.
