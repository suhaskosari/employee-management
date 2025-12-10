CREATE TABLE IF NOT EXISTS employees (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  department TEXT,
  salary NUMERIC
);
INSERT INTO employees (name,email,department,salary) VALUES
  ('Alice Smith','alice@example.com','Engineering',70000),
  ('Bob Jones','bob@example.com','HR',50000),
  ('Carol Lee','carol@example.com','Finance',65000);
