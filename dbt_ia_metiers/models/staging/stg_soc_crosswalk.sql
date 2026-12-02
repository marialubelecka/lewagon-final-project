-- Table de passage SOC 2010 -> SOC 2018 (BLS)
-- Relation plusieurs-à-plusieurs : ex. 15-1132 et 15-1133 -> 15-1252 (développeurs)
with source as (
    select * from {{ source('raw', 'soc_crosswalk_2010_2018') }}
)

select
    cast(soc_2010_code as string)   as soc_2010_code,
    cast(soc_2010_title as string)  as titre_2010,
    cast(soc_2018_code as string)   as soc_2018_code,
    cast(soc_2018_title as string)  as titre_2018
from source
