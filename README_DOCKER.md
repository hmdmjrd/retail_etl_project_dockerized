# Docker quick start for retail_etl_project

## Run
```bash
cp .env.example .env
docker compose up -d --build
# (optional) seed Mongo:
docker compose run --rm app python seed_data.py
# Run ETL (if not auto):
docker compose run --rm app python run_etl.py
docker compose logs -f app
```

## Structure (excerpt)
```text

```
