from fastapi import FastAPI
from sqladmin import Admin, ModelView
from sqladmin.authentication import AuthenticationBackend

from app.models.venue import Venue
from app.models.user import User
from app.models.base import sync_engine  # <--- правильный импорт!
from app.config import ADMIN_USERNAME, ADMIN_PASSWORD


# === Создание FastAPI-приложения ===
app = FastAPI(title="Куда сегодня — Админка")


# === Авторизация (встроенная в SQLAdmin) ===
class MyBackend(AuthenticationBackend):
    async def login(self, request):
        form = await request.form()
        username = form.get("username")
        password = form.get("password")
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            request.session.update({"token": "ok"})
            return True
        return False

    async def logout(self, request):
        request.session.clear()
        return True

    async def authenticate(self, request):
        return request.session.get("token") == "ok"


auth_backend = MyBackend(secret_key="supersecretkey")


# === Инициализация SQLAdmin ===
admin = Admin(
    app=app,
    engine=sync_engine,  # <--- используем синхронный движок
    title="Куда сегодня? — Админка",
    authentication_backend=auth_backend,
)


# === Views для моделей ===
class VenueAdmin(ModelView, model=Venue):
    column_list = [Venue.id, Venue.name, Venue.avg_check, Venue.location, Venue.rating]
    column_searchable_list = [Venue.name, Venue.location]
    form_columns = [
        Venue.name, Venue.type, Venue.cuisine, Venue.avg_check,
        Venue.atmosphere, Venue.location, Venue.address,
        Venue.photo_url, Venue.map_url, Venue.tags
    ]


class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.created_at]
    column_searchable_list = [User.id]


# === Регистрация моделей в админке ===
admin.add_view(VenueAdmin)
admin.add_view(UserAdmin)


# === Точка входа ===
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("admin.app:app", host="0.0.0.0", port=5000, reload=True)
