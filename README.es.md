<p align="center"><img src="assets/demo.gif" alt="ARA 1458 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1458 logo" width="120"></p>

# ARA 1458 — Solar Flare Watch

**Clases de erupción A-B-C-M-X y sus efectos probables, decodificados localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1458/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1458 convierte un flujo máximo de rayos X blandos (W/m²) en su clase y magnitud de erupción en la escala GOES, explica la escala de décadas, señala efectos probables de radio/partículas según clase, duración y longitud de la fuente, y resume una lista de eventos vigilados.

- Interfaz de gráfico de explosiones con lectura de clase en vivo al mover el flujo
- Vigía de demostración ficticia y determinista con resumen del evento más fuerte
- Gráfico SVG de explosiones generado por el propio código
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1458](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1458 demo
./bin/ara1458 classify exemplo/flares.json
./bin/ara1458 grafico assets/grafico.svg
./bin/ara1458 serve   # http://127.0.0.1:14580
make check
```

## Demo determinista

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

## Entrada de ejemplo

[`exemplo/flares.json`](exemplo/flares.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1458","porta":14580}` |
| GET | `/api/demo` | demo determinista |
| POST | `/api/classify` | análisis principal: `{"flux":0.000023,"duration_min":42,"longitude":-35}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Explicador educativo con datos ficticios de demostración. **No** obtiene datos GOES en vivo y no reemplaza los servicios oficiales de clima espacial (NOAA SWPC, ESA) en decisiones operativas.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
