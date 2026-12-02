-- Une ligne par métier (code SOC 2018) : salaires BLS 2025, exposition réelle à l'IA (Anthropic 2026)
-- et risque théorique d'automatisation (Frey & Osborne 2013).
-- Frey & Osborne utilise les codes SOC 2010 : on les passe en 2018 avec la table de correspondance.
-- Quand plusieurs codes 2010 donnent le même code 2018, on fait la moyenne
-- (ex. développeurs : 15-1132 = 0,042 et 15-1133 = 0,13 -> 15-1252 = 0,086, soit ~9 %).

with bls as (
    select * from {{ ref('stg_bls_salaires') }}
),

exposition as (
    select * from {{ ref('stg_anthropic_exposition') }}
),

risque_2018 as (
    select
        cw.soc_2018_code,
        avg(r.proba_automatisation)   as risque_2013,
        count(*)                      as nb_codes_2010
    from {{ ref('stg_automation_risque') }} as r
    inner join {{ ref('stg_soc_crosswalk') }} as cw
        on r.soc_2010_code = cw.soc_2010_code
    group by cw.soc_2018_code
)

select
    bls.soc_2018_code,
    bls.intitule_bls,
    left(bls.soc_2018_code, 2)        as famille_soc,
    bls.emploi_us,
    bls.salaire_p10_usd,
    bls.salaire_median_usd,
    bls.salaire_p90_usd,
    exposition.exposition_ia,
    risque_2018.risque_2013,
    risque_2018.nb_codes_2010
from bls
left join exposition
    on bls.soc_2018_code = exposition.soc_2018_code
left join risque_2018
    on bls.soc_2018_code = risque_2018.soc_2018_code
