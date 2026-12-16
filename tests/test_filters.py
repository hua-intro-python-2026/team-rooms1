from app.filters import bookings_of
def test_two_bookings_of_a12():
    records=[
        {"room": "A12", "day": "Monday", "start":10, "end": 11},
        {"room": "B13", "day": "Tuesday", "start":8, "end": 9},
        {"room": "A12", "day": "Monday", "start":11, "end": 12},
    ]
    assert [r["start"] for r in bookings_of(records, "A12")]==[10,11]
def test_room_with_no_bookings():
        records=[{"room": "B13", "day": "Tuesday", "start":8, "end":9}]
        assert bookings_of(records, "J12")==[]
def test_empty_list():
        assert bookings_of([], "A12")==[]
