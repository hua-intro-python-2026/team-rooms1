def bookings_for(bookings,room):
    result=[]
    for r in bookings:
        if r["room"]==room:
            result.append(r)
    return result