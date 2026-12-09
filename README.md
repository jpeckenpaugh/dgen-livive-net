<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# dgen-livive-net

A reproducible Docker + GitHub Actions bake of pre-rendered Kokoro voice lines —
26 phrases × 54 voices in 8 languages, served as web-optimized Opus with a JSON
registry and a browser test bench.

[![CI](https://github.com/jpeckenpaugh/dgen-livive-net/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/dgen-livive-net/actions/workflows/ci.yml)
[![Pages](https://github.com/jpeckenpaugh/dgen-livive-net/actions/workflows/deploy.yml/badge.svg)](https://dg-pp.livive.net/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](#license)

**▶ [Try the voice test bench](https://dg-pp.livive.net/)** — filter 54 Kokoro
voices, A/B seed-based pitch and formant variants, and audition 1,404 pre-baked
clips.

<p align="center">
  <a href="https://dg-pp.livive.net/">
    <img src="docs/assets/demo.png" alt="dgen-livive-net voice test bench: voice filters, seed-based voice lab, NPC cast, and hook tester" width="100%">
  </a>
</p>
<p align="center"><sub>54 voices · 8 languages · 1,404 clips · <a href="https://dg-pp.livive.net/">Open live demo</a> · <a href="https://www.livive.net/p/dgen-livive-net/">Livive project page</a></sub></p>

## What it is

- **1,404 clips, one static pack.** 26 English phrases localized across 8
  languages and rendered through the full 54-voice Kokoro v1.0 roster.
- **Broadcast-ready, web-first encoding.** Clips are trimmed, faded, and
  peak-normalized to −1.5 dBFS, then encoded to Opus 32 kbps mono in WebM. The
  `.weba` extension makes GitHub Pages serve `audio/webm` instead of `video/webm`.
- **Incremental and reproducible.** A `clipKey` fingerprint (text, voice, speed,
  model, encoder, processing version) plus `.clip-cache.json` skip unchanged
  clips. `make reproducible` seeds a single-threaded rebuild with stable hashes.
- **Parallel CI bake, zero committed audio.** GitHub Actions prefetches voices,
  builds four shards, merges audio/registries/caches, validates the pack, and
  deploys it to GitHub Pages.
- **Auditable registry and test bench.** `registry.json` records build metadata,
  languages, voices, hooks, and per-clip path, bytes, duration, SHA-256, and
  phonemes. The validator checks counts, coverage, hashes, totals, and hooks.

## Quick start

```sh
# Build every phrase × voice into dist/ (Docker required)
make build

# Faster parallel bake, then validate and serve
make build-parallel WORKERS=4
make validate
make serve        # http://127.0.0.1:8080/

# Repo checks (same as CI)
uv sync --frozen
uv run pytest -v
```

The first image build and model prefetch need network access; later builds reuse
the host-mounted Hugging Face cache at `.cache/huggingface`.

## Documentation

| Doc | Contents |
| --- | --- |
| [Build & architecture guide](docs/guide.md) | coverage and encoding, Docker bake, command reference, data contracts, test UI, full voice roster, and language caveats |

## Project layout

```
inputs.json        phrases, translations, groups, and hooks
config/            voice roster, locales, and Opus/WebM encoder settings
scripts/           synthesis, parallel shards, merge, validation, local server
web/               test-bench template (registry injected at build time)
tests/             config, MIME, and validator unit checks
docs/              build guide, banner, and test-bench screenshot
docker/            alternate container build context
.github/workflows/ CI tests + four-shard Pages build and deploy
dist/              generated audio, registry, and page (ignored, not committed)
```

## License

Licensed under the MIT License — see [LICENSE](LICENSE).

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/dgen-livive-net)](https://getaiatlas.com/projects/jpeckenpaugh/dgen-livive-net)
