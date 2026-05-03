def xml_to_json(file_name: str) -> None:
    extract = Et.parse('xmls/' + file_name + '.xml')
    root = extract.getroot()

    def node(root):
        fin = {}

        if len(root) == 0:
            abc = root.text.strip() if root.text is not None else ""
            if  abc.isdigit() :
                return int(abc) 
            else:
                return abc
        for i in root:
            j = node(i)
            # if already there we add it is list to consider multiple values,if no direct dict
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
            else:
                if i.tag == 'bndbox':
                    fin['bounding_box'] = j
                else:
                    fin[i.tag] = j
        return fin

    out = node(root)
    fin_out = {}

    # taking only filename , size, objects
    fin_out['filename'] = out['filename']
    fin_out['size'] = {'width':out['size'].get('width',None),
                     'height':out['size'].get('height',None),
                     'depth':out['size'].get('depth',None)}
    
    object = out["object"]
    if type(object) != list:
        object = [object] # converting to list if not list for iteration
    dummy = []
    for i in object:
        names = {}
        names["name"] = i.get("name", None)
        bnbox = i.get("bounding_box", {})
        names["bounding_box"] = {
            "xmin": int(bnbox.get("xmin", None)),
            "ymin": int(bnbox.get("ymin", None)),
            "xmax": int(bnbox.get("xmax", None)),
            "ymax": int(bnbox.get("ymax", None))
        }
        dummy.append(names)
    fin_out["objects"] = dummy

    #print(json.dumps(fin_out,indent=4))

    with open(file_name + '.json', 'w') as f:
        json.dump(fin_out, f, indent=4)
