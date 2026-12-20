from app.filters import bookings_for
def test_two_bookings_for_a12():
    records=[
        {"room": "A12", "day": "Monday", "start":10, "end": 11},
        {"room": "B13", "day": "Tuesday", "start":8, "end": 9},
        {"room": "A12", "day": "Monday", "start":11, "end": 12},
    ]
    assert [r["start"] for r in bookings_for(records, "A12")]==[10,11]
def test_room_with_no_bookings():
        records=[{"room": "B13", "day": "Tuesday", "start":8, "end":9}]
        assert bookings_for(records, "J12")==[]
def test_empty_list():
        assert bookings_for([], "A12")==[]
