select codigo_serie, data_referencia
from {{ ref('fct_indicador') }}
group by all
having count(*) > 1
