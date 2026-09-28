# Remifentanil Calculator

A physical, hand-built electronic device that calculates a remifentanil infusion rate and offset time from **simulated** patient details, and shows the result on a small display.

> **Education only.** Simulated patients only. Not for clinical use. The maths is a learning model and has not been clinically validated.

## What we are building

**Main output: the device.** A soldered circuit with buttons and a display. It takes age, sex, weight, height and vitals (all synthetic), works out a dose using the Minto pharmacokinetic model, and shows the rate, the expected concentration and how long it takes to wear off after the infusion stops.

**Side output: a web calculator.** A web version of the same maths, to be deployed on Vercel. It would also act as the reference the device is checked against. **Not started.** How to build it has not been decided yet, so the Next.js starter in this repository is a placeholder.

This is a learning project for a Pearson Level 3 National Extended Diploma (advanced electronics). The point is to understand everything that gets built, so the repository also tracks what has been learned and tested.

## Current status

- Research done on the dosing model, hardware options and how to assess and test the project.
- Leading hardware idea: Raspberry Pi Pico W with an OLED display, a rotary encoder and buttons, simulated in Wokwi before building. Not final, and it depends on which parts the course allows.
- No circuit, firmware or working web app yet.
- Open blockers are listed in [`knowledge/blockers.md`](knowledge/blockers.md).

## How this repository is organised

| Folder | What is in it |
|---|---|
| [`knowledge/`](knowledge/README.md) | Goals, scope, decisions, blockers, research, glossary and a tracker of what has been learned |
| [`inbox/`](inbox/README.md) | Drop-box for new ideas, sorted into `knowledge/` on request |
| [`docs/`](docs/) | Exported documents, including the [research pack PDF](docs/remifentanil-device-research.pdf) |
| `src/`, `public/` | Placeholder Next.js starter for the future web app |

## Working with Claude Code

Claude Code is the main way of working in this repository. It reads [`CLAUDE.md`](CLAUDE.md) and `knowledge/` to pick up where things were left. Useful things to say:

- **"Process the inbox"** sorts new ideas into the knowledge base.
- **"Quiz me"** asks open questions about what has been built, to check it is understood.

## Running the web starter

Only needed if you want to see the placeholder page.

```bash
npm install
npm run dev
```

Then open http://localhost:3000.
