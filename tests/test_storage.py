from app.storage import load_records

def test_load_records_normal(tmp_path):
    data=tmp_path/"records.csv"
    data.write_text("room,day,start,end\nA12,Monday,9,10\nΓ3, Saturday,19,20\n", encoding="utf-8")
    assert load_records(data) ==[
        {"room": "A12", "day": "Monday", "start": 9, "end": 10},
        {"room": "Γ3", "day": "Saturday", "start": 19, "end": 20},
    ]

def test_load_records_only_header (tmp_path):
    data= tmp_path / "records.csv"
    data.write_text("room,day,start,end\n", encoding="utf-8")
    assert load_records(data) == []

def test_bad_row_is_skipped(tmp_path):
    data= tmp_path/ "records.csv"
    data.write_text("room,day,start,end\nA12,Monday,9,10\nB10, Tuesday,bad,12\n", encoding= "utf-8")
    assert load_records(data) ==[
        {"room": "A12", "day": "Monday", "start":9, "end": 10},
    ]
        