import psycopg
import os


def connect_to_database() -> psycopg.Connection:
    """
    Connects to the postgres database to store suggestions. The logging is intended to
    improve the suggestions further and keep track of errors. The connection details
    like database name, username and password are read from the environment variables.

    :return: The connection to the logging database.
    :rtype: psycopg.Connect
    """
    return psycopg.connect(
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host="logging_suggestion_db",
        port="5432"
    )
