CREATE TABLE siparisler (
    id               SERIAL PRIMARY KEY,
    urun             TEXT NOT NULL,
    adet             INT NOT NULL,
    durum            TEXT NOT NULL DEFAULT 'bekliyor',
    olusturma_zamani TIMESTAMPTZ NOT NULL DEFAULT now()
);
