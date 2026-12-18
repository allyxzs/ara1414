# ARA 1414 — Mars Weather Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**Entran fechas terrestres, salen soles, estaciones y clima marcianos: un cuaderno de campo del planeta rojo.**

## Qué hace

Convierte un instante UTC a Mars Sol Date (MSD), Hora Coordinada Marciana (MTC), longitud solar Ls y estación del hemisferio norte, y resume un registro meteorológico (rango de temperatura, presión media, viento máximo, polvo) desde JSON local. Todo funciona sin conexión en tu máquina.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Ejemplo de la demo

```json
{
  "date": "2026-12-18T00:00:00Z",
  "msd": 54375.6426,
  "note": "full JSON via ./bin/ara1414 demo"
}
```

## Cómo ejecutarlo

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

## Pruebas

```sh
make check
```

## Privacidad

Local-first y privado: el servidor escucha solo en 127.0.0.1, sin cuenta, telemetría, CDN ni llamadas de red externas, y tu JSON nunca sale de esta máquina. Solo biblioteca estándar, cero dependencias.

## Límites honestos

MSD/Ls usan las fórmulas aproximadas estándar (precisión de minutos, no sirven para navegación ni planificación de misiones). Los registros son los que anotes: es un cuaderno, no un servicio de pronóstico.

## Licencia

MIT © 2026 allyxzs
