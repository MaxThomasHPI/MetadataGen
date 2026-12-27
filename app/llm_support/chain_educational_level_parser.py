def parse_educational_level_input(input_data: dict) -> str:
    """
    Parses the educational level input. The inpt follows the form of the MOOChub format.
    This means that the framework to be used for the generation of the level needs to be
    extracted.

    :param input_data: An input file with fundamental data that is needed for generating suggestions.
    :return: The framework to be used for the suggestion generation.
    :rtype: str
    """
    input_data = input_data.get("educationalLevel", "DigComp")

    if type(input_data) == str:
        return input_data

    return input_data[0]["educationalFramework"]  # input_data is a list of dicts at this point, should be fine
