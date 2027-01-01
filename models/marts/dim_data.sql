with limites as (
    select min(data_referencia) as inicio, max(data_referencia) as fim
    from {{ ref('stg_series') }}
),
dias as (
    select unnest(generate_series(inicio, fim, interval 1 day))::date as data
    from limites
)
select
    data,
    year(data) as ano,
    month(data) as mes,
    isodow(data) in (6, 7) as fim_de_semana
from dias
