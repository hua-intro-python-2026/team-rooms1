def is_free(bookings, room, day, start, end):
    """Return True if the requested room is available
    on the specified day and time interval.
    """
    for booking in bookings:
        if booking["room"] == room and booking["day"] == day:
            if start < booking["end"] and end > booking["start"]:
                return False

    return True
