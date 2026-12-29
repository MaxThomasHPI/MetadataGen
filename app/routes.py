import io
import json

from flask import Blueprint, Response, request, send_file, jsonify, render_template
from app.metadatabuilder.build_full_metadata import build_metadata
from app.suggestion_management.suggestion_manager import generate_full_suggestion, generate_optional_suggestions
from app.framework_handler.framework_data_manager import list_all_frameworks_with_top_level_entries, list_sub_entries


main = Blueprint('main', __name__)


@main.route('/metadata', methods=['POST'])
def generate_metadata() -> Response:
    """
    Returns a JSON file to the client upon upload of a raw metadata file. The input JSON file
    has to contain basic information and is formatted according to the MOOChub format. The
    formatted metadata is returned as JSON file to the client.

    :return: A metadata file formatted according to the MOOChub format
    :rtype: Response
    """
    data = request.get_json()
    data = json.dumps(build_metadata(data), indent=4)

    file_object = io.BytesIO(data.encode('utf-8'))
    file_object.seek(0)

    return send_file(
        file_object,
        download_name='metadata.json',
        mimetype='application/json',
        as_attachment=True
    )


@main.route('/fullsuggestion', methods=['POST'])
def generate_metadata_with_suggestions() -> Response:
    """
    Returns fully MOOChub-compliant metadata as a JSON file based on an input file.
    According to the input JSON file, value suggestions for the critical properties
    'educationalAlignment', 'educationalLevel', 'keywords' and/or 'teaches' are included.

    :return: A MOOChub-compliant metadata file in JSON format
    :rtype: Response
    """
    data = request.get_json()

    return jsonify(generate_full_suggestion(data))


@main.route('/suggestion', methods=['POST'])
def generate_suggestions() -> Response:
    """
    Returns a simplified metadata file that only contains the name and description
    of a course together with the suggestions for the properties 'educationalAlignment',
    'educationalLevel', 'keywords' and/or 'teaches'. The input JSON full MUST contain
    the properties 'name' and 'description'. All other properties are ignored.

    :return: A simplified metadata file with the fragments for the four suggested attributes
    :rtype: Response
    """
    data = request.get_json()

    return jsonify(generate_optional_suggestions(data))


@main.route('/')
def get_landing_page() -> str:
    """
    Returns the rendered HTML page for testing the functionality of the metadata
    generator. The simplified UI is for demonstration and testing only and not meant
    to be used in production.

    :return: Testing and demonstrating UI HTML page
    :rtype: str
    """
    return render_template("index.html")


@main.route('/frameworks')
def get_all_frameworks_with_top_level() -> Response:
    """
    Returns all top level entries of all frameworks. This allows to
    build the framework tree starting from the top-level entries. The
    information about the top-level entries includes the URI of the
    entry so that the sub-entries can be looked up by the metadata
    generator to build the framework tree consecutive upon request.

    :return: All top-level entries of all frameworks including the entry URI
    :rtype: Response
    """
    return jsonify(list_all_frameworks_with_top_level_entries())


@main.route('/subentries', methods=['POST'])
def get_sub_entries() -> Response:
    """
    Returns all sub-entries of a given entry. With the information of a framework
    and an entry URI all corresponding sub-entries can be identified. This endpoint
    can be used to build the whole framework layer-by-layer by iteratively receiving
    all sub-entries for every received entry.

    :return: All sub entries of a given entry
    :rtype: Response
    """
    data = request.get_json()
    return jsonify(list_sub_entries(data))
