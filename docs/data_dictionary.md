# Data dictionary

| Field | Meaning | Type |
|---|---|---|
| odi_number | NHTSA complaint identifier; database primary key | integer |
| manufacturer | Manufacturer named in the complaint | text |
| crash, fire | Whether a crash or fire was reported | boolean |
| injuries, deaths | Counts reported for the complaint | integer |
| date_incident, date_filed | Incident and complaint filing dates | date/time |
| components | NHTSA vehicle-system components named in the complaint | text |
| summary | Complainant narrative | text |
| days_to_file | Days from incident to filing | integer |
| serious_event | 1 if crash, fire, injury, or death was reported | integer |
| component_count | Number of comma-separated components | integer |
