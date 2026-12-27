import json


def extract_narrower_concepts(entry: dict) -> list:
    """
    Extracts the list of sub-entries from a given entry.

    :param entry: A representation of an entry including data about 'narrowerconcept'.
    :return: A list of the sub-entries of the given entry.
    :rtype: list
    """
    return json.loads(entry["narrowerconcept"].replace("'", '"'))


def prepare_entry(entry: dict) -> dict:
    """
    Reduces the given entry data for further processing. Only the properties 'name', 'uri',
    and 'hasNarrower' will be added to the output. 'hasNarrower' carries a boolean value based
    on the list length of sub-entries. If there are no sub-entries (list length 0) the value
    is False and otherwise True.

    :param entry: An entry to be prepared for further processing.
    :return: A reduced entry with only 'name', 'uri' and 'hasNarrower' as properties.
    :rtype: dict
    """
    return {
        "name": entry["name"],
        "uri": entry["uri"],
        "hasNarrower": len(extract_narrower_concepts(entry)) > 0
    }
