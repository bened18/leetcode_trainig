/*
🧩 BLOQUE B – Ejercicios SQL (pensando en migraciones)

Supón este esquema:

TABLE customers (
  id            INT PRIMARY KEY,
  email         VARCHAR(255),
  country       VARCHAR(50),
  created_at    TIMESTAMP
);

TABLE customers_migrated (
  id            INT PRIMARY KEY,
  email         VARCHAR(255),
  country       VARCHAR(50),
  created_at    TIMESTAMP
);

TABLE orders (
  id            INT PRIMARY KEY,
  customer_id   INT,
  amount        NUMERIC(10,2),
  status        VARCHAR(50),
  created_at    TIMESTAMP
);
*/


/*
🧪 Ejercicio B1 – Registros no migrados

Escribe un query SQL que liste los customers que no fueron migrados a customers_migrated (por id).
*/

Select c.id 
From customers AS c
LEFT JOIN customers_migrated AS cm
  ON c.id = cm.id
WHERE cm.id IS NULL

SELECT c.id
FROM customers AS c
WHERE NOT EXISTS (
  SELECT 1
  FROM customers_migrated AS cm
  WHERE cm.id = c.id
);

SELECT id
FROM customers
WHERE id NOT IN (SELECT id FROM customers_migrated);
/*
🧪 Ejercicio B2 – Detección de duplicados por email

Encuentra los emails duplicados en customers (más de un id con el mismo email) y cuántas veces se repite cada uno.
*/

SELECT email, Count(*)
FROM customers
GROUP BY email
HAVING Count(*) > 1



/*
🧪 Ejercicio B3 – Total de ventas por país (solo migrados)

Calcula el total de amount de orders por country, pero solo para los customers que ya están en customers_migrated.
*/

