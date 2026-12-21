from app.storage import save_records


def test_save_records(tmp_path):
    path = tmp_path / "records.csv"

    records = [
        {"room": "A12", "day": "Monday", "start": 10, "end": 11},
        {"room": "B13", "day": "Tuesday", "start": 8, "end": 9},
    ]

    assert save_records(records, path) == 2

    assert path.read_text(encoding="utf-8").splitlines() == [
        "room,day,start,end",
        "A12,Monday,10,11",
        "B13,Tuesday,8,9",
    ]


def test_save_empty_records(tmp_path):
    path = tmp_path / "records.csv"

    assert save_records([], path) == 0

    assert path.read_text(encoding="utf-8").splitlines() == [
        "room,day,start,end",
    ]


def test_save_overwrites_existing_file(tmp_path):
    path = tmp_path / "records.csv"
    path.write_text("old content\n", encoding="utf-8")

    records = [
        {"room": "A12", "day": "Monday", "start": 10, "end": 11},
    ]

    assert save_records(records, path) == 1

    assert path.read_text(encoding="utf-8").splitlines() == [
        "room,day,start,end",
        "A12,Monday,10,11",
    ]
