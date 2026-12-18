# DeltaT frontend

React single-page app for DeltaT. Setup and commands are described in the
[main README](../README.md#development).

- `src/api/`: calls to the backend
- `src/routes/`: one component per page
- `src/components/`: shared UI
- `src/context/`: login state
- `src/lib/`: formatting and date helpers

The API address comes from `VITE_API_BASE_URL` in development. The Docker image
reads it from `API_URL` when the container starts (see `docker-entrypoint.sh`).
