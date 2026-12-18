<p align="center"><img src="assets/demo.gif" alt="ARA 1458 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1458 logo" width="120"></p>

# ARA 1458 — Solar Flare Watch

**Classes de erupção A-B-C-M-X e seus efeitos prováveis, decodificados localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1458/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1458 transforma um fluxo de pico de raios X moles (W/m²) na classe e magnitude da erupção na escala GOES, explica a escala de décadas, aponta efeitos prováveis de rádio/partículas a partir de classe, duração e longitude da fonte, e resume uma lista de eventos vigiados.

- Interface de gráfico de explosões com leitura de classe ao vivo ao mover o fluxo
- Vigia de demonstração fictícia e determinística com resumo do evento mais forte
- Gráfico SVG de explosões gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1458](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1458 demo
./bin/ara1458 classify exemplo/flares.json
./bin/ara1458 grafico assets/grafico.svg
./bin/ara1458 serve   # http://127.0.0.1:14580
make check
```

## Demo determinística

```text
ARA 1458 — Solar Flare Watch (demo, 2026-12-18, fictional)
- B3.2   flux 3.20e-07 W/m2 · 18 min · lon -62 · risk low
- C4.8   flux 4.80e-06 W/m2 · 26 min · lon +18 · risk moderate
- M2.3   flux 2.30e-05 W/m2 · 42 min · lon -35 · risk higher
- C8.1   flux 8.10e-06 W/m2 · 31 min · lon +44 · risk moderate
- X1.4   flux 1.40e-04 W/m2 · 57 min · lon -12 · risk higher
- B6.5   flux 6.50e-07 W/m2 · 14 min · lon +71 · risk low
6 events · strongest X1.4 · M/X events 2
```

## Entrada de exemplo

[`exemplo/flares.json`](exemplo/flares.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1458","porta":14580}` |
| GET | `/api/demo` | demo determinística |
| POST | `/api/classify` | análise principal: `{"flux":0.000023,"duration_min":42,"longitude":-35}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Explicador educacional com dados fictícios de demonstração. **Não** busca dados GOES ao vivo e não substitui serviços oficiais de clima espacial (NOAA SWPC, ESA) em decisões operacionais.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
