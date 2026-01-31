import mysql.connector
from datetime import date
#gets
def get_connection():
    return mysql.connector.connect(
        host="193.203.166.183",
        user="u705279907_hack",
        password="Hack123456789_",
        database="u705279907_hack"
    )

def get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    sql = "SELECT * FROM users WHERE email = %s"
    cursor.execute(sql, (email,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user

def get_user_emissions(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
    SELECT semana_inicio, semana_fin, emisiones_kg_co2, consumo_agua_litros
    FROM carbon_emissions_weekly
    WHERE user_id = %s
    ORDER BY semana_inicio DESC
    """

    cursor.execute(sql, (user_id,))
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data

def get_user_recommendations(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    sql = """
    SELECT r.titulo, r.descripcion, ur.estado,
           ur.fecha_asignacion, ur.fecha_limite, ur.fecha_cumplimiento
    FROM user_recommendations ur
    JOIN recommendations r ON ur.recommendation_id = r.id
    WHERE ur.user_id = %s
    """

    cursor.execute(sql, (user_id,))
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data
#appends
def append_user(nombre, apellido, email, password_hash):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO users (nombre, apellido, email, password_hash)
    VALUES (%s, %s, %s, %s)
    """
    values = (nombre, apellido, email, password_hash)

    cursor.execute(sql, values)
    conn.commit()

    user_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return user_id

def append_weekly_emission(user_id, semana_inicio, semana_fin, emisiones_kg, agua_litros):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO carbon_emissions_weekly
    (user_id, semana_inicio, semana_fin, emisiones_kg_co2, consumo_agua_litros)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (user_id, semana_inicio, semana_fin, emisiones_kg, agua_litros)

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()

def append_recommendation(titulo, descripcion, impacto_kg, plazo_dias):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO recommendations (titulo, descripcion, impacto_estimado_kg_co2, plazo_dias)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql, (titulo, descripcion, impacto_kg, plazo_dias))
    conn.commit()

    cursor.close()
    conn.close()
from datetime import date, timedelta

def append_recommendation_to_user(user_id, recommendation_id, plazo_dias):
    conn = get_connection()
    cursor = conn.cursor()

    fecha_asignacion = date.today()
    fecha_limite = fecha_asignacion + timedelta(days=plazo_dias)

    sql = """
    INSERT INTO user_recommendations
    (user_id, recommendation_id, fecha_asignacion, fecha_limite)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(sql, (user_id, recommendation_id, fecha_asignacion, fecha_limite))
    conn.commit()

    cursor.close()
    conn.close()


def append_recommendation_completed(user_recommendation_id):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    UPDATE user_recommendations
    SET estado = 'cumplida', fecha_cumplimiento = %s
    WHERE id = %s
    """

    cursor.execute(sql, (date.today(), user_recommendation_id))
    conn.commit()

    cursor.close()
    conn.close()
