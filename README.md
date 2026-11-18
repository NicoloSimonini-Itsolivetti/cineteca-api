# Cineteca API

Servizio REST realizzato con Django e Django REST Framework per la gestione di un archivio di film e canali streaming.

### Endpoint esposti
- `/api/v1/movies/` - operazioni CRUD sui film (modifica ed eliminazione riservate al proprietario)
- `/api/v1/streaming-channels/` - elenco piattaforme streaming (scrittura riservata agli amministratori)
- `/api/v1/dj-rest-auth/login/` e `/api/v1/dj-rest-auth/logout/` - login e logout con token
- `/api/v1/dj-rest-auth/registration/` - creazione nuovo utente
- `/api/v1/schema/swagger-ui/` - interfaccia Swagger OpenAPI

Per eseguire il progetto in locale creare un ambiente virtuale Python, installare i pacchetti elencati in `requirements.txt`, lanciare `python manage.py migrate` e avviare con `python manage.py runserver`.
