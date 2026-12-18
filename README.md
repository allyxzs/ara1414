# ARA 1414 — Mars Weather Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**Earth dates in, Martian sols, seasons and weather out — a field notebook for the red planet.**

## What it does

Converts a UTC instant to Mars Sol Date (MSD), Martian Coordinated Time (MTC), solar longitude Ls and northern-hemisphere season, and summarises a weather log (temperature range, mean pressure, peak wind, dust notes) from local JSON. Everything runs offline on your machine.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Demo example

```json
{
  "date": "2026-12-18T00:00:00Z",
  "msd": 54375.6426,
  "note": "full JSON via ./bin/ara1414 demo"
}
```

## Run it

```sh
./bin/ara1414 demo
./bin/ara1414 notebook exemplo/registro.json
./bin/ara1414 grafico assets/grafico.svg
./bin/ara1414 serve   # http://127.0.0.1:14140
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1414","porta":14140}`
- `GET /api/demo` — deterministic offline demo
- `POST /api/notebook` — main calculation (JSON in, JSON out)

## Tests

```sh
make check
```

## Privacy

Local-first and private: the server binds only to 127.0.0.1, there is no account, telemetry, CDN or external network call, and your JSON never leaves this machine. Standard library only, zero dependencies.

## Honest limits

MSD/Ls use the standard approximate formulae (good to minutes, not for navigation or mission planning). Weather entries are whatever you log — this is a notebook, not a forecast service.

## License

MIT © 2026 allyxzs
