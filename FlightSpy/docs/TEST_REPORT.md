# FlightSpy 1.0 — QA report

- PASS: 12 automated Node.js tests. Includes Hebrew aliases/typos, metro airports, dates, midnight, validation, local/UTC normalization, live-adapter request contract (both gateways, mocked upstream), filtering, duplicate rows, missing fields, missing credentials, provider errors, throttling, demo, optional weather forecast.
- PASS: JavaScript syntax checks for Worker, provider, demo, airports and inline UI module.
- PASS: Chromium mobile DOM test at 390 × 844 and 320 × 640: Hebrew lookup, evening search, airline filter, result count, detail/map rendering, save, reopen, demo weather, theme change, direct flight-number search, no horizontal overflow or unhandled JS errors. Screenshots in this directory are actual renderings of the local demonstration.
- PASS: local Node HTTP server endpoints and assets.
- NOT RUN: authenticated live AeroDataBox call, live Open-Meteo call, Cloudflare account deployment, real-device PWA installation, native share sheet. No provider credentials or Cloudflare account access supplied. Browser URL navigation was blocked in this environment; Chromium UI was exercised through an injected local HTTP bridge and in-memory storage, with real Worker demo API responses. Standard-browser smoke script is supplied for post-deployment testing. No claim of verified live data or production deployment.
