# Frontend API smoke test

1. Set `window.API_BASE` in `assets/js/config.js` to the reachable Flask API origin (`https://…/api`); never put Supabase service-role credentials in frontend files.
2. Add at least one available product and matching stock row in Supabase, then confirm `GET /api/v1/products` returns it.
3. Register a customer, log in, and confirm the browser stores only `accessToken`, `refreshToken`, and `currentUser`; the role redirect should open the customer dashboard.
4. Browse products, add an item, and confirm `/api/v1/cart` reflects the server-side cart and navbar count. Change quantity, remove an item, and clear the cart.
5. Add an item again, enter a shipping address, and checkout. Confirm the request has a fresh `Idempotency-Key`, does not send user IDs or totals, and the response returns a transaction code. Retry with the same key to confirm the API returns the same transaction.
6. Confirm the customer dashboard shows server-provided order and spend data. Log in as a seeded admin and confirm admin dashboard statistics/transactions load.
7. Inspect browser network requests for `/api/v1` paths and bearer authorization on protected routes.

The backend must have valid Supabase URL/keys, required migrations applied, and Flask CORS configured for the frontend origin.

## Midtrans Snap payment (sandbox)

Prerequisites: Midtrans sandbox account → Dashboard → Settings → Access Keys (SB- prefixed server + client key). Flask BE `.env` gains `MIDTRANS_SERVER_KEY`, `MIDTRANS_CLIENT_KEY`, and for the local demo `MIDTRANS_NOTIFICATION_URL` (set after ngrok starts). Unset server key = checkout still works, no pay step (`payment_required: false`).

1. Start the Flask backend (`FLASK_DEBUG=1 python run.py`) and the FE (`python tools/serve.py`).
2. Start ngrok for the BE port (`ngrok http 5000`), copy the https URL, and set `MIDTRANS_NOTIFICATION_URL=<ngrok-url>/api/v1/payments/webhook` in the BE `.env`, then restart the BE. Per-transaction `notification_url` in the Snap token request means no Midtrans dashboard change is needed.
3. Add an item to the cart and checkout. The "Bayar Sekarang" Snap popup should open (sandbox QRIS/VA/card are fake).
4. Pay with any sandbox method. The popup's success callback fires; the FE then polls `GET /api/v1/payments/status?order_id=<transaction_code>` until the webhook flips the transaction to `paid`.
5. Close the popup early → the FE polls status for up to 30s; if the webhook has not landed, it reports the order as still awaiting payment (status endpoint stays authoritative).
6. Simulate failure: sandbox "deny" a transaction from the Midtrans dashboard → the webhook maps it to `cancelled`, restores stock, and the order stops being payable.
7. Admin flow: `POST /api/v1/payments/advance` with an admin token to move `paid → shipped → completed`; skipping a step returns 409.
8. Re-send the same webhook notification (Midtrans dashboard replay) → no duplicate stock restoration, no duplicate `order.paid` event.
