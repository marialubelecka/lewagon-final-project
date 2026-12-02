-- Verdict par métier : scénario central vs scénario pessimiste.
-- Central     : prix haut, supervision de base (seed), gain du dev = part_poste du seed (+21 %, Google 2024)
-- Pessimiste  : prix haut, supervision maximale de la plage (50 %), gain du dev = -19 % (METR 2025)
-- Verdict     : ✅ rentable si le gain pessimiste est positif ET la marge de qualité >= seuil
--               ⚠️ sous conditions si seul le gain central est positif
--               ❌ pas rentable sinon
-- La qualité minimale pessimiste vaut NULL (« n/a ») quand aucun niveau de qualité ne rend l'IA rentable.

with parametres as (
    select * from {{ ref('hyp_parametres_metiers') }}
),

licences as (
    select * from {{ ref('hyp_licences_ia') }}
),

cout_humain as (
    select soc_2018_code, cout_humain_usd from {{ ref('mart_metiers') }}
),

base as (
    select
        p.metier,
        p.soc_2018_code,
        l.type_usage,
        p.facteur_qualite,
        l.licence_annuelle_haut_usd                           as licence_usd,
        c.cout_humain_usd,
        p.part_poste                                          as part_poste_central,
        p.part_supervision                                    as supervision_centrale,
        if(l.type_usage = 'assistance',
           {{ var('gain_dev_pessimiste') }}, p.part_poste)    as part_poste_pessimiste,
        if(p.part_supervision = 0, 0.0,
           {{ var('plage_supervision') | max }})               as supervision_pessimiste
    from parametres as p
    inner join licences    as l on p.metier = l.metier
    inner join cout_humain as c on p.soc_2018_code = c.soc_2018_code
),

calcul as (
    select
        *,
        licence_usd + supervision_centrale   * cout_humain_usd as cout_ia_central_usd,
        licence_usd + supervision_pessimiste * cout_humain_usd as cout_ia_pessimiste_usd
    from base
),

resultats as (
    select
        metier,
        soc_2018_code,
        type_usage,
        facteur_qualite                                                                   as qualite_retenue,
        round(cout_humain_usd, 0)                                                         as cout_humain_usd,
        round(cout_ia_central_usd, 0)                                                     as cout_ia_central_usd,
        round(cout_ia_pessimiste_usd, 0)                                                  as cout_ia_pessimiste_usd,
        round(part_poste_central    * facteur_qualite * cout_humain_usd - cout_ia_central_usd, 0)    as gain_central_usd,
        round(part_poste_pessimiste * facteur_qualite * cout_humain_usd - cout_ia_pessimiste_usd, 0) as gain_pessimiste_usd,
        round(safe_divide(cout_ia_central_usd, part_poste_central * cout_humain_usd), 3)  as qualite_minimale_centrale,
        if(part_poste_pessimiste > 0,
           round(cout_ia_pessimiste_usd / (part_poste_pessimiste * cout_humain_usd), 3),
           null)                                                                          as qualite_minimale_pessimiste
    from calcul
)

select
    *,
    round(qualite_retenue - qualite_minimale_pessimiste, 3) as marge_qualite,
    case
        when gain_pessimiste_usd > 0
             and qualite_retenue - qualite_minimale_pessimiste >= {{ var('marge_qualite_min') }}
            then '✅ rentable'
        when gain_central_usd > 0
            then '⚠️ sous conditions'
        else '❌ pas rentable'
    end as verdict
from resultats
