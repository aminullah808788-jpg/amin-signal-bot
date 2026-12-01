AMIN SIGNAL BOT — QUANTEX API EDITION

WHAT THIS DOES
- Requests a Quotex signal from the QUANTEX Developer API.
- Supports EURUSD_otc, GBPUSD_otc, USDJPY_otc.
- Supports M1 and M5.
- Displays CALL as UP, PUT as DOWN, and no_signal as WAIT.
- Does not log in to Quotex or place trades.

IMPORTANT SECURITY
Never paste your API secret into index.html, GitHub source code, or chat.
Set it only as a private Environment Variable on your hosting service:
  QUANTEX_API_KEY = your full qx_live... secret

DEPLOYMENT
1. Upload the contents of this folder to your private GitHub repository.
2. On Render, create a new Web Service and connect that repository.
3. Build command: pip install -r requirements.txt
4. Start command: gunicorn app:app
5. In Render → Environment, add QUANTEX_API_KEY with your full API secret.
6. Deploy. Open the Render service URL.

VERIFY
Open https://YOUR-RENDER-SERVICE.onrender.com/api/health
It should say api_key_configured: true.
Then open the website and press GET SIGNAL.

QUANTEX API
Base URL: https://api.quantexbot.pro/v1
Signal endpoint: POST /signals
Required key permission: signals:read
The key in your screenshot is active and appears to include the live signals permission.
If the secret was not copied/saved at creation, use the dashboard's New secret action and replace the Environment Variable in Render. Do not send it to anyone.

NOTES
The API provider's plan must include live signals (Starter, Pro, or Business per its docs).
A signal can return no_signal; that means no setup was found at that moment.
Trading binary options is high risk. Signals are not guaranteed.
