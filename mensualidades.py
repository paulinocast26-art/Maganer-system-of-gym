from database import conectar

def registrar_mensualidad(id_cliente, pago, fecha, vence):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO mensualidades (id_cliente, pago, fecha, vence)
        VALUES (%s, %s, %s, %s)
    """, (id_cliente, pago, fecha, vence))
    db.commit()
    db.close()

def obtener_mensualidades():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        SELECT id, id_cliente, pago, fecha, vence
        FROM mensualidades
        ORDER BY fecha DESC
    """)
    datos = cursor.fetchall()
    db.close()
    return datos

def mensualidades_vencidas():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        SELECT id, id_cliente, pago, fecha, vence
        FROM mensualidades
        WHERE vence < CURDATE()
    """)
    datos = cursor.fetchall()
    db.close()
    return datos

def ingresos_mes():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        SELECT IFNULL(SUM(pago), 0)
        FROM mensualidades
        WHERE MONTH(fecha) = MONTH(CURDATE())
        AND YEAR(fecha) = YEAR(CURDATE())
    """)
    total = cursor.fetchone()[0]
    db.close()
    return total

def clientes_activos():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        SELECT COUNT(DISTINCT id_cliente)
        FROM mensualidades
        WHERE vence >= CURDATE()
    """)
    total = cursor.fetchone()[0]
    db.close()
    return total
