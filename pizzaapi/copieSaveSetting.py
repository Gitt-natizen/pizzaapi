# Application definition
INSTALLED_APPS = [
# ... (celles de Django, on ne touche pas)
"rest_framework",
"corsheaders",
"pizzas",
]
MIDDLEWARE = [
"django.middleware.security.SecurityMiddleware",
"corsheaders.middleware.CorsMiddleware", 
# <- ajouté ... (le reste ne change pas)
]
# tout en bas : autoriser le client servi par VS Code Live Server, (Go Live)
CORS_ALLOWED_ORIGINS = [
"http://127.0.0.1:5500",
"http://localhost:5500",
]
