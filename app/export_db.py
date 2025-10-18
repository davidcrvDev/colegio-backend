# app/utils/export_db.py
import pandas as pd
from sqlalchemy import create_engine

def export_to_excel():
    engine = create_engine("postgresql://postgres:123@localhost:5432/colegio_cambridge")

    # ejemplo: exportar varias tablas
    tables = ["area", "oficina", "empleado", "salon"]

    with pd.ExcelWriter("datos_institucion.xlsx", engine="openpyxl") as writer:
        for table in tables:
            df = pd.read_sql(f"SELECT * FROM {table}", engine)
            df.to_excel(writer, sheet_name=table, index=False)

    print("✅ Datos exportados a datos_institucion.xlsx")
