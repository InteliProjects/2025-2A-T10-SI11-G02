import clickhouse_connect
import json
import pandas as pd
import pandasql as ps
import regex as re
# services/conn.py
import math

JS_MAX_SAFE_INT = 2**53 - 1
SAFE_INT_FIELDS = {"NR_ART", "CREASP", "NR_EMP", "CEP_PROF", "CEP_EMP", "CEP_OBRA"}


class Conn:
    def __init__(self):
        try:
            self.client = clickhouse_connect.get_client(
                host='10.140.0.17',
                port=8123,
                username='readonly_user',
                password='readonly_password',
                database='default'
            )
        except Exception as e:
            print(f"Connection failed: {e}\n Using mocked data.")
            self.client = MockConn()


    def run_query(self, query, parameters=None):
        try:
            result = self.client.query(query, parameters)
            columns = result.column_names
            rows = result.result_rows

            out = []
            for row in rows:
                row_dict = {}
                for col, val in zip(columns, row):
                    # 1) Forçar string em campos sensíveis
                    if col in SAFE_INT_FIELDS and val is not None:
                        s = str(val)
                        if s.endswith(".0"):
                            s = s[:-2]  # tira ".0"
                        row_dict[col] = s
                        continue

                    # 2) Se for int gigante, transformar em string
                    if isinstance(val, int) and abs(val) > JS_MAX_SAFE_INT:
                        row_dict[col] = str(val)
                        continue

                    # 3) Se vier float que na prática é inteiro (ex.: 12345000.0), envie string
                    if isinstance(val, float) and val.is_integer() and col.upper().startswith(("NR_", "CEP", "CREA")):
                        row_dict[col] = str(int(val))
                        continue

                    # 4) Caso geral: mantenha
                    row_dict[col] = val

                out.append(row_dict)

            return out
        except Exception as e:
            print(f"Query failed: {e}")
            return None

class SimpleResult:
    def __init__(self, columns, rows):
        self.column_names = columns
        self.result_rows = rows

class MockConn:
    def query(self, query, parameters=None):
        import json, pandas as pd, pandasql as ps, regex as re
        query = query.replace("%s", "?")
        if parameters:
            for param in parameters:
                if isinstance(param, str):
                    param = f'"{param}"'
                query = query.replace("?", str(param), 1)

        # Troca nome da tabela por df
        match = re.search(r'FROM\s+(\w+)', query, re.IGNORECASE)
        if match:
            table_name = match.group(1)
            query = query.replace(table_name, "df")

        print(query)

        path = "mock files/mock_data.json"
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        arts_list = data.get("arts", [])
        if not arts_list:
            print("No arts data found in the JSON file.")
            return SimpleResult([], [])

        df = pd.DataFrame(arts_list)

        # (Opcional) evitar problemas de comparação com NR_ART gigante:
        # df["NR_ART"] = df["NR_ART"].astype(str)

        result_df = ps.sqldf(query, locals())

        # Imitar o result do ClickHouse
        columns = list(result_df.columns)
        rows = [tuple(x) for x in result_df.itertuples(index=False, name=None)]
        return SimpleResult(columns, rows)