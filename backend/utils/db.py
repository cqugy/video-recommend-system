import pymysql
from config import DB_CONFIG

def get_conn():
    return pymysql.connect(**DB_CONFIG)

def query(sql, params=None):
    conn = get_conn()
    cursor = conn.cursor(pymysql.cursors.DictCursor)
    cursor.execute(sql, params)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

def execute(sql, params=None):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(sql, params)
    conn.commit()
    cursor.close()
    conn.close()