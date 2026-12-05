// Usage: UUCUT_KEY=sk_... node cut.mjs [request.json]   (Node 18+, no dependencies)
import { readFile } from "node:fs/promises"

const path = process.argv[2] ?? new URL("../requests/simple.json", import.meta.url)
const task = JSON.parse(await readFile(path, "utf8"))

const r = await fetch("https://uucut.cc/api/v1/cut?share=true", {
  method: "POST",
  headers: { Authorization: `Bearer ${process.env.UUCUT_KEY}`, "Content-Type": "application/json" },
  body: JSON.stringify(task),
})
const body = await r.json()
if (!r.ok) {
  console.error(r.status, body.error?.code, body.error?.message, body.error?.hint ?? "")
  process.exit(1)
}
console.log(body.summary)
console.log("Layouts:", body.share_url)
