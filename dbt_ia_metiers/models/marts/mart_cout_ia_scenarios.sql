-- Coût total de l'IA et gain annuel pour chaque scénario : 3 métiers × prix (bas / haut) × supervision.
-- Coût total IA = licence + part de supervision × coût humain chargé
-- Gain annuel   = part du poste × facteur qualité × coût humain − coût total IA
-- Qualité minimale = coût total IA ÷ (part du poste × coût humain) : en dessous, l'IA n'est plus rentable.
-- Hypothèses : seeds hyp_licences_ia et hyp_parametres_metiers. Le développeur n'a pas de supervision
-- (l'IA l'assiste, il garde son poste).

with parametres as (
    select * from {{ ref('hyp_parametres_metiers') }}
),

licences as (
    select * from {{ ref('hyp_licences_ia') }}
),

cout_humain as (
    select soc_2018_code, cout_humain_usd from {{ ref('mart_metiers') }}
),

prix as (
    select metier, outil, type_usage, 'bas'  as niveau_prix, licence_annuelle_bas_usd  as licence_usd from licences
    union all
    select metier, outil, type_usage, 'haut' as niveau_prix, licence_annuelle_haut_usd as licence_usd from licences
),

supervision as (
    select
        metier,
        niveau_supervision
    from parametres,
    unnest(
        if(part_supervision = 0, [0.0], [{{ var('plage_supervision') | join(', ') }}])
    ) as niveau_supervision
),

scenarios as (
    select
        p.metier,
        p.soc_2018_code,
        prix.outil,
        prix.type_usage,
        prix.niveau_prix,
        s.niveau_supervision                                as part_supervision,
        p.part_poste,
        p.facteur_qualite,
        prix.licence_usd,
        c.cout_humain_usd,
        s.niveau_supervision * c.cout_humain_usd            as cout_supervision_usd,
        prix.licence_usd + s.niveau_supervision * c.cout_humain_usd as cout_ia_total_usd
    from parametres as p
    inner join prix        on p.metier = prix.metier
    inner join supervision as s on p.metier = s.metier
    inner join cout_humain as c on p.soc_2018_code = c.soc_2018_code
)

select
    metier,
    soc_2018_code,
    outil,
    type_usage,
    niveau_prix,
    part_supervision,
    part_poste,
    facteur_qualite,
    round(licence_usd, 0)                                                     as licence_usd,
    round(cout_humain_usd, 0)                                                 as cout_humain_usd,
    round(cout_supervision_usd, 0)                                            as cout_supervision_usd,
    round(cout_ia_total_usd, 0)                                               as cout_ia_total_usd,
    round(part_poste * facteur_qualite * cout_humain_usd - cout_ia_total_usd, 0) as gain_annuel_usd,
    round(safe_divide(cout_ia_total_usd, part_poste * cout_humain_usd), 3)    as qualite_minimale
from scenarios
