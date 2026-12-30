CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE projects (
    project_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    initiation_date DATE NOT NULL,
    end_date DATE NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE polygons (
    polygon_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id UUID NOT NULL REFERENCES projects(project_id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'intervention',
    geom GEOMETRY(Polygon, 4326) NOT NULL,
    area_ha NUMERIC(12,4),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE sensor_nodes (
    node_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    polygon_id UUID NOT NULL REFERENCES polygons(polygon_id) ON DELETE CASCADE,
    device_uid TEXT UNIQUE NOT NULL,
    installed_at TIMESTAMPTZ,
    active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE raw_telemetry (
    time TIMESTAMPTZ NOT NULL,
    polygon_id UUID NOT NULL REFERENCES polygons(polygon_id),
    node_id UUID REFERENCES sensor_nodes(node_id),
    ph NUMERIC(4,2),
    ec_ds_m NUMERIC(8,3),
    moisture_pct NUMERIC(5,2),
    temp_c NUMERIC(5,2),
    n_mg_kg NUMERIC(8,2),
    p_mg_kg NUMERIC(8,2),
    k_mg_kg NUMERIC(8,2),
    soc_pct NUMERIC(5,3),
    bulk_density_g_cm3 NUMERIC(5,3),
    coarse_frag_pct NUMERIC(5,2) DEFAULT 0,
    source TEXT NOT NULL DEFAULT 'sensor',
    qc_flag TEXT NOT NULL DEFAULT 'unchecked'
);

SELECT create_hypertable('raw_telemetry', 'time', if_not_exists => TRUE);

CREATE TABLE audit_log (
    audit_id BIGSERIAL PRIMARY KEY,
    table_name TEXT NOT NULL,
    record_ref TEXT,
    action TEXT NOT NULL,
    actor TEXT NOT NULL,
    details JSONB,
    logged_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
