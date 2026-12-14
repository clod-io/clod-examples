import "dotenv/config";
import OpenAI from "openai";

const client = new OpenAI({ apiKey: process.env.CLOD_API_KEY, baseURL: "https://api.clod.io/v1" });

const stream = await client.chat.completions.create({
  model: process.env.CLOD_MODEL ?? "YOUR_MODEL_ID",
  messages: [{ role: "user", content: "Count from 1 to 5." }],
  stream: true,
});
for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
process.stdout.write("\n");
