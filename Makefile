up:
    docker compose up

build:
    docker compose up --build

test:
    docker compose -f docker-compose.test.yaml up --build -d --remove-orphans
    docker compose -f docker-compose.test.yaml exec -it test_app bash -c "pytest --maxfail=5 -v"
    docker compose -f docker-compose.test.yaml down