## Hit-Counter  
Счётчик посещений на Flask + Redis, работающий в Docker.

## Суть работы приложения  
- При каждом посещении страницы счётчик увеличивается на 1.
- Данные сохраняются между перезапусками приложения, благодаря volumes.

## Запуск  
1. Склонируйте репозиторий:

   git clone git@github.com:ZhadikMe/Hit-Counter.git

   cd Hit-Counter


2. Запустите через Docker Compose:

   docker-compose up -d


3. Откройте в браузере:

   http://localhost:5000

---

## Hit-Counter  
Flask + Redis visit counter running in Docker.

## How it works  
- The counter increments by 1 on each page visit
- Data persists between app restarts using Docker volumes

 
1. Clone the repository:

   git clone git@github.com:ZhadikMe/Hit-Counter.git

   cd Hit-Counter


2. Run with Docker Compose:

   docker-compose up -d


3. Open in your browser:

   http://localhost:5000
