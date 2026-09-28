# Decisions

Newest first. Record what was decided, why, and what would change our minds.

## 2026-09-28 · Repository and tools
- Next.js + TypeScript + Tailwind, hosted on Vercel. No database (Supabase) for now: nothing needs one.
- Claude Code is the main interface. Knowledge lives as markdown in `knowledge/`.
- Ideas go into `inbox/` and are processed on request.
- Quizzes are explain-it-back. Whether Claude builds or guides is decided per task.

## 2026-09-28 · Leading hardware candidate (not final)
Raspberry Pi Pico W + OLED + rotary encoder + buttons, simulated in Wokwi first. Rejected for now: Raspberry Pi with touchscreen (too little electronics). Depends on exam board rules. See `../research/hardware-options.md`.
