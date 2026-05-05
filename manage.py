import click

from app import create_app, db
from app.models import Category, Product, User


app = create_app()

with app.app_context():
    db.create_all()

    if not Category.query.first():
        categories = [
            Category(name="Mini", slug="mini"),
            Category(name="Air", slug="air"),
            Category(name="Mavic", slug="mavic"),
            Category(name="FPV", slug="fpv"),
        ]

        db.session.add_all(categories)
        db.session.commit()

        products = [
            Product(
                name="UDI Mini One",
                brand="UDI",
                price=39990,
                short_description="Компактный дрон для путешествий и первых полётов.",
                description="UDI Mini One — лёгкий и удобный дрон для начинающих пилотов, прогулок и съёмки путешествий.",
                specifications="Вес: 249 г; Время полёта: до 31 мин; Камера: 4K; Дальность: до 8 км",
                image_filename="drone-placeholder.svg",
                stock=12,
                is_featured=True,
                category_id=categories[0].id,
            ),
            Product(
                name="UDI Air Vision",
                brand="UDI",
                price=74990,
                short_description="Универсальный дрон для качественной фото- и видеосъёмки.",
                description="UDI Air Vision подойдёт тем, кому нужен баланс между компактностью, качеством камеры и временем полёта.",
                specifications="Вес: 520 г; Время полёта: до 42 мин; Камера: 4K HDR; Дальность: до 12 км",
                image_filename="drone-placeholder.svg",
                stock=7,
                is_featured=True,
                category_id=categories[1].id,
            ),
            Product(
                name="UDI Mavic Pro X",
                brand="UDI",
                price=129990,
                short_description="Флагманская модель для продвинутой съёмки.",
                description="UDI Mavic Pro X — мощный дрон с продвинутой камерой, высокой стабильностью и большим запасом по дальности.",
                specifications="Вес: 890 г; Время полёта: до 46 мин; Камера: 5.1K; Датчики препятствий: круговой обзор",
                image_filename="drone-placeholder.svg",
                stock=5,
                is_featured=True,
                category_id=categories[2].id,
            ),
            Product(
                name="UDI FPV Racer",
                brand="UDI",
                price=59990,
                short_description="Динамичный FPV-дрон для скоростных полётов.",
                description="UDI FPV Racer создан для тех, кто любит скорость, манёвренность и эффект полного погружения в полёт.",
                specifications="Тип: FPV; Время полёта: до 20 мин; Камера: 1080p; Режимы: Normal / Sport / Manual",
                image_filename="drone-placeholder.svg",
                stock=9,
                is_featured=False,
                category_id=categories[3].id,
            ),
        ]

        db.session.add_all(products)
        db.session.commit()


@app.cli.command("init-db")
def init_db():
    """Создаёт таблицы базы данных."""
    db.create_all()
    print("Database tables created.")


@app.cli.command("seed-db")
def seed_db():
    """Добавляет стартовые категории и товары."""
    db.create_all()

    if Category.query.first():
        print("Database already contains seed data.")
        return

    categories = [
        Category(name="Mini", slug="mini"),
        Category(name="Air", slug="air"),
        Category(name="Mavic", slug="mavic"),
        Category(name="FPV", slug="fpv"),
    ]

    db.session.add_all(categories)
    db.session.commit()

    products = [
        Product(
            name="UDI Mini One",
            brand="UDI",
            price=39990,
            short_description="Компактный дрон для путешествий и первых полётов.",
            description="UDI Mini One — лёгкий и удобный дрон для начинающих пилотов, прогулок и съёмки путешествий.",
            specifications="Вес: 249 г; Время полёта: до 31 мин; Камера: 4K; Дальность: до 8 км",
            image_filename="drone-placeholder.svg",
            stock=12,
            is_featured=True,
            category_id=categories[0].id,
        ),
        Product(
            name="UDI Air Vision",
            brand="UDI",
            price=74990,
            short_description="Универсальный дрон для качественной фото- и видеосъёмки.",
            description="UDI Air Vision подойдёт тем, кому нужен баланс между компактностью, качеством камеры и временем полёта.",
            specifications="Вес: 520 г; Время полёта: до 42 мин; Камера: 4K HDR; Дальность: до 12 км",
            image_filename="drone-placeholder.svg",
            stock=7,
            is_featured=True,
            category_id=categories[1].id,
        ),
        Product(
            name="UDI Mavic Pro X",
            brand="UDI",
            price=129990,
            short_description="Флагманская модель для продвинутой съёмки.",
            description="UDI Mavic Pro X — мощный дрон с продвинутой камерой, высокой стабильностью и большим запасом по дальности.",
            specifications="Вес: 890 г; Время полёта: до 46 мин; Камера: 5.1K; Датчики препятствий: круговой обзор",
            image_filename="drone-placeholder.svg",
            stock=5,
            is_featured=True,
            category_id=categories[2].id,
        ),
        Product(
            name="UDI FPV Racer",
            brand="UDI",
            price=59990,
            short_description="Динамичный FPV-дрон для скоростных полётов.",
            description="UDI FPV Racer создан для тех, кто любит скорость, манёвренность и эффект полного погружения в полёт.",
            specifications="Тип: FPV; Время полёта: до 20 мин; Камера: 1080p; Режимы: Normal / Sport / Manual",
            image_filename="drone-placeholder.svg",
            stock=9,
            is_featured=False,
            category_id=categories[3].id,
        ),
    ]

    db.session.add_all(products)
    db.session.commit()
    print("Seed data added.")


@app.cli.command("make-admin")
@click.argument("email")
def make_admin(email):
    """Делает пользователя администратором по email."""
    user = User.query.filter_by(email=email.lower()).first()

    if not user:
        print("User not found.")
        return

    user.is_admin = True
    db.session.commit()

    print(f"User {user.email} is now admin.")


if __name__ == "__main__":
    app.run(debug=True)
