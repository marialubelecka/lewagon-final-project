-- Exposition observée à l'IA (Anthropic Economic Index, codes SOC 2018)
with source as (
    select * from {{ source('raw', 'anthropic_job_exposure') }}
)

select
    cast(occ_code as string)                 as soc_2018_code,
    cast(title as string)                    as metier_us,
    safe_cast(observed_exposure as float64)  as exposition_ia
from source
