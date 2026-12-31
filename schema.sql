CREATE TABLE readings (
    station_id INTEGER,
    last_updated TIMESTAMPTZ,
    last_reported TIMESTAMPTZ,
    bikes_available INTEGER,
    mechanical INTEGER,
    ebikes INTEGER,
    docks_available INTEGER,
    status TEXT,
    is_installed BOOLEAN,
    is_renting BOOLEAN,
    is_returning BOOLEAN,

    PRIMARY KEY (station_id, last_updated)
);