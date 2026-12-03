-- Tous les métiers US avec leur coût employeur, leur risque 2013 et leur exposition 2026.
-- Sert à la page « Les 700 métiers » du dashboard et à la slide « Théorie vs réalité ».
-- Coût humain chargé = salaire annuel brut × (1 + charges employeur), charges = 43 % (BLS ECEC juin 2026).

with metiers as (
    select * from {{ ref('int_metiers') }}
),

etudies as (
    select soc_2018_code, metier from {{ ref('hyp_parametres_metiers') }}
)

select
    metiers.*,
    etudies.metier                                                             as metier_etudie,
    etudies.metier is not null                                                 as est_metier_etudie,
    round(metiers.salaire_median_usd * (1 + {{ var('taux_charges_employeur') }}), 0) as cout_humain_usd,
    round(metiers.salaire_p10_usd    * (1 + {{ var('taux_charges_employeur') }}), 0) as cout_humain_p10_usd,
    round(metiers.salaire_p90_usd    * (1 + {{ var('taux_charges_employeur') }}), 0) as cout_humain_p90_usd,
    metiers.exposition_ia - metiers.risque_2013                                as ecart_realite_theorie
from metiers
left join etudies
    on metiers.soc_2018_code = etudies.soc_2018_code
