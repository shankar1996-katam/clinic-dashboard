import os
import streamlit as st
from databricks import sql
from databricks.sdk.core import Config

st.set_page_config(page_title="Clinic Dashboard", layout="wide")
cfg = Config()

@st.cache_data(ttl=300)
def run_query(q):
    with sql.connect(
        server_hostname=cfg.host,
        http_path=f"/sql/1.0/warehouses/{os.getenv('DATABRICKS_WAREHOUSE_ID')}",
        credentials_provider=lambda: cfg.authenticate,
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(q)
            return cur.fetchall_arrow().to_pandas()

st.title("Clinic Dashboard")
