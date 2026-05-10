from database import conectar

def registrar_peso(id_cliente, peso, fecha):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO peso (id_cliente, peso, fecha)
        VALUES (%s, %s, %s)
    """, (id_cliente, peso, fecha))
    db.commit()
    db.close()

def obtener_pesos():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        SELECT id_cliente, peso, fecha
        FROM peso
        ORDER BY fecha ASC
    """)
    datos = cursor.fetchall()
    db.close()
    return datos
