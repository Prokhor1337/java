# Лабораторна робота № 8 — Приймальне тестування модуля підрядника (Варіант 0)

## Встановлення бібліотеки підрядника у локальний Maven-репозиторій
```powershell
mvn install:install-file -Dfile=v0-vendor.jar -DgroupId=ua.vendor -DartifactId=vendor -Dversion=1.0 -Dpackaging=jar
```

## Запуск тестів для кожної збірки
```powershell
mvn test -Dbuild=1
mvn test -Dbuild=2
mvn test -Dbuild=3
mvn test -Dbuild=4
mvn test -Dbuild=5
mvn test -Dbuild=6
```

## Результат приймального тестування
- **Збірка 4** — прийнята (пройшли всі 15 тестів).
- **Збірки 1, 2, 3, 5, 6** — відхилені через виявлені дефекти специфікації.
