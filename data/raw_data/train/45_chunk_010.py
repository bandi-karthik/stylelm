def checknfeatures(l):
    obj = json.loads(l)
    bus_id = obj.get('business_id','')
    time_d = obj.get('time',{})
    total = sum(time_d.values()) if time_d else 0
    return (bus_id, total)

    bus_feat = sp.textFile(os.path.join(folder, "business.json")).map(busfeatures).collectAsMap()
    usr_feat = sp.textFile(os.path.join(folder, "user.json")).map(usrfeatures).collectAsMap()
    checkin_d = sp.textFile(os.path.join(folder, "checkin.json")).map(checknfeatures).collectAsMap()
