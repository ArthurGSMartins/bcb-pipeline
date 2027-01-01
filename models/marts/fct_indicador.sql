select codigo_serie, data_referencia, valor
from {{ ref('stg_series') }}
