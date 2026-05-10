from database import conectar

def obtener_clientes():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("SELECT id, nombre, email, numero, peso_actual FROM clientes")
    datos = cursor.fetchall()
    db.close()
    return datos

def crear_cliente(nombre, email, numero, peso):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO clientes (nombre, email, numero, peso_actual, fecha_registro)
        VALUES (%s, %s, %s, %s, CURDATE())
    """, (nombre, email, numero, peso))
    db.commit()
    db.close()

def actualizar_cliente(id_cliente, nombre, email, numero, peso):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("""
        UPDATE clientes 
        SET nombre=%s, email=%s, numero=%s, peso_actual=%s
        WHERE id=%s
    """, (nombre, email, numero, peso, id_cliente))
    db.commit()
    db.close()

def eliminar_cliente(id_cliente):
    db = conectar()
    cursor = db.cursor()
    cursor.execute("DELETE FROM clientes WHERE id=%s", (id_cliente,))
    db.commit()
    db.close()

def contar_clientes():
    db = conectar()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM clientes")
    total = cursor.fetchone()[0]
    db.close()
    return total
