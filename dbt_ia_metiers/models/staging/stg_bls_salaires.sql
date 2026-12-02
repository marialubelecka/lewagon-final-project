-- Salaires et emploi US par métier (BLS OEWS mai 2025, codes SOC 2018)
-- On garde le niveau "detailed" : un code métier = une ligne
-- Les valeurs non publiées ('*', '#') deviennent NULL grâce à safe_cast
with source as (
    select * from {{ source('raw', 'bls_oews_2025') }}
)

select
    cast(occ_code as string)          as soc_2018_code,
    cast(occ_title as string)         as intitule_bls,
    safe_cast(tot_emp as int64)       as emploi_us,
    safe_cast(a_pct10 as float64)     as salaire_p10_usd,
    safe_cast(a_median as float64)    as salaire_median_usd,
    safe_cast(a_pct90 as float64)     as salaire_p90_usd
from source
where o_group = 'detailed'
