select *
from (values
    (1, 'Dólar (venda)', 'BRL por USD', 'diária (dias úteis)'),
    (432, 'Meta Selic', '% ao ano', 'diária'),
    (433, 'IPCA', '% no mês', 'mensal')
) as t (codigo_serie, indicador, unidade, frequencia)
