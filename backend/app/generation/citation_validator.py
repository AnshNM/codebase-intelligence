import re

def validate_citations(answer, src_map):
    citation_matches = re.findall(r"SOURCE\s+(\d+)", answer)

    citation_ids = []

    for citation in citation_matches:
        source_id = int(citation)

        if source_id not in citation_ids:
            citation_ids.append(source_id)

    validation_result = {
        "valid": [],
        "invalid": []
    }

    for src_id in citation_ids:
        if src_id in src_map:
            validation_result["valid"].append(src_id)
        else:
            validation_result["invalid"].append(src_id)

    return validation_result

def resolve_citations(validation_result, src_map):
    resolved_citations = []

    for valid_id in validation_result["valid"]:
        resolved_citations.append(src_map[valid_id])

    return resolved_citations

def get_citation_status(validation_result):
    citation_status = "valid"

    if len(validation_result["invalid"]) != 0:
        citation_status = "invalid"
    elif len(validation_result["valid"]) == 0:
        citation_status = "missing"

    return citation_status