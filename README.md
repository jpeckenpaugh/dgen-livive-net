[![Livive](docs/assets/livive-banner.png)](https://www.livive.net/)

# dgen-livive-net

Docker + GitHub Actions bake of pre-rendered Kokoro voice lines. Every phrase × voice → web-optimized Opus (`.weba`) + a JSON registry, published to GitHub Pages.

## Quickstart

```bash
# Build all voices and phrases into dist/
make build

# Or build in parallel shards
make build-parallel WORKERS=4

# Validate and serve locally
make validate
make serve
```

## Documentation

- [Full Build & Architecture Guide](docs/guide.md)

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/dgen-livive-net)](https://getaiatlas.com/projects/jpeckenpaugh/dgen-livive-net)
