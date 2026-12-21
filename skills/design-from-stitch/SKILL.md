---
name: design-from-stitch
description: Pick a design from an existing site, create it in Stitch through MCP, and apply it to the project once the skeleton is ready.
---
# Design from Stitch

Precondition: the project skeleton is ready. The Stitch MCP is set up in Cursor (see `.cursor/mcp.json`).
1. Ask the user for 1-3 inspiration sites. Analyze: structure, hierarchy, colour, typography, spacing.
2. Create the design in Stitch through the MCP (the screens/pages needed).
3. Pull the result from the MCP into the project.
4. Turn it into design tokens + reusable components; don't paste raw code.
5. Adapt for RTL, AA accessibility, responsive. Don't copy protected assets.
6. Show the user screenshots for approval; visual tests (Playwright screenshots).
MCP not available = stop and report.
