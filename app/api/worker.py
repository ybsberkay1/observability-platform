import os
import random
import time

import psycopg
import redis

DATABASE_URL = os.environ["DATABASE_URL"]
kuyruk = redis.Redis(host="redis")

print("Worker başladı, kuyruk dinleniyor", flush=True)

while True:
    _, siparis_id = kuyruk.brpop("siparisler")
    siparis_id = int(siparis_id)
    time.sleep(random.uniform(0.1, 0.5))
    with psycopg.connect(DATABASE_URL, autocommit=True) as conn:
        conn.execute("UPDATE siparisler SET durum = 'islendi' WHERE id = %s", (siparis_id,))
    print(f"Sipariş işlendi: {siparis_id}", flush=True)
