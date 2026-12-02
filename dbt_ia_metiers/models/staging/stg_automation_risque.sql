-- Risque théorique d'automatisation (Frey & Osborne 2013, codes SOC 2010)
-- Les colonnes d'emploi par État ne servent pas à l'analyse : on ne les garde pas
with source as (
    select * from {{ source('raw', 'automation_frey_osborne') }}
)

select
    cast(soc as string)                as soc_2010_code,
    cast(occupation as string)         as metier_2010,
    safe_cast(probability as float64)  as proba_automatisation
from source
