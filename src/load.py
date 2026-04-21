import pandas as pd
from sqlalchemy import create_engine

def load_to_warehouse(dim_city, dim_date, dim_source, fact_climate_daily):
    """
    Carga las dimensiones y la tabla de hechos en la base de datos MySQL/PostgreSQL.
    """
    print("Iniciando carga al Data Warehouse...")

    db_url = 'mysql+pymysql://root:Elefante2511:@localhost:3306/etl_project'
    
    try:
        # Crear el motor de conexión
        engine = create_engine(db_url)

        # CARGAR DIMENSIONES
        print("Cargando tabla: dim_city...")
        dim_city.to_sql('dim_city', con=engine, if_exists='replace', index=False)
        
        print("Cargando tabla: dim_date...")
        dim_date.to_sql('dim_date', con=engine, if_exists='replace', index=False)
        
        print("Cargando tabla: dim_source...")
        dim_source.to_sql('dim_source', con=engine, if_exists='replace', index=False)

        # CARGAR TABLA DE HECHOS
        print("Cargando tabla de hechos: fact_climate_daily...")
        fact_climate_daily.to_sql('fact_climate_daily', con=engine, if_exists='replace', index=False)

        print("✅ ¡CARGA AL DATA WAREHOUSE COMPLETADA CON ÉXITO!")
        
    except Exception as e:
        print(f"❌ Error durante la carga a la base de datos: {e}")