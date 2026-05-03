def parse_checkin(line):
    record = json.loads(line)
    business_id = record.get('business_id', '')
    time_slots = record.get('time', {})
    total_checkins = sum(time_slots.values()) if time_slots else 0
    return business_id, total_checkins


def parse_tip_business(line):
    return json.loads(line).get('business_id', '')


def parse_tip_user(line):
    return json.loads(line).get('user_id', '')


def parse_photo_business(line):
    return json.loads(line).get('business_id', '')
