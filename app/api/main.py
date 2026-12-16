import os
import random
import time

import psycopg
import redis
from psycopg.rows import dict_row
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator

db = os.environ["DATABASE_URL"]
kuyruk = redis.Redis(host="redis")
app = FastAPI()
Instrumentator(excluded_handlers=["/metrics"]).instrument(app).expose(app)

@app.get("/saglik")
def saglik():
    return {"durum": "ayakta"}

@app.post("/siparisler")
def siparis_olustur(urun: str = "kalem", adet: int = 1):
    with psycopg.connect(db) as conn:
        siparis_id = conn.execute(
            "INSERT INTO siparisler (urun, adet) VALUES (%s, %s) RETURNING id", (urun, adet)
        ).fetchone()[0]
    kuyruk.lpush("siparisler", siparis_id)
    return {"id": siparis_id, "durum": "bekliyor"}

@app.get("/siparisler")
def siparisleri_listele():
    with psycopg.connect(db, row_factory=dict_row) as conn:
        return conn.execute("SELECT id, urun, adet, durum FROM siparisler ORDER BY id DESC LIMIT 20").fetchall()

@app.get("/yavas")
def yavas():
    time.sleep(random.uniform(1, 3))
    return {"durum": "yavaş cevap"}

@app.get("/hata")
def hata():
    raise HTTPException(status_code=500)
