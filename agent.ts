import { Agent } from '@strands-agents/sdk'
import { OpenAIModel } from '@strands-agents/sdk/models/openai'

const model = new OpenAIModel({
  api: 'chat',
  apiKey: process.env.SIDEHOP_API_KEY,
  clientConfig: { baseURL: 'https://api.sidehop.com/v1' },
  modelId: 'glm-5.3',
})

const agent = new Agent({ model })
await agent.invoke('Explain what an API gateway does in two sentences.')
