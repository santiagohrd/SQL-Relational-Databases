import psycopg2;

# 1. Conexión a la db
conn = psycopg2.connect(
    dbname="eurocopa",
    user="postgres",
    password="Akaler-1207",
    host="127.0.0.1",
    port=5432
)

cur = conn.cursor()

# 2. CONSULTAS SQL (el software las construye)

sql_avg_age = """
    SELECT club, AVG(edad) AS average_age
    FROM jugadores
    GROUP BY club
    ORDER BY average_age;
"""

sql_youngest = """
    SELECT nombre_jugador, edad, club
    FROM jugadores
    ORDER BY edad ASC
    LIMIT 1;
"""

sql_oldest_by_country = """
    SELECT id_pais, nombre_jugador, edad
    FROM (
        SELECT 
            nombre_jugador,
            id_pais,
            edad,
            RANK() OVER (PARTITION BY id_pais ORDER BY edad DESC) AS rk
        FROM jugadores
    ) t
    WHERE rk = 1
    ORDER BY id_pais;
"""

# 3. Consultas

cur.execute(sql_avg_age)
avg_age_results = cur.fetchall()

cur.execute(sql_youngest)
youngest = cur.fetchone()

cur.execute(sql_oldest_by_country)
oldest_results = cur.fetchall()

# 4. Imprimibles

print("\n=== PROMEDIO DE EDAD POR EQUIPO ===")
for row in avg_age_results:
    print(f"Equipo: {row[0]}, Promedio: {row[1]:.2f}")

print("\n=== JUGADOR MÁS JOVEN DEL TORNEO ===")
print(f"Nombre: {youngest[0]}, Edad: {youngest[1]}, País: {youngest[2]}, Equipo: {youngest[3]}")

print("\n=== JUGADORES MÁS VIEJOS POR PAÍS ===")
for row in oldest_results:
    print(f"País: {row[0]}, Jugador: {row[1]}, Edad: {row[2]}")

# Cerrar conexión
cur.close()
conn.close()
