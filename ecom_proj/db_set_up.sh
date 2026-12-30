#!/usr/bin/env bash
#
# db_set_up.sh - makes sure PostgreSQL is running and that the `ecom_db` database exists.
#
# Run it from the ecom_proj directory:
#     bash db_set_up.sh
#
# It uses the same connection defaults as ecom_proj/settings.py (no HOST, USER or PASSWORD),
# so it connects to the local server on port 5432 as your operating system user.

DB_NAME="ecom_db"
DB_PORT="5432"

if [ -t 1 ]; then
    BOLD=$'\033[1m'; RED=$'\033[31m'; GREEN=$'\033[32m'; YELLOW=$'\033[33m'; RESET=$'\033[0m'
else
    BOLD=""; RED=""; GREEN=""; YELLOW=""; RESET=""
fi

step() { printf '\n%s==> Step %s: %s%s\n' "$BOLD" "$1" "$2" "$RESET"; }
ok()   { printf '%s[ OK ]%s %s\n' "$GREEN" "$RESET" "$1"; }
info() { printf '%s[INFO]%s %s\n' "$YELLOW" "$RESET" "$1"; }
fail() { printf '%s[FAIL]%s %s\n' "$RED" "$RESET" "$1"; }

# ---------------------------------------------------------------------------
# Step 0: the PostgreSQL client tools must be installed
# ---------------------------------------------------------------------------
step 0 "Checking that the PostgreSQL command line tools are installed"
missing=""
for tool in pg_isready psql createdb; do
    command -v "$tool" >/dev/null 2>&1 || missing="$missing $tool"
done
if [ -n "$missing" ]; then
    fail "Could not find:$missing"
    cat <<'EOF'

How to fix it:

  macOS (Homebrew):
    brew install postgresql@16
    brew link --force postgresql@16     # puts the tools on your PATH
    # if the tools are still not found, open a new terminal window

  WSL (Ubuntu/Debian):
    sudo apt update
    sudo apt install postgresql postgresql-contrib
EOF
    exit 1
fi
ok "pg_isready, psql and createdb are available"

# ---------------------------------------------------------------------------
# Step 1: PostgreSQL is active and accepting requests on port 5432
# ---------------------------------------------------------------------------
step 1 "Checking that PostgreSQL is active and accepting requests on port $DB_PORT"
if pg_isready -p "$DB_PORT" >/dev/null 2>&1; then
    ok "PostgreSQL is accepting connections on port $DB_PORT"
else
    fail "PostgreSQL is not accepting connections on port $DB_PORT"
    printf '       pg_isready says: %s\n' "$(pg_isready -p "$DB_PORT" 2>&1)"
    cat <<'EOF'

How to check and fix it:

  macOS (Homebrew):
    brew services list                          # is a postgresql service listed as "started"?
    brew services start postgresql@16           # start it (use your installed version)
    brew services restart postgresql@16         # restart it if it says "error"
    # If you do not know the version:  brew list | grep postgresql
    # Still failing? Read the log:     tail -n 50 /opt/homebrew/var/log/postgresql@16.log

  WSL (Ubuntu/Debian):
    sudo service postgresql status              # is it running?
    sudo service postgresql start               # start it
    sudo service postgresql restart             # restart it
    # WSL does not start services on its own, so you may need to do this every time you
    # open a new WSL session.
    # Still failing? Read the log:  sudo tail -n 50 /var/log/postgresql/postgresql-*-main.log

  Both:
    Another program may be using port 5432, or PostgreSQL may be set up on another port.
    Check with:  pg_lsclusters   (WSL)   or   lsof -i :5432   (macOS)

Run this script again once PostgreSQL is running.
EOF
    exit 1
fi

# ---------------------------------------------------------------------------
# Step 2: does the database exist?
# ---------------------------------------------------------------------------
step 2 "Checking whether the database '$DB_NAME' exists"
exists=$(psql -p "$DB_PORT" -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname = '$DB_NAME'" 2>&1)
status=$?
if [ $status -ne 0 ]; then
    fail "Could not ask PostgreSQL about its databases"
    printf '       psql says: %s\n' "$exists"
    cat <<EOF

How to check and fix it:

  The role (user) named "$(whoami)" may not exist in PostgreSQL, or it may not be allowed to log in.

  macOS (Homebrew):
    Homebrew creates a role named after your macOS user automatically. Check with:
      psql -d postgres -c '\\du'

  WSL (Ubuntu/Debian):
    Create a superuser role for your WSL user, then run this script again:
      sudo -u postgres createuser --superuser "$(whoami)"

  Both:
    Test the connection yourself:  psql -p $DB_PORT -d postgres
EOF
    exit 1
fi

if [ "$exists" = "1" ]; then
    ok "The database '$DB_NAME' already exists"
    # ------------------------------------------------------------------
    # Step 3: nothing to do
    # ------------------------------------------------------------------
    step 3 "Creating the database '$DB_NAME'"
    info "Skipped, it already exists"
else
    info "The database '$DB_NAME' does not exist yet"

    # ------------------------------------------------------------------
    # Step 3: create it
    # ------------------------------------------------------------------
    step 3 "Creating the database '$DB_NAME'"
    if output=$(createdb -p "$DB_PORT" "$DB_NAME" 2>&1); then
        ok "Created the database '$DB_NAME'"
    else
        fail "Could not create the database '$DB_NAME'"
        printf '       createdb says: %s\n' "$output"
        cat <<EOF

How to check and fix it:

  Your PostgreSQL role "$(whoami)" may not be allowed to create databases.

  macOS (Homebrew):
    psql -d postgres -c 'ALTER ROLE "$(whoami)" CREATEDB;'

  WSL (Ubuntu/Debian):
    sudo -u postgres psql -c 'ALTER ROLE "$(whoami)" CREATEDB;'

  Or create the database by hand and run this script again to confirm it:
    createdb -p $DB_PORT $DB_NAME
EOF
        exit 1
    fi
fi

printf '\n%sAll set!%s PostgreSQL is running and the database "%s" is ready.\n' "$GREEN$BOLD" "$RESET" "$DB_NAME"
printf 'Next: python manage.py makemigrations && python manage.py migrate\n'
