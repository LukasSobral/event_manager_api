🎟️ Event Manager API

API completa para gerenciamento de eventos, participantes e inscrições.

🔥 Tecnologias

Django 5

Django REST Framework (DRF)

JWT Authentication (SimpleJWT)

drf-spectacular (Swagger/Redoc)

Django Filter

SQLite/PostgreSQL

🚀 Funcionalidades
📌 Eventos

CRUD completo

Tema, data e nome

Filtros: theme, date__gte, date__lte

Busca textual

Ordenação (name, date)

👥 Participantes

CRUD completo

Filtros: full_name, email, preferences

Busca textual

Ordenação

🔗 Inscrições

Many-to-Many entre eventos e participantes

Endpoint dedicado:

GET /api/events/<id>/participants/

🔐 Autenticação via JWT

POST /api/users/login/

POST /api/users/token/refresh/

GET /api/users/me/ ← informações do usuário logado

📊 Relatórios

CSV:

/api/reports/events/

/api/reports/participants/

Estatísticas:

/api/reports/summary/

🧩 Estrutura do Projeto
event_manager_web/
│
├── event_manager/     # Configuração global do projeto
├── core/              # Eventos, Participantes, Relatórios
├── users/             # Autenticação e User Customizado
└── requirements.txt

✨ Documentação (Swagger)

Acesse:

http://localhost:8000/api/docs/


Redoc:

http://localhost:8000/api/redoc/

🔄 Instalar e rodar
git clone https://github.com/<seu-usuario>/event-manager-api.git
cd event-manager-api
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

🔐 Roles e Permissões
Papel	Permissões
user	Apenas leitura (GET)
admin	CRUD completo
📜 License

MIT License.