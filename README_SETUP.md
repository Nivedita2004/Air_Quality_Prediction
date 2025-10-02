# Setup & Deployment Notes

## PostgreSQL
- Create DB and user, then run `database/schema.sql`:
  ```sql
  CREATE DATABASE airquality;
  -- then connect and run schema.sql
  ```

## Redis + Celery (background tasks)
- Install Redis (local or Docker):
  ```bash
  docker run -d -p 6379:6379 redis
  ```
- Start celery worker:
  ```bash
  celery -A celery_worker.celery worker --loglevel=info
  ```

## Environment variables
- `OPENAI_API_KEY` : (optional) for health advisory feature
- `WEATHER_API_KEY` : (optional) if using OpenWeatherMap integration
- `DATABASE_URL` : PostgreSQL connection string, example:
  `postgresql://user:password@localhost:5432/airquality`

## Production suggestions
- Use Gunicorn + Nginx to serve Flask.
- Deploy model artifacts on object storage and load them lazily.
- To meet the 5-minute processing time, batch predictions per city and use optimized input pipelines.
