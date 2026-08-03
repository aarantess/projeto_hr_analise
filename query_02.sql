-- =====================================================================
-- Query 2 — Distribuição dos Funcionários por Localidade
-- Objetivo: relacionar cada funcionário ao seu departamento e, a partir
-- dele, ao local, país e região onde trabalha.
-- Tabelas: EMPLOYEES (base) + DEPARTMENTS + LOCATIONS + COUNTRIES + REGIONS
-- =====================================================================

SELECT
    e.EMPLOYEE_ID,
    e.FIRST_NAME,
    e.LAST_NAME,
    d.DEPARTMENT_NAME,
    l.CITY,
    l.STATE_PROVINCE,
    c.COUNTRY_NAME,
    r.REGION_NAME
FROM
    HR.EMPLOYEES e
LEFT JOIN
    HR.DEPARTMENTS d ON e.DEPARTMENT_ID = d.DEPARTMENT_ID
LEFT JOIN
    HR.LOCATIONS l ON d.LOCATION_ID = l.LOCATION_ID
LEFT JOIN
    HR.COUNTRIES c ON l.COUNTRY_ID = c.COUNTRY_ID
LEFT JOIN
    HR.REGIONS r ON c.REGION_ID = r.REGION_ID
WHERE
    d.DEPARTMENT_ID IS NOT NULL
ORDER BY
    r.REGION_NAME ASC,
    c.COUNTRY_NAME ASC,
    l.CITY ASC;

-- Filtro aplicado: WHERE d.DEPARTMENT_ID IS NOT NULL
-- (remove funcionários sem departamento vinculado, que não têm localidade
-- associada e atrapalhariam a análise geográfica)