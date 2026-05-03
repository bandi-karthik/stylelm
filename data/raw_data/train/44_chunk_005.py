    bus_features = sp.textFile(os.path.join(folder, "business.json")).map(busfeatures).collectAsMap()
    usr_features = sp.textFile(os.path.join(folder, "user_json")).map(usrfeatures).collectAsMap()
    checkin_d = sp.textFile(os.path.join(folder,"checkin.json")).map(checknfeatures).collectAsMap()

    tip_rdd = sp.textFile(os.path.join(folder,'tip.json'))
    tip_bus_d = tip_rdd.map(tipbus).map(lambda x:(x,1)).reduceByKey(lambda a,b: a+b).collectAsMap()
    tip_usr_d = tip_rdd.map(tipusr).map(lambda x:(x,1)).reduceByKey(lambda a,b: a+b).collectAsMap()

    photo_d = sp.textFile(os.path.join(folder, 'photo.json')).map(photobus).map(lambda x:(x,1)).reduceByKey(lambda a,b:a+b).collectAsMap()
