# app/data/seed.py
from sqlalchemy import select
from app.models.venue import Venue
from app.services.db import get_db

async def seed_venues():
    async for db in get_db():
        # Проверяем, есть ли уже заведения
        result = await db.execute(select(Venue).limit(1))
        if result.scalar_one_or_none():
            return  # Уже заполнено

        venues = [
            Venue(
                name="Bar City Lights",
                type="бар",
                cuisine="европейская",
                avg_check="2500 ₽",
                atmosphere="DJ, коктейли, панорамный вид",
                location="Москва-Сити",
                address="Пресненская наб., 12",
                rating=4.7,
                map_url="https://yandex.ru/maps/?text=Bar+City+Lights",
                tags=["вид", "коктейли", "ночь"]
            ),
            Venue(
                name="Strelka Bar",
                type="бар",
                cuisine="европейская",
                avg_check="2000–3000 ₽",
                atmosphere="вид на храм, диджеи",
                location="Берсеневская наб.",
                address="Берсеневская наб., 14",
                rating=4.6,
                map_url="https://yandex.ru/maps/?text=Strelka+Bar",
                tags=["вид", "летняя веранда"]
            ),
            Venue(
                name="Noor Bar",
                type="бар",
                cuisine="европейская",
                avg_check="2000 ₽",
                atmosphere="коктейли, живая музыка",
                location="Тверская",
                address="Тверская ул., 23",
                rating=4.8,
                map_url="https://yandex.ru/maps/?text=Noor+Bar",
                tags=["коктейли", "музыка"]
            ),
        ]
        db.add_all(venues)
        await db.commit()