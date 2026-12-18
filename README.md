# DeltaT

A self-hosted, open-source time-tracking tool focused on target-vs-actual hours instead of client billing.

> ⚠️ Status: Under active development. Not ready for production use yet.

## Why DeltaT?

Existing open-source time-tracking tools are built for freelancers and companies 
that bill clients. If you just want to know whether you're above or below your contractually
agreed weekly hours (e.g. as a working student with a hourly contract that changes over time),
you get unnecessary overhead and can't even easily set up multiple contract periods with
different weekly hours.

DeltaT does exactly that: track time, set your weekly target hours (across multiple contract
periods), see your balance. Nothing else.

## Features

- [x] Time tracking (manual entries)
- [x] Any number of contracts with a time range and weekly target hours
- [x] Automatic balance calculation (actual vs. target, cumulative across contract boundaries)
- [x] Web interface (self-hosted)
- [ ] Android app (later, via F-Droid)

## Tech Stack

- Backend: Python, FastAPI, SQLite (via SQLAlchemy)
- Frontend: React, TypeScript, Vite, Tailwind CSS
- Deployment: Docker

## Installation

You need Docker with Docker Compose.

```bash
git clone https://github.com/Powerbambus/DeltaT deltat
cd deltat
cp .env.example .env
```

Fill in `.env`:

| Variable | Meaning |
| --- | --- |
| `JWT_SECRET` | Signs the login tokens. At least 16 characters, e.g. from `openssl rand -hex 32`. |
| `INITIAL_USER_EMAIL` | Email of the first (admin) user. |
| `INITIAL_USER_PASSWORD` | Password of that user, 8 to 72 characters. The placeholder from `.env.example` is rejected. |
| `FRONTEND_URL` | Address you open in the browser, without a trailing slash. |
| `BACKEND_URL` | Address under which the browser reaches the API, without a trailing slash. |

To try it on your own machine, use `FRONTEND_URL=http://localhost:8011` and
`BACKEND_URL=http://localhost:8010`. Then start the containers:

```bash
docker compose up -d --build
```

Open the frontend and log in with the initial user.

- The `INITIAL_USER_*` variables only take effect while the database has no user.
- Both ports are bound to `127.0.0.1` only. To reach DeltaT from other devices, put a
  reverse proxy with HTTPS in front of the frontend (port 8011) and the backend (port 8010).
- The database lives in the `deltat-data` volume. Include it in your backups.

## Development

You need Python 3.11 or newer and Node.js 22.

Backend, on http://localhost:8000:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
mkdir -p data
echo "JWT_SECRET=$(openssl rand -hex 32)" > .env
echo "INITIAL_USER_EMAIL=you@example.com" >> .env
echo "INITIAL_USER_PASSWORD=$(openssl rand -hex 12)" >> .env
grep INITIAL_USER_PASSWORD .env   # your login password
uvicorn app.main:app --reload
```

Frontend, on http://localhost:5173, in a second terminal:

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

`npm run build` type-checks and builds the frontend, `npm run lint` runs the linter.

## License

DeltaT is licensed under [AGPLv3](LICENSE). For companies that want to use the code without
the AGPL copyleft obligations, a commercial license will also be available.
Contact: support@heine-studios.de

## Contributing

Contributions are welcome. Since this project will be dual-licensed, a Contributor License
Agreement (CLA) will be required before larger pull requests are merged. Details to follow.
