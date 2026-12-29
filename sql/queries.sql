SELECT canal, COUNT(*) AS clientes, ROUND(AVG(plan_usd),1) AS arpu, ROUND(AVG(cac_usd),1) AS cac,
       ROUND(1.0*SUM(cancelado)/SUM(idx_baja-idx_alta),4) AS churn_mensual
FROM s GROUP BY canal;
