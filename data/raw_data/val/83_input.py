from typing import List, Tuple
import xml.etree.ElementTree as Et
import json

def search_detection_results(file_name: str, object_name: str) -> Tuple[int, list]:
    extract = Et.parse('xmls/' + file_name + '.xml')
    total_objects = []
    root = extract.getroot()
    fin = {}
    for i in root:
        if i.tag == 'object':
            dummy = []
            dummy_bndbox = {}
            for j in i:
                if j.tag == 'name':
                    total_objects.append(j.text)
                    dummy.append(j.text)
                if j.tag == 'bndbox':
                    for req in j:
                        dummy_bndbox[req.tag] = int(req.text)
            for uu in dummy:
                if uu in fin:
                    fin[uu].append(dummy_bndbox)
                else:
                    fin[uu] = [dummy_bndbox]
    return (total_objects.count(object_name), fin.get(object_name, []))

def xml_to_json(file_name: str) -> None:
    extract = Et.parse('xmls/' + file_name + '.xml')
    root = extract.getroot()

    def node(root):
        fin = {}
        if len(root) == 0:
            abc = root.text.strip() if root.text is not None else ''
            if abc.isdigit():
                return int(abc)
            else:
                return abc
        for i in root:
            j = node(i)
            if i.tag in fin:
                if type(fin[i.tag]) != list:
                    if i.tag == 'bndbox':
                        fin['bounding_box'] = [fin[i.tag]]
                    else:
                        fin[i.tag] = [fin[i.tag]]
                if i.tag == 'bndbox':
                    fin['bounding_box'].append(j)
                else:
                    fin[i.tag].append(j)
            elif i.tag == 'bndbox':
                fin['bounding_box'] = j
            else:
                fin[i.tag] = j
        return fin
    out = node(root)
    fin_out = {}
    fin_out['filename'] = out['filename']
    fin_out['size'] = {'width': out['size'].get('width', None), 'height': out['size'].get('height', None), 'depth': out['size'].get('depth', None)}
    object = out['object']
    if type(object) != list:
        object = [object]
    dummy = []
    for i in object:
        names = {}
        names['name'] = i.get('name', None)
        bnbox = i.get('bounding_box', {})
        names['bounding_box'] = {'xmin': int(bnbox.get('xmin', None)), 'ymin': int(bnbox.get('ymin', None)), 'xmax': int(bnbox.get('xmax', None)), 'ymax': int(bnbox.get('ymax', None))}
        dummy.append(names)
    fin_out['objects'] = dummy
    with open(file_name + '.json', 'w') as file_obj:
        json.dump(fin_out, file_obj, indent=4)
