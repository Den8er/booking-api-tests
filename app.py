"""UTC-aligned 30-minute bookings. SQLite enforces one active booking per slot."""
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import AwareDatetime, BaseModel


class Slot(BaseModel):
    starts_at: AwareDatetime


def create_app(database: Path, clock=lambda: datetime.now(timezone.utc)):
    api = FastAPI(title="Slot ledger · Бронирование")

    def connect():
        con = sqlite3.connect(database, timeout=10)
        con.execute("CREATE TABLE IF NOT EXISTS bookings(id TEXT PRIMARY KEY, slot TEXT UNIQUE NOT NULL)")
        return con

    @api.post("/bookings", status_code=201)
    def book(request: Slot):
        start = request.starts_at.astimezone(timezone.utc)
        if start <= clock() or start.minute not in (0, 30) or start.second or start.microsecond:
            raise HTTPException(422, "Future half-hour slot required / Укажите будущий получасовой слот")
        booking_id = str(uuid4())
        try:
            with closing(connect()) as con, con:
                con.execute("INSERT INTO bookings VALUES(?,?)", (booking_id, start.isoformat()))
        except sqlite3.IntegrityError:
            raise HTTPException(409, "Slot taken / Слот занят")
        return {"id": booking_id, "starts_at": start}

    @api.delete("/bookings/{booking_id}", status_code=204)
    def cancel(booking_id: str):
        with closing(connect()) as con, con:
            if not con.execute("DELETE FROM bookings WHERE id=?", (booking_id,)).rowcount:
                raise HTTPException(404, "Unknown booking / Бронь не найдена")

    return api


app = create_app(Path("bookings.db"))
