select
    codigo as codigo_serie,
    strptime(data, '%d/%m/%Y')::date as data_referencia,
    valor::decimal(18, 6) as valor,
    carregado_em
from {{ source('raw', 'series') }}
