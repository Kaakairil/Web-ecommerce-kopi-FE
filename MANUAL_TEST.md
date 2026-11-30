# Frontend API smoke test

1. Set `window.API_BASE` in `assets/js/config.js` to the reachable Flask API origin (`https://…/api`); never put Supabase service-role credentials in frontend files.
2. Add at least one available product and matching stock row in Supabase, then confirm `GET /api/v1/products` returns it.
3. Register a customer, log in, and confirm the browser stores only `accessToken`, `refreshToken`, and `currentUser`; the role redirect should open the customer dashboard.
4. Browse products, add an item, and confirm `/api/v1/cart` reflects the server-side cart and navbar count. Change quantity, remove an item, and clear the cart.
5. Add an item again, enter a shipping address, and checkout. Confirm the request has a fresh `Idempotency-Key`, does not send user IDs or totals, and the response returns a transaction code. Retry with the same key to confirm the API returns the same transaction.
6. Confirm the customer dashboard shows server-provided order and spend data. Log in as a seeded admin and confirm admin dashboard statistics/transactions load.
7. Inspect browser network requests for `/api/v1` paths and bearer authorization on protected routes.

The backend must have valid Supabase URL/keys, required migrations applied, and Flask CORS configured for the frontend origin.
