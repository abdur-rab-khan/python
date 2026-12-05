# 🟡 "LIFESPAN": In the first API, we can provide a lifespan function that will run once the
#                application starts, and it will also run a piece of code once the application closes.
#                It is really important for calling a database, where we need to start the database once
#                the application runs, and we will use `yield`. The piece of code after the `yield` will
#                run once the application stops.
