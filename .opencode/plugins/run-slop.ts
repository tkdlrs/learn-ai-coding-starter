import { Plugin } from "@opencode/plugin";
import { spawn } from "node:child_process";

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description: "Run a Sloperator program file and return its stdout, stderr, and exit code",
        input: {
          type: "object",
          properties: {
            path: { type: "string", description: "Path to the .slop file to run" },
          },
          required: ["path"],
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: {
            stdout: { type: "string" },
            stderr: { type: "string" },
            exitCode: { type: "number" },
          },
          required: ["stdout", "stderr", "exitCode"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as { path: string };

          return await new Promise((resolve) => {
            const child = spawn("uv", ["run", "--no-active", "sloperator.py", path], {
              cwd: ctx.location.directory,
              stdio: ["ignore", "pipe", "pipe"],
            });

            let stdout = "";
            let stderr = "";

            child.stdout.setEncoding("utf8");
            child.stderr.setEncoding("utf8");
            child.stdout.on("data", (chunk: string) => {
              stdout += chunk;
            });
            child.stderr.on("data", (chunk: string) => {
              stderr += chunk;
            });
            child.on("error", (error) => {
              resolve({
                output: {
                  stdout,
                  stderr: stderr + error.message,
                  exitCode: 1,
                },
              });
            });
            child.on("close", (code) => {
              resolve({
                output: {
                  stdout,
                  stderr,
                  exitCode: code ?? 1,
                },
              });
            });
          });
        },
      });
    });
  },
});
