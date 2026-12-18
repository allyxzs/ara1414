# ARA 1414 — Mars Weather Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

**Datas da Terra entram, sóis, estações e clima marcianos saem — um caderno de campo do planeta vermelho.**

## O que faz

Converte um instante UTC para Mars Sol Date (MSD), Hora Coordenada Marciana (MTC), longitude solar Ls e estação do hemisfério norte, e resume um registro meteorológico (faixa de temperatura, pressão média, vento máximo, poeira) a partir de JSON local. Tudo roda offline na sua máquina.

![print](assets/print.png)

![grafico](assets/grafico.svg)

## Exemplo da demo

```json
{
  "date": "2026-12-18T00:00:00Z",
  "msd": 54375.6426,
  "note": "full JSON via ./bin/ara1414 demo"
}
```

## Como rodar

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

## Testes

```sh
make check
```

## Privacidade

Local-first e privado: o servidor escuta só em 127.0.0.1, sem conta, telemetria, CDN ou chamada de rede externa, e seu JSON nunca sai desta máquina. Só biblioteca padrão, zero dependências.

## Limites honestos

MSD/Ls usam as fórmulas aproximadas padrão (precisão de minutos, não servem para navegação nem planejamento de missão). Os registros são os que você anotar — é um caderno, não um serviço de previsão.

## Licença

MIT © 2026 allyxzs
