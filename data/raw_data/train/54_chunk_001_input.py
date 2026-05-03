from typing import List, Tuple
import xml.etree.ElementTree as ElementTree


def read_xml_root(file_name: str):
    xml_path = f"xmls/{file_name}.xml"
    return ElementTree.parse(xml_path).getroot()


def parse_bounding_box(box_node) -> dict:
    return {child.tag: int(child.text) for child in box_node}


def search_detection_results(file_name: str, object_name: str) -> Tuple[int, List[dict]]:
    """Find all bounding boxes for the requested object in a detection XML file."""
    root = read_xml_root(file_name)
    matches = []
    object_count = 0

    for object_node in root.findall("object"):
        name_node = object_node.find("name")
        box_node = object_node.find("bndbox")

        if name_node is None:
            continue

        if name_node.text == object_name:
            object_count += 1
            if box_node is not None:
                matches.append(parse_bounding_box(box_node))

    return object_count, matches
