#engenheir civil                      6930515
# engenheir agronom                    2596496
# engenheir eletricista                2247711
# engenheir mecanic                    1352189
# engenheir eletricista - eletronic     178036
# engenheir de producao - mecanic       132778
# engenheir industrial - mecanic         54533
# engenheir ambiental                     7729

import pandas as pd

substituir = {
    "engenheir agronom" : ["engenheir ambiental", "engenheir agronom"],
    "engenheir eletricista" : ["engenheir eletricista", "engenheir eletricista - eletronic"],
    "engenheir mecanic" : ["engenheir mecanic", "engenheir de producao - mecanic", "engenheir industrial - mecanic"],
    "engenheir civil" : ["engenheir civil"]
}

df = pd.read_parquet('filtered_data.parquet')

# NORMALIZAR A COLUNA TITULO_PRINCIPAL COM AS SUBSTITUIÇÕES
# build a flat mapping from each variant -> canonical label
flat_map = {}
for canonical, variants in substituir.items():
    for v in variants:
        flat_map[v] = canonical

# apply mapping; keep original values for items not in the map
df['TITULO_NORM'] = df['TITULO_NORM'].replace(flat_map)

# save (no need to store pandas index unless you want it)
df.to_parquet('filtered_data.parquet', index=True)

print("Filtered data saved to 'filtered_data.parquet'")
