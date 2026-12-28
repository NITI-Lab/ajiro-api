# ajiro-api plugin

A skill that has Claude test the HTTP API endpoints it writes, using the [ajiro-api](https://github.com/NITI-Lab/ajiro-api) command-line tool (MIT, source in that repository).

## Setup

The plugin contains only the skill. It needs the `ajiro-api` CLI, which you install yourself: see [Install](https://github.com/NITI-Lab/ajiro-api#install). NITI publishes both the plugin and the CLI. The skill does not install or download anything, and stops if the CLI is missing.

## What it runs

- `ajiro-api` commands in your project: `init`, `scan`, `test`, `validate`, and on request `mock`, `docs`, `openapi` and `import`.
- Your project's own dev server, when a test needs it and it is not running.

## What it changes

- It writes `ajiro-api.yaml` and the files under `api/` in your project, and fixes your code or tests when a test fails.
- It deletes the YAML of a removed route only after you confirm, and commits only when you ask.

## What it sends

- Test requests go to the base URL in your `ajiro-api.yaml`, a `localhost` address unless you change it. The skill asks before testing a server on another machine.
- Values you reference as `{{ env.NAME }}` come from your `.env` file or environment and go only into those requests. Output masks passwords, tokens and authorization headers.
- API definitions and test results are not sent to NITI or anyone else.
- When you run the CLI yourself in a terminal, it asks the npm registry for the latest version at most once a day. The request carries nothing about you or your project, and `AJIRO_API_NO_UPDATE_CHECK=1` turns it off.
- Usage statistics are off by default. If you turn them on, the CLI counts command names, and sends the counts only to an address you set.

## Maintenance

Do not edit the files here by hand. The skill and the listing icon are copies of the ones at the repository root, and CI fails if they drift.
