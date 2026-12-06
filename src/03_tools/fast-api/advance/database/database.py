"""
DATABASE (SQLModel) — plain-words notes

Connect to a database and run CRUD + joins with SQLModel.

Connection strings:
    SQLite   -> sqlite:///relative/path/to/database.db
    Postgres -> postgresql://[user[:password]@][host][:port][/dbname]

Quick contents: engine, tables, seed, select, filter, update, delete,
               joins, relationship loading
"""

from sqlmodel import Session, SQLModel, col, create_engine, or_, select

from .schema.hero import Hero, User  # noqa: I001

# sqlite_file_name = "database.db"
# sqlite_url = f"sqlite:///{sqlite_file_name}"

postgres_url = "postgresql://postgres:abdul@localhost:5432"

engine = create_engine(postgres_url, echo=True)

# ══════════════ 1. CREATE TABLES ══════════════

# ❌ drop_all is destructive — it deletes every table.
# SQLModel.metadata.drop_all(engine)

# 👉 create_all makes missing tables. It does NOT change existing ones.
SQLModel.metadata.create_all(engine)

# ══════════════ 2. SEED DATA ══════════════

# 👉 add() + commit(). refresh() re-reads server-generated values.


def create_db_and_tables():
    with Session(engine) as session:
        # 👉 Add users first (heroes need a user_id).
        user_1 = User(first_name="John", last_name="Doe", age=21)
        user_2 = User(first_name="Charlie", last_name="Jacob", age=25)
        user_3 = User(first_name="Abraham", last_name="Lincon", age=50)

        session.add(user_1)
        session.add(user_2)
        session.add(user_3)
        session.commit()

        # 👉 Now add heroes linked to users.
        hero_1 = Hero(name="Deadpond", secret_name="Dive Wilson", user_id=user_1.id)
        hero_2 = Hero(
            name="Spider-Boy", secret_name="Pedro Parqueador", user_id=user_1.id
        )
        hero_3 = Hero(
            name="Rusty-Man", secret_name="Tommy Sharp", age=48, user_id=user_1.id
        )
        hero_4 = Hero(
            name="Tarantula", secret_name="Natalia Roman-on", age=32, user_id=user_2.id
        )
        hero_5 = Hero(
            name="Black Lion", secret_name="Trevor Challa", age=35, user_id=user_1.id
        )
        hero_6 = Hero(
            name="Dr. Weird", secret_name="Steve Weird", age=36, user_id=user_3.id
        )
        hero_7 = Hero(
            name="Captain North America",
            secret_name="Esteban Rogelios",
            age=93,
        )

        session.add(hero_1)
        session.add(hero_2)
        session.add(hero_3)
        session.add(hero_4)
        session.add(hero_5)
        session.add(hero_6)
        session.add(hero_7)

        session.commit()

        session.refresh(hero_1)
        session.refresh(hero_2)
        session.refresh(hero_3)
        session.refresh(hero_4)
        session.refresh(hero_5)
        session.refresh(hero_6)
        session.refresh(hero_7)

        print("Hero 1 is created: ", hero_1)
        print("Hero 2 is created: ", hero_2)
        print("Hero 3 is created: ", hero_3)
        print("Hero 4 is created: ", hero_4)
        print("Hero 5 is created: ", hero_5)
        print("Hero 6 is created: ", hero_6)
        print("Hero 7 is created: ", hero_7)


# ══════════════ 3. SELECT ══════════════

# 👉 select(Model) builds the query. session.exec() runs it.
# 👉 .all() gives a list, .first() gives one row,
#    .one() fails unless exactly one row matches.
# 👉 offset() / limit() for pagination.
def select_heros():
    with Session(engine) as session:
        # result = session.exec(select(Hero.name, Hero.age))   # pick columns
        result = session.exec(select(Hero))

        print("Result is: ", result.all())

        for hero in result:
            print("Hero is: ", hero)


# ══════════════ 4. FILTER ══════════════

# 👉 Chained .where() calls are AND. Use or_() for OR.
# 👉 Comparisons: >=, <=, ==, !=, in_([...]), is_not(None).
# 👉 col() just helps the editor with type inference.
def filter_heros():
    with Session(engine) as session:
        result = session.exec(
            select(Hero)
            .where(col(Hero.name).in_(["Deadpond", "Rusty-Man", "Black Lion"]))
            .where(col(Hero.age).is_not(None))
            .where(or_(col(Hero.age) >= 35, col(Hero.age) <= 100))
        ).all()
        print("Filter Result is: ", [res.model_dump() for res in result])


# ══════════════ 5. UPDATE ══════════════

# 👉 Fetch → change the object → commit → refresh.
def update_date():
    with Session(engine) as session:
        hero = session.exec(select(Hero).where(Hero.name == "Spider-Boy")).one()
        print("Before Update: ", hero.model_dump(), end="\n\n")

        hero.age = 22

        # 👉 add() marks it as changed for the commit.
        session.add(hero)
        session.commit()

        # 👉 refresh() re-reads the row after commit.
        session.refresh(hero)

        print("After Updating: ", hero.model_dump())


# ══════════════ 6. DELETE ══════════════

# 👉 Fetch first, then delete() and commit().
def delete_data():
    with Session(engine) as session:
        hero = session.exec(select(Hero).where(Hero.name == "Spider-Boy")).one()
        print("Before Deleting it: ", hero.model_dump(), end="\n\n")

        session.delete(hero)
        session.commit()


# ══════════════ 7. JOIN WITHOUT RELATIONSHIP ══════════════

# 👉 select(Hero, User).join(User) returns (hero, user) pairs.
# 👉 Default join is inner: rows without a match are dropped.
#    A left join keeps them, filling the other side with null.
def connect_tables():
    with Session(engine) as session:
        heroes = session.exec(select(Hero, User).join(User)).all()
        print(
            "Heroes are: ",
            [
                {**(hero.model_dump(exclude={"user_id"})), "user": user.model_dump()}
                for hero, user in heroes
            ],
            end="\n\n",
        )


# ══════════════ 8. RELATIONSHIP LOADING ══════════════

# 👉 Relationship() fills related data lazily:
#    touching hero.user fires one extra query per row (the N + 1 problem).
#
# 🔵 Fixes:
#  1. selectinload → 2 queries: parents, then WHERE user_id IN (...)
#     session.exec(select(Hero).options(selectinload(Hero.user))).all()
#  2. joinedload → 1 query with LEFT OUTER JOIN (needs .unique().all())
#     session.exec(select(Hero).options(joinedload(Hero.user))).unique().all()
def auto_connect():
    with Session(engine) as session:
        hereos = session.exec(select(Hero))
        print(
            "Hero are: ",
            [
                {
                    **(hero.model_dump(include={"secret_name", "name", "age", "user"})),
                    "user": hero.user.model_dump() if hero.user else None,
                }
                for hero in hereos
            ],
        )


if __name__ == "__main__":
    # create_db_and_tables()
    # select_heros()
    # filter_heros()
    # update_date()
    # delete_data()
    # connect_tables()
    auto_connect()
