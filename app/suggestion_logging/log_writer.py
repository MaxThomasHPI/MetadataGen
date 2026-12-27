from app.suggestion_logging.table_checker import check_table
from app.suggestion_logging.database_connector import connect_to_database
import json


def write_log(generated_metadata: dict) -> None:
    """
    Writes a suggestion into the logging database. It takes a complete metadata file from the
    generation and extracts the suggested metadata values together with the name and description
    of the course. This way, the suggestions can be matched with the input for better tracking.

    :param generated_metadata: A JSON file with the generated metadata in the MOOChub format.
    :return: None
    :rtype: None
    """
    check_table()

    conn = connect_to_database()
    cursor = conn.cursor()

    attributes = [
        "name",
        "description",
        "educationalAlignment",
        "teaches",
        "keywords",
        "educationalLevel"
    ]

    data = list()

    for attribute in attributes:
        datum = generated_metadata.get(attribute, None)
        data.append(json.dumps(datum))

    statement = f"""
        INSERT INTO suggestion_log (name, description, educationalAlignment, 
        teaches, keywords, educationalLevel) VALUES (%s, %s, %s, %s, %s, %s);
    """

    cursor.execute(statement, data)
    conn.commit()

    cursor.close()
    conn.close()
