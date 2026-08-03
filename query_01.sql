-- =====================================================================
-- Query 1 — Comparação de Salários por Departamento e Cargo
-- Objetivo: relacionar cada funcionário ao seu departamento e cargo,
-- permitindo comparar salários entre departamentos e cargos.
-- Tabelas: EMPLOYEES (base) + DEPARTMENTS + JOBS (LEFT JOIN)
-- =====================================================================

SELECT
    e.EMPLOYEE_ID,
    e.FIRST_NAME,
    e.LAST_NAME,
    e.SALARY,
    d.DEPARTMENT_NAME,
    j.JOB_TITLE,
    j.MIN_SALARY,
    j.MAX_SALARY
FROM
    HR.EMPLOYEES e
LEFT JOIN
    HR.DEPARTMENTS d ON e.DEPARTMENT_ID = d.DEPARTMENT_ID
LEFT JOIN
    HR.JOBS j ON e.JOB_ID = j.JOB_ID
WHERE
    e.SALARY > 3000
ORDER BY
    d.DEPARTMENT_NAME ASC,
    e.SALARY DESC;

-- Filtro aplicado: WHERE e.SALARY > 3000
-- (exclui salários muito baixos que poderiam distorcer a análise inicial;