from typing import List, Tuple
import xml.etree.ElementTree as Et
import json


def search_detection_results(file_name: str, object_name: str) -> Tuple[int, list]:
    extract = Et.parse('xmls/' + file_name + '.xml')
    total_objects = []
    root = extract.getroot()
    fin = {}  # final dict for each object name
    for i in root:
        if i.tag == 'object':  # because all the values are under this tag
            dummy = []  # to store the names 
            dummy_bndbox = {}  # to store multiple values
            for j in i:
                if j.tag == 'name':
                    total_objects.append(j.text)
                    dummy.append(j.text)
                if j.tag == 'bndbox':
                    for req in j:
                        # Convert the text values to integers
                        dummy_bndbox[req.tag] = int(req.text)
            for uu in dummy:
                if uu in fin:
                    fin[uu].append(dummy_bndbox)
                else:
                    fin[uu] = [dummy_bndbox]

    return (total_objects.count(object_name), fin.get(object_name, [])) 

#print(search_detection_results('2007_000063','chair'))
