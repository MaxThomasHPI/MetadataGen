from app.helper.paths import FRAMEWORK_ROOT
from app.framework_handler.framework_data_retriever import find_top_level_entries, find_sub_entries
from app.framework_handler.framework_helper import prepare_entry
import os


def list_all_frameworks() -> dict:
    """
    Lists all available frameworks stored in the 'frameworks' folder. The frameworks are
    separated by the 'group' (educationalAlignment, educationalLevel, teaches).

    :return: A dictionary with the group as key and the available frameworks for that
    group as value
    :rtype: dict
    """
    groups = os.listdir(FRAMEWORK_ROOT)

    frameworks = dict()

    for group in groups:
        path = (
            FRAMEWORK_ROOT /
            group
        )
        frameworks[group] = os.listdir(path)

    return frameworks


def list_all_frameworks_with_top_level_entries() -> dict:
    """
    Lists all top level entries for each framework. The frameworks are clustered by the
    corresponding group (educationalAlignment, educationalLevel, teaches). The top-level
    entries are stored with the

    :return: A dictionary with the top-level entries of every framework ordered by framework
    and group.
    :rtype: dict
    """
    frameworks = list_all_frameworks()

    top_level_entries = dict()
    for group, frameworks in frameworks.items():
        framework_entries = dict()
        for framework in frameworks:
            entries = find_top_level_entries(group, framework)
            prepared_entries = list()
            for _, entry in entries.iterrows():
                prepared_entries.append(prepare_entry(entry))
            framework_entries[framework] = prepared_entries
        top_level_entries[group] = framework_entries

    return top_level_entries


def list_sub_entries(data: dict) -> list:
    """
    Provides the sub-entries of a given entry in a framework. The entry is unambiguously
    defined by the group, framework and URI of the entry.

    :param data: The data that unambiguously defines the entry of which the sub-entries are collected.
    :type data: dict
    :return: A list of all sub-entries of the given entry. Every entry is represented by a dict with
    'name', 'uri' and 'hasNarrower'.
    :rtype: list
    """
    entries = find_sub_entries(data["group"], data["framework"], data["uri"])
    sub_entries = list()

    for _, entry in entries.iterrows():
        sub_entries.append(prepare_entry(entry))

    return sub_entries
