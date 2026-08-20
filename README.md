# Physics Solver

A responsive physics calculator with a FastAPI backend and a static HTML/CSS/JavaScript frontend.

## Features

- Velocity, acceleration, force, work, and power calculations
- Dynamic formula labels and equations
- Input validation and friendly errors
- Light and dark mode with saved preference
- Session calculation history
- Copyable result summaries
- Responsive desktop and mobile layout

## Project structure

```text
physics_solver/
|-- backend/
|   `-- main.py       FastAPI application
|-- frontend/
|   `-- index.html    Static frontend
|-- main.py           Compatibility API entry point
|-- requirements.txt
|-- render.yaml       Render deployment blueprint
`-- README.md
```

## Run locally

1. Create and activate a virtual environment from the project root:

   Windows PowerShell:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Start the API:

   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```

3. In a second terminal, serve the frontend (the browser blocks some API requests from a raw `file:` page):

   ```bash
   python -m http.server 5500 --directory frontend
   ```

4. Open <http://127.0.0.1:5500>.

The frontend uses `http://127.0.0.1:8000` automatically on localhost. The API health check is available at <http://127.0.0.1:8000/> and calculations use `POST /calculate`.

## CORS configuration

Set `FRONTEND_ORIGINS` to a comma-separated list of exact frontend origins. The default allows the local development ports 5500 and 3000.

PowerShell example:

```powershell
$env:FRONTEND_ORIGINS = "http://127.0.0.1:5500,http://localhost:5500"
uvicorn backend.main:app --reload --port 8000
```

Do not use `*` in production. The Render blueprint sets the production frontend origin automatically.

## Free Render deployment

Render is the simplest free setup for this project because it can deploy the FastAPI service and static frontend from one repository.

1. Push this project to a GitHub repository. Do not commit `.venv`, secrets, or `__pycache__`.
2. Sign in at <https://render.com> and choose **New +** then **Blueprint**.
3. Connect the GitHub repository and select the project root. Render will detect `render.yaml`.
4. Deploy the blueprint. It creates:
   - `physics-solver-api`: FastAPI web service
   - `physics-solver-web`: static frontend
5. Open the generated `physics-solver-web.onrender.com` URL.

The frontend production fallback points to `https://physics-solver-api.onrender.com/calculate`, matching the service name in `render.yaml`. If you rename the API service or use another host, set `window.PHYSICS_API_URL` before the inline script in `frontend/index.html` to the backend origin, for example:

```html
<script>
    window.PHYSICS_API_URL = "https://your-api.example.com";
</script>
```

Then set the API service's `FRONTEND_ORIGINS` environment variable to the exact frontend origin, such as `https://your-frontend.example.com`.

Render free services may sleep when idle, so the first request after inactivity can take several seconds.

## Manual deployment commands

For a standalone FastAPI host, use:

```bash
pip install -r requirements.txt
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

For a static host, publish the `frontend` directory. Configure `PHYSICS_API_URL` as described above and add that frontend origin to `FRONTEND_ORIGINS` on the API host.
