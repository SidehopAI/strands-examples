# Strands Agents on Sidehop

Run [Strands Agents](https://strandsagents.com) on [Sidehop](https://sidehop.com) models. Sidehop has an OpenAI-compatible API, so the OpenAI model provider built into Strands works with it. You only change the base URL and the API key.

Create an API key in your Sidehop account and set it in your shell:

```bash
export SIDEHOP_API_KEY=your-key-here
```

## Python

[`agent.py`](agent.py) runs an agent that calls a tool.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python agent.py
```

Strands may log that `reasoningContent` is not supported in multi-turn conversations. The agent still works: Strands leaves the model's earlier reasoning out of the next request.

## TypeScript

[`agent.mts`](agent.mts) runs a basic agent.

```bash
npm install
npm start
```

## Models

| Use | Model IDs |
| --- | --- |
| Agents and tool calling | `glm-5.3`, `kimi-k3` |
| Cheap, fast chat | `minimax-m3.1-flash`, `gpt-oss-20b` |
| Uncensored | `deepseek-v4.1-flash-uncensored`, `glm-5.3-flash-uncensored` |

The [models page](https://sidehop.com/docs/models/) shows which models support tools. Use one that does when your agent has tools.

## License

[MIT](LICENSE)
