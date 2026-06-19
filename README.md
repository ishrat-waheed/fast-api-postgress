install 

   uv add alembic
   uv add psycopg2-binary

new project setup

   -uv run alembic init migration
   -change sqlalchemy.url or set DB url in alembic= postgresql://neondb_owner:npg_U9gGIvZqlk6b@ep-ancient-cherry-aq88mzma-pooler.c-8.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
   -create sqlalchemy model for your table
   -change target metaData of your model in env file of alembic  
   -every change in model run following commands:

   -uv run alembic revision --autogenerate -m "create todos table"
   -uv run alembic upgrade head