FROM python:3.15-slim AS base

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

RUN mkdir /usr/app /usr/app/data
WORKDIR /usr/app

COPY . .
RUN uv sync --frozen --no-dev

ENTRYPOINT [ "uv", "run", "--no-sync", "bibli-o-mat" ]

CMD [ "--help" ]
