import mysql.connector

def conectar():
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Nemessis25#"
    )
    cursor = conexao.cursor()
    return conexao, cursor


def criar_banco():
    conexao, cursor = conectar()

    cursor.execute("SHOW DATABASES LIKE 'cep';")
    if not cursor.fetchone():
        cursor.execute("CREATE DATABASE cep")
        conexao.commit()

    cursor.execute("USE cep;")

    cursor.execute("SHOW TABLES LIKE 'endereco';")
    if not cursor.fetchone():
        cursor.execute("""
            CREATE TABLE endereco(
                cep VARCHAR(10),
                logradouro VARCHAR(100),
                bairro VARCHAR(100),
                localidade VARCHAR(100),
                uf VARCHAR(2)
            );
        """)
        conexao.commit()

    cursor.close()
    conexao.close()


def inserir_valor(cep, logradouro, bairro, localidade, uf):
    conexao, cursor = conectar()
    cursor.execute("USE cep;")

    sql = """
    INSERT INTO endereco (cep, logradouro, bairro, localidade, uf)
    VALUES (%s, %s, %s, %s, %s)
    """
    valores = (cep, logradouro, bairro, localidade, uf)
    cursor.execute(sql, valores)
    conexao.commit()

    cursor.close()
    conexao.close()


def ver_banco():
    conexao, cursor = conectar()
    cursor.execute("USE cep;")

    cursor.execute("SELECT * FROM endereco")
    resultado = cursor.fetchall()

    cursor.close()
    conexao.close()
    return resultado
