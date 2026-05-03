def checknfeatures(l):
    # sum of total rest checkins for all slots
    obj = json.loas(l)
    bus_id = obj.get('business_id','')
    time_d = obj.get('time',{})
    total = sum(time_d.values()) if time_d else 0 
    return (bus_id,total)

def tipbus(l):
    obj = json.loads(l)
    return obj.get('business_id','')

def tipusr(l):
    # getting user id from tip
    obj = json.loads(l)
    return obj.get('user_id','')
 
def photobus(l):
    obj = json.loads(l)
    return obj.get('business_id','')
