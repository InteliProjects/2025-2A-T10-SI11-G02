from services.conn import Conn

sql = """
    SELECT distinct CREASP,NR_ART FROM arts WHERE STATUS_ART = 'ANULADA' LIMIT 100
"""

client = Conn()
result = client.run_query(sql)
for row in result:
    print(row)