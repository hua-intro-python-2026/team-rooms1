# Team project · Introduction to Programming with Python

MSc Applied Informatics · Harokopio University of Athens · 2026–27

> **Team:** _[rooms1]_
> **Members:** _[name (@github-username)]_, _[name (Charikleia-Vatsa ap26015-crypto)]_ (a third member only in teams of 3)
> **Theme:** _[Campus Room Booking is an application designed for students and university staff to book seminar rooms for meetings, seminars and group activities. Users can check room availability and make hourly reservations without overlapping bookings. The application also calculates the total number of hours each room is used.]_

## What this application does

_[Campus Room Booking is an application designed for students and university staff to book seminar rooms for meetings, seminars and group activities. Users can check room availability and make hourly reservations without overlapping bookings. The application also calculates the total number of hours each room is used.]_

## Business Rules
## Business Rules

### 1. Booking Rules

- Reservations concern seminar rooms within the university campus.
- Each room has a unique identifier (e.g. A12).
- Each reservation includes a room, a date, a starting hour and an ending hour.
- Reservations are allowed only from Monday to Saturday(rooms are closed on Sunday).
- Rooms are available for use between 08:00 and 20:00.
- Reservations are made in whole-hour intervals.
- The minimum booking duration is 1 hour.
- The maximum booking duration is 12 hours.
- The earliest starting hour is 08:00.
- The latest starting hour is 19:00.
- The latest ending hour is 20:00.
- The ending hour must be strictly greater than the starting hour.

### 2. Room Availability

- A reservation is allowed only if the selected room is available for the entire requested period.
- Overlapping reservations for the same room on the same date are not allowed.
- Consecutive reservations are allowed (e.g. 10:00–12:00 and 12:00–14:00).
- Different rooms can be reserved during the same time period.
- The same room can be reserved during the same hours on different dates.

### 3. Room Usage Calculation

- Booking duration is calculated in hours.
- The duration is calculated by subtracting the starting hour from the ending hour.
- If the ending hour is equal to or earlier than the starting hour, the duration is 0.
- Total room usage is calculated by adding the duration of all valid reservations for each room.

### 4. Week 2 — Task Allocation

**Xenia — `app/rules.py`**

- Function: `is_valid_hour(hour)`
- Valid hours: 8 to 20, inclusive.
- Returns `True` for hours within the permitted range.
- Returns `False` for hours outside the permitted range.
- Test file: `tests/test_rules.py`

**Chara — `app/costs.py`**

- Function: `booking_hours(start, end)`
- Calculates the duration of a reservation in hours.
- Returns 0 if the ending hour is equal to or earlier than the starting hour.
- Calculates duration independently of the operating hours validation.
- Test file: `tests/test_costs.py`

### 5. Week 2 — Implementation Requirements

- Document the function rules in docstrings before implementation.
- Write at least three tests per function: a normal case, a boundary case and an unusual case.
- Each team member works on a separate branch.
- Each team member creates a Pull Request and reviews the other member's Pull Request before merging.

Room availability, overlapping reservations and total room usage will be implemented in later stages of the project.


## How to run it

```bash
python -m pip install -r requirements.txt
python -m app            # runs the application (from week 2)
python -m pytest         # runs the tests (from week 2)
```

## Project structure

```
app/            your application code (from week 2)
tests/          your automated tests (from week 2)
members/        one file per team member (week 1)
data/           data files the application reads and writes (from week 4)
```

## How we work

Read [CONTRIBUTING.md](CONTRIBUTING.md) before your first change. In short:
**nobody pushes to `main`**. Every change is a branch, then a pull request, then a review by a teammate, then a merge.

## Weekly deliverables

| Week | Date | Deliverable |
|---|---|---|
| 1 | 24 Nov | Every member: one merged PR (`members/<name>.py`) and one written review |
| 2 | 1 Dec | First functions in `app/`, each with at least one test |
| 3 | 8 Dec | Records stored in lists/dicts; tests written before the code |
| 4 | 15 Dec | Code split into modules; data saved to and loaded from a file; bad input handled |
| 5 | 22 Dec | Code refactored into classes; GitHub Actions runs the tests on every PR |
| 6 | 12 Jan | A pandas analysis of your data with one chart |
| 7 | 19 Jan | Final demo |
