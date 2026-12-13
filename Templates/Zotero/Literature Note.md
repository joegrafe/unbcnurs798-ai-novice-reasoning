---
tags:
  - literature-note
  - zotero
cssclass: literature-review
source: "[[{{citekey}}|{{creators[0].lastName or creators[0].name}}{% if creators.length == 2 %} & {{creators[1].lastName or creators[1].name}}{% elif creators.length > 2 %} et al.{% endif %}, {% if date %}{{date | format("YYYY")}}{% else %}n.d.{% endif %}]]"
year: "{{date | format("YYYY")}}"
authors: "{{authors}}"
citekey: "{{citekey}}"
doi: "{{DOI}}"
url: "{{url}}"
journal: "{{publicationTitle}}"
volume: "{{volume}}"
issue: "{{issue}}"
pages: "{{pages}}"
type: "{{itemType}}"
library: "{{libraryCatalog}}"
---
# {{title}}

{% for creator in creators %}{{creator.lastName}}, {{creator.firstName[0]}}.{% if not loop.last %}{% if loop.revindex == 2 %} & {% else %}, {% endif %}{% endif %}{% endfor %} ({{date | format("YYYY")}}). {{title}}. *{{publicationTitle}}*, *{{volume}}*{% if issue %}({{issue}}){% endif %}, {{pages}}.{% if DOI %} https://doi.org/{{DOI}}{% elif url %} {{url}}{% endif %}

**Links:** [Zotero]({{desktopURI}}) | Source note: [[{{citekey}}|{{creators[0].lastName or creators[0].name}}{% if creators.length == 2 %} & {{creators[1].lastName or creators[1].name}}{% elif creators.length > 2 %} et al.{% endif %}, {% if date %}{{date | format("YYYY")}}{% else %}n.d.{% endif %}]] | {% if DOI %}[DOI](https://doi.org/{{DOI}}){% elif url %}[URL]({{url}}){% endif %}

## Abstract

{{abstractNote}}

%% Everything between "begin notes" and "end notes" is yours and survives a re-import from Zotero. %%
{% persist "notes" %}{% if isFirstImport %}
## Research Question/Hypothesis/Argument/PICO



## Key Findings

- 

## Relevance to Project or Practice

- 

## Key Words and Themes

|     |     |     |     |     |
| --- | --- | --- | --- | --- |
|     |     |     |     |     |

---
# Critical Appraisal
## Design and Appraisal Tool

- Design: 
- Tool: [JBI](https://jbi.global/critical-appraisal-tools) / [MMAT](http://mixedmethodsappraisaltoolpublic.pbworks.com/) / other: 

## Methods

- 

## Strengths

- 

## Limitations

- 

## Appraisal

| Question | Response | Comment |
| -------- | -------- | ------- |
| 1        |          |         |
| 2        |          |         |
| 3        |          |         |
| 4        |          |         |
| 5        |          |         |
| 6        |          |         |
| 7        |          |         |
| 8        |          |         |
| 9        |          |         |
| 10       |          |         |
| 11       |          |         |

**Overall Quality:** Low / Medium / High

---
# Related Notes

- [[ ]]
- [[ ]]
{% endif %}{% endpersist %}
