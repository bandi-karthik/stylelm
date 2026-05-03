import json
import xml.etree.ElementTree as ElementTree


def convert_leaf_value(value: str):
    if value is None:
        return ""
    value = value.strip()
    return int(value) if value.isdigit() else value


def xml_node_to_dict(node):
    if len(node) == 0:
        return convert_leaf_value(node.text)

    result = {}
    for child in node:
        key = "bounding_box" if child.tag == "bndbox" else child.tag
        child_value = xml_node_to_dict(child)

        if key in result:
            if not isinstance(result[key], list):
                result[key] = [result[key]]
            result[key].append(child_value)
        else:
            result[key] = child_value

    return result


def normalize_objects(objects):
    if not isinstance(objects, list):
        objects = [objects]

    normalized_objects = []
    for object_data in objects:
        bounding_box = object_data.get("bounding_box", {})
        normalized_objects.append({
            "name": object_data.get("name"),
            "bounding_box": {
                "xmin": int(bounding_box.get("xmin")),
                "ymin": int(bounding_box.get("ymin")),
                "xmax": int(bounding_box.get("xmax")),
                "ymax": int(bounding_box.get("ymax")),
            },
        })

    return normalized_objects


def xml_to_json(file_name: str) -> None:
    root = ElementTree.parse(f"xmls/{file_name}.xml").getroot()
    parsed_xml = xml_node_to_dict(root)

    output_data = {
        "filename": parsed_xml["filename"],
        "size": {
            "width": parsed_xml["size"].get("width"),
            "height": parsed_xml["size"].get("height"),
            "depth": parsed_xml["size"].get("depth"),
        },
        "objects": normalize_objects(parsed_xml["object"]),
    }

    with open(f"{file_name}.json", "w") as output_file:
        json.dump(output_data, output_file, indent=4)
