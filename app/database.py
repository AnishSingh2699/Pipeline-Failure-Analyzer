import os
import psycopg

password = os.environ["POSTGRES_PASSWORD"]

host = "localhost"
port = 5432
database = "pipeline_analyzer"
username = "postgres"

def get_connection():
    return psycopg.connect(
        host=host,
        port=port,
        dbname=database,
        user=username,
        password=password
    )