CREATE TABLE "users" (
    "id" INTEGER,
    "username" TEXT NOT NULL,
    "password" TEXT NOT NULL,
    "date" TEXT DEFAULT CURRENT_DATE,
    PRIMARY KEY("id")
);

CREATE TABLE "notes" (
    "id" INTEGER,
    "user_id" INTEGER NOT NULL,
    "head" TEXT NOT NULL,
    "note" TEXT NOT NULL,
    "date" TEXT DEFAULT CURRENT_DATE,
    PRIMARY KEY("id"),
    FOREIGN KEY("user_id") REFERENCES "users"("id")
);  