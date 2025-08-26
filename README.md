# Summary

ℹ️ This analysis was conducted as part of the _MSc in Artificial Intelligence_ program in University of Essex, Course 'Launch into Computing July 2025 A'.

## Assignment Instructions:
Download a publicly available dataset (e.g., global temperature trends, e-commerce sales, or COVID-19 statistics). Using Python (Pandas and Matplotlib libraries), perform the following:

Load and clean the dataset.
Conduct a basic analysis (e.g., mean, median, trends, correlations).
Create visualisations to showcase key insights (e.g., bar graphs, line charts).

## Approach
A dataset of bicycle accidents recorded between January 2020 and June 2025 was used (Ayuntamiento de Madrid, 2025). It contains police accident reports where a bicycle was involved.  

Normalisation was applied to differentiate weekdays from weekends, regular days from public holidays (Ayuntamiento de Madrid, 2025), and daytime from night-time (U.S. Naval Observatory, 2025).  

Extrapolation based on neighbourhood population was conducted using reported bicycle usage (Ayuntamiento de Madrid, 2024). The report provides figures by district, age, and sex, but not collectively. Age groups were aligned with this report to ensure consistency and improve readability as Child (0 to 9 years old), Young (10 to 29), Adult (30 to 54), Older Adult (55 to 64), and Elderly (65+).

## Limitations
- The analysed period includes:  
  - The COVID-19 lockdown in Madrid during 2020.  
  - Data from 2025 up to June.  
  - The most recent records, which may be revised within six months of publication.  

- Normalisation may be inaccurate, as it relies solely on the 2024 bicycle usage report (Ayuntamiento de Madrid, 2024); no equivalent reports were found.  
- Extrapolations were based on district-level population distribution in 2025 (Ayuntamiento de Madrid, 2025); no earlier data were available.  
- Weather data (e.g., rainfall) were unavailable, preventing analysis of whether accidents increase on rainy days. This may lead to misleading interpretations.  
- Geo-spatial data were not cross-referenced
- Bicycle lanes were not considered
- Bicycle traffic sensor measurements by district were not used, and it could reflect rush hour.

# Conclusion
There is a slight but steady increase in bicycle accidents each year, with steady seasonality during summer holidays and plain winter, which may be affected by unusual rainfalls. Intoxicated cyclist involved in accidents were scarse. The absolute number of nighttime accidents concentrated in downtown districts of Chamberi, Centro and Chamartin.
There is an unusually high quantity of Young cyclist involved in accidents as passengers, while Elderly and Older Adults are mainly affected as pedestrians on bicyle accidents.
Most accidents were falls, occuring in Moncloa-Aravaca, Moratalaz or Fuencarral-El Pardo, not dense or central districts.
Rear-end collisions occur in Salamanca, Tetuan and Centro, where bicycle traffic goes along with the rest of the vehicles (own observation), which is consistent with traffic dyunamics in these areas.
By considering reported usage of the bicycle on each age group, Older Adults face approximately four times the risk of accident compared to other age groups. 
Male Older Adults are more prone to accidents, with figures that nearly double those of Adult Males. Conversely, Female Older Adults are rarely invoved in accidents, even considering their proportion of accidents over drivers of their age group. Further analysis of available data cross-referenced with other sources is suggested for better understanding of accident causes.
The graphs presented in this document are designed for standalone interpretation. Each figure includes axes, labels, and legends to facilitate understanding without the need for external information. Collectively, they provide a clear overview of the distributions, trends, and particularities of the analyzed data.

# Declaration of use of AI tools
Visualisation from Chi^2 onwards were enhanced with Claude Sonnet 4 (Anthropic, 2025). Interpretation and analytical conclusions are the autorh's own.
ChatGPT (OpenAI, 2025) was used to correct English grammar and translate glossaries.

---

## 🗺️ Yearly Maps

*Geographic distribution of accidents by year*

### Bicycle accidents Madrid - Year  2020

![Bicycle accidents Madrid - Year  2020](output_graphs/Bicycle%20accidents%20Madrid%20-%20Year_%202020.png)

### Bicycle accidents Madrid - Year  2021

![Bicycle accidents Madrid - Year  2021](output_graphs/Bicycle%20accidents%20Madrid%20-%20Year_%202021.png)

### Bicycle accidents Madrid - Year  2022

![Bicycle accidents Madrid - Year  2022](output_graphs/Bicycle%20accidents%20Madrid%20-%20Year_%202022.png)

### Bicycle accidents Madrid - Year  2023

![Bicycle accidents Madrid - Year  2023](output_graphs/Bicycle%20accidents%20Madrid%20-%20Year_%202023.png)

### Bicycle accidents Madrid - Year  2024

![Bicycle accidents Madrid - Year  2024](output_graphs/Bicycle%20accidents%20Madrid%20-%20Year_%202024.png)

### Bicycle accidents Madrid - Year  2025

![Bicycle accidents Madrid - Year  2025](output_graphs/Bicycle%20accidents%20Madrid%20-%20Year_%202025.png)


---

## 🔗 Association Analysis

*Association strength analysis using Cramér's V*

### Association Strength Analysis  Cramér's V with 'accident type'

![Association Strength Analysis  Cramér's V with 'accident type'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'accident_type'.png)

### Association Strength Analysis  Cramér's V with 'age group'

![Association Strength Analysis  Cramér's V with 'age group'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'age_group'.png)

### Association Strength Analysis  Cramér's V with 'day'

![Association Strength Analysis  Cramér's V with 'day'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'day'.png)

### Association Strength Analysis  Cramér's V with 'district'

![Association Strength Analysis  Cramér's V with 'district'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'district'.png)

### Association Strength Analysis  Cramér's V with 'hour'

![Association Strength Analysis  Cramér's V with 'hour'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'hour'.png)

### Association Strength Analysis  Cramér's V with 'injury'

![Association Strength Analysis  Cramér's V with 'injury'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'injury'.png)

### Association Strength Analysis  Cramér's V with 'is holiday'

![Association Strength Analysis  Cramér's V with 'is holiday'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'is_holiday'.png)

### Association Strength Analysis  Cramér's V with 'is nighttime'

![Association Strength Analysis  Cramér's V with 'is nighttime'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'is_nighttime'.png)

### Association Strength Analysis  Cramér's V with 'is weekend'

![Association Strength Analysis  Cramér's V with 'is weekend'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'is_weekend'.png)

### Association Strength Analysis  Cramér's V with 'month'

![Association Strength Analysis  Cramér's V with 'month'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'month'.png)

### Association Strength Analysis  Cramér's V with 'person type'

![Association Strength Analysis  Cramér's V with 'person type'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'person_type'.png)

### Association Strength Analysis  Cramér's V with 'positive alcohol'

![Association Strength Analysis  Cramér's V with 'positive alcohol'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'positive_alcohol'.png)

### Association Strength Analysis  Cramér's V with 'positive drug'

![Association Strength Analysis  Cramér's V with 'positive drug'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'positive_drug'.png)

### Association Strength Analysis  Cramér's V with 'sex'

![Association Strength Analysis  Cramér's V with 'sex'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'sex'.png)

### Association Strength Analysis  Cramér's V with 'vehicle type'

![Association Strength Analysis  Cramér's V with 'vehicle type'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'vehicle_type'.png)

### Association Strength Analysis  Cramér's V with 'weather condition'

![Association Strength Analysis  Cramér's V with 'weather condition'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'weather_condition'.png)

### Association Strength Analysis  Cramér's V with 'year'

![Association Strength Analysis  Cramér's V with 'year'](output_graphs/Association%20Strength%20Analysis_%20Cramér's%20V%20with%20'year'.png)


### Significant Variable Associations Summary

![Significant Variable Associations Summary](output_graphs/Significant%20Variable%20Associations%20Summary.png)

---

## Heatmap absolute accidents

### Cross tabulation #1 - Accident Type vs Person type 

![Cross tabulation #1 Accident Type vs Person type](output_graphs/ANALYSIS%20%2301_%20Cross-tabulation%20Analysis.png)

### Cross tabulation #2 - Hour vs Positive Alcohol

![Cross tabulation #2 Hour vs Positive Alcohol](output_graphs/ANALYSIS%20%2302_%20Cross-tabulation%20Analysis.png)

### Cross tabulation #3 - District vs Accident Type

![Cross tabulation #3 District vs Accident Type](output_graphs/ANALYSIS%20%2303_%20Cross-tabulation%20Analysis.png)

### Cross tabulation #4 - Person Type vs Age Group

![Cross tabulation #4 Person Type vs Age Group](output_graphs/ANALYSIS%20%2304_%20Cross-tabulation%20Analysis.png)

### Cross tabulation #5 - Sex vs Person Type

![Cross tabulation #5 Sex vs Person Type](output_graphs/ANALYSIS%20%2305_%20Cross-tabulation%20Analysis.png)

### Cross tabulation #6 - Age Group vs Nighttime

![Cross tabulation #6 Age Group vs Nighttime](output_graphs/ANALYSIS%20%2306_%20Cross-tabulation%20Analysis.png)


 ### BINARY VARIABLES DISTRIBUTION OVERVIEW

![BINARY VARIABLES DISTRIBUTION OVERVIEW](output_graphs/BINARY%20VARIABLES%20DISTRIBUTION%20OVERVIEW.png)

 ---

 ## 📊 General Analysis

*Overall variable distribution and categorical analysis*

### CATEGORICAL ANALYSIS #01  District

![CATEGORICAL ANALYSIS #01  District](output_graphs/CATEGORICAL%20ANALYSIS%20%2301_%20District.png)

### CATEGORICAL ANALYSIS #02  Accident Type

![CATEGORICAL ANALYSIS #02  Accident Type](output_graphs/CATEGORICAL%20ANALYSIS%20%2302_%20Accident%20Type.png)

### CATEGORICAL ANALYSIS #03  Weather Condition

![CATEGORICAL ANALYSIS #03  Weather Condition](output_graphs/CATEGORICAL%20ANALYSIS%20%2303_%20Weather%20Condition.png)

### CATEGORICAL ANALYSIS #04  Person Type

![CATEGORICAL ANALYSIS #04  Person Type](output_graphs/CATEGORICAL%20ANALYSIS%20%2304_%20Person%20Type.png)

### CATEGORICAL ANALYSIS #05  Age Group

![CATEGORICAL ANALYSIS #05  Age Group](output_graphs/CATEGORICAL%20ANALYSIS%20%2305_%20Age%20Group.png)

### CATEGORICAL ANALYSIS #06  Injury

![CATEGORICAL ANALYSIS #06  Injury](output_graphs/CATEGORICAL%20ANALYSIS%20%2306_%20Injury.png)

 
---

## 📅 Temporal Analysis

*Distribution by years, months, days, and hours*

### SERIES ANALYSIS #07  Hour

![SERIES ANALYSIS #07  Hour](output_graphs/SERIES%20ANALYSIS%20%2307_%20Hour.png)

### SERIES ANALYSIS #08  Day

![SERIES ANALYSIS #08  Day](output_graphs/SERIES%20ANALYSIS%20%2308_%20Day.png)

### SERIES ANALYSIS #09  Year

![SERIES ANALYSIS #09  Year](output_graphs/SERIES%20ANALYSIS%20%2309_%20Year.png)

### SERIES ANALYSIS #10  Month

![SERIES ANALYSIS #10  Month](output_graphs/SERIES%20ANALYSIS%20%2310_%20Month.png)

---

## 📈 Normalized Analysis

*Normalized rates and adjusted distributions*

### NORMALIZED SERIES ANALYSIS #01  Daily Accident Distribution
As only 8 months have 31 days, evidently less accidents will occur on the 31st, but that does not mean that the 31st is _safer_.
![NORMALIZED SERIES ANALYSIS #01  Daily Accident Distribution](output_graphs/NORMALIZED%20SERIES%20ANALYSIS%20%2301_%20Daily%20Accident%20Distribution.png)

### NORMALIZED WEEKEND ANALYSIS  Accident Rate Distribution
Same logic applies, pondering accidents over 2 days in the weekend and over 5 weekdays.
![NORMALIZED WEEKEND ANALYSIS  Accident Rate Distribution](output_graphs/NORMALIZED%20WEEKEND%20ANALYSIS_%20Accident%20Rate%20Distribution.png)

### NORMALIZED HOLIDAY ANALYSIS  Accident Rate Distribution
As there are few holidays than regular days, we ponder the occurence of each kind of day to calculate the accident distribution.
![NORMALIZED HOLIDAY ANALYSIS  Accident Rate Distribution](output_graphs/NORMALIZED%20HOLIDAY%20ANALYSIS_%20Accident%20Rate%20Distribution.png)

---

## 🏘️ District Analysis

*Demographic and population analysis by district*
Based on Quality of Life and Public Services Satisfaction of Madrid City: Informe de Resultados, Ayuntamiento de Madrid (2024).


### DISTRICT ANALYSIS #02A  Population vs Estimated Cyclists

![DISTRICT ANALYSIS #02A  Population vs Estimated Cyclists](output_graphs/DISTRICT%20ANALYSIS%20%2302A_%20Population%20vs%20Estimated%20Cyclists.png)

### DISTRICT ANALYSIS #04A  Accidents per Cyclist by District and Age

![DISTRICT ANALYSIS #04A  Accidents per Cyclist by District and Age](output_graphs/DISTRICT%20ANALYSIS%20%2304A_%20Accidents%20per%20Cyclist%20by%20District%20and%20Age.png)

---

## 👥 Demographic Analysis

*Analysis by age, sex, and reported usage*


### By age group over reported usage
Based in usage survey from 2024.
![By Age group over reported usage](output_graphs/Analysis%20By%20Age%20Group%20over%20reported%20usage%20(2024%20based).png)

### By sex and Age group over reported usage
Based in usage survey from 2024.
![By sex and Age group over reported usage](output_graphs/By%20sex%20and%20age%20group%20over%20reported%20usage%20(2024%20based).png)


---

## 📊 Project Summary

**Total generated charts:** 41

This analysis includes:
- Statistical association analysis
- Temporal and geographic distribution
- Demographic and district analysis
- Heat maps and interactive visualizations
- Population-adjusted normalized rates

*Last update: Automatically generated*


**Resources:**

Anthropic, 2025. Claude Sonnet 4 [AI model]. Anthropic. Release May 2025. Available at: https://claude.ai

Ayuntamiento de Madrid (2025) Accidentes de tráfico con implicación de bicicletas. [Online]. 
Availabe at: https://datos.madrid.es/portal/site/egob/menuitem.c05c1f754a33a9fbe4b2e4b284f1a5a0/?vgnextoid=20f4a87ebb65b510VgnVCM1000001d4a900aRCRD (Accessed: 16 August 2025)

Ayuntamiento de Madrid (2025) Distritos en cifras. [Online]. Available at: https://www.madrid.es/portales/munimadrid/es/Inicio/El-Ayuntamiento/Estadistica/Distritos-en-cifras/Distritos-en-cifras-Informacion-de-Barrios-/?vgnextoid=0e9bcc2419cdd410VgnVCM2000000c205a0aRCRD&vgnextchannel=27002d05cb71b310VgnVCM1000000b205a0aRCRD
 (Accessed: 22 August 2025).

Ayuntamiento de Madrid (2025) Festivos regionales y locales — año en curso [Online]. Available at: https://datos.comunidad.madrid/dataset/festivos_regionales_locales
 (Accessed: 24 August 2025). 

Ayuntamiento de Madrid (2025) Festivos regionales y locales — histórico [Online]. Available at: https://datos.comunidad.madrid/dataset/festivos_regionales_locales_historico
 (Accessed: 24 August 2025).

Ayuntamiento de Madrid (2024) Informe de Resultados. Área de Acción: Movilidad y Transporte - Encuesta de Calidad de Vida y Satisfacción con los Servicios Públicos de la Ciudad de Madrid 2024 - Nivel Distrito. [Online]. Available at: https://www.madrid.es/UnidadesDescentralizadas/Calidad/Observatorio_Ciudad/06_S_Percepcion/EncuestasCalidad/EncuestaMadrides/ficheros/2024/2_distritos/Movilidad_y_Transporte.pdf (Accessed: 23 de agosto de 2025).


OpenAI, 2025. ChatGPT [AI model]. OpenAI. Release 2025. Available at: https://chat.openai.com

U.S. Naval Observatory, Astronomical Applications Dept. (2025) Table of Sunrise/Sunset, Moonrise/Moonset, or Twilight Times for an Entire Year. [Online]. U.S. Naval Observatory. Available at: https://aa.usno.navy.mil/data/RS_OneYear
 (Accessed: 24 August 2025).

