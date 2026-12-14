// CLōD quickstart with the OpenAI Node SDK.
// Set CLOD_API_KEY, and CLOD_MODEL to an id from https://app.clod.io/models (free models are marked).
import "dotenv/config";
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.CLOD_API_KEY,
  baseURL: process.env.CLOD_BASE_URL ?? "https://api.clod.io/v1",
});

const resp = await client.chat.completions.create({
  model: process.env.CLOD_MODEL ?? "YOUR_MODEL_ID",
  messages: [{ role: "user", content: "In one sentence, what is an inference API?" }],
});
console.log(resp.choices[0].message.content);
