FROM python:3.11-slim

WORKDIR /code

# Install required packages without poetry
RUN pip install --no-cache-dir pandas sqlalchemy psycopg2-binary pyarrow click tqdm

COPY ingest_data.py homework_questions.py ./

CMD ["sh", "-c", "python ingest_data.py --pg-host pgdatabase --pg-port 5432 --target-table green_taxi_data && python homework_questions.py"]