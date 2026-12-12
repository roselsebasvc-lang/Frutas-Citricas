# Raiz Cítrica

Loja demonstrativa de frutas cítricas feita com Django. A página inicial mostra produtos cadastrados no admin, permite busca e filtro por categoria e funciona em telas pequenas.

## Rodar localmente

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
$env:DJANGO_DEBUG = "true"
py manage.py runserver
```

Abra `http://127.0.0.1:8000/` e cadastre os produtos em `http://127.0.0.1:8000/admin/`. Configure `DJANGO_SECRET_KEY` e `DJANGO_DEBUG=false` antes de publicar.

## GitHub

O projeto pode ser versionado com Git e enviado para um repositório GitHub vazio:

```powershell
git init
git add .
git commit -m "Cria loja Raiz Cítrica em Django"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/raiz-citrica.git
git push -u origin main
```

## Vercel

A Vercel detecta projetos Django automaticamente e publica os arquivos estáticos pelo CDN. O `vercel.json` aplica as migrações e coleta os estáticos no build. Importe o repositório na Vercel, defina uma `DJANGO_SECRET_KEY` própria e mantenha `DJANGO_DEBUG=false`. O SQLite cria os produtos demonstrativos para esta publicação; em Vercel ele não oferece persistência para alterações do admin. Para manter mudanças de catálogo em produção, conecte um banco gerenciado antes de aceitar cadastros reais.
