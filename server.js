// DeployHub demo Node.js app. No dependencies, so it builds fast.
const http = require("http");

const send = (res, status, payload) => {
  res.writeHead(status, { "Content-Type": "application/json" });
  res.end(JSON.stringify(payload));
};

http.createServer((req, res) => {
  if (req.url === "/health") return send(res, 200, { status: "healthy", runtime: "node" });
  if (req.url === "/") {
    res.writeHead(200, { "Content-Type": "text/html" });
    return res.end("<!doctype html><title>DeployHub demo</title><h1>DeployHub demo Node.js app</h1>");
  }
  send(res, 404, { error: "not found" });
}).listen(8000, "0.0.0.0", () => console.log("DeployHub demo Node.js app listening on 8000"));
