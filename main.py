"""Seven-day desk-break plan: writes the plan text to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
Stdlib only.
"""

import os

PLAN = """Seven-Day Desk-Break Plan: about 3 minutes a day, never more than 5, no equipment, all seated. Move gently, never force a stretch. Stop if anything hurts.

Mon 10:00 Neck: chin tucks x10 slow. Shoulder rolls x10 each way.
Tue 11:00 Eyes: look at the farthest wall 20 sec, x3. Slow blinks x10. Breathe in 4, out 6, x4.
Wed 14:00 Back: seated twist, feet flat, hold 15 sec each side, x2. Arms up, reach tall, hold 10 sec.
Thu 10:00 Hands: fist then spread fingers x10. Wrist circles x10 each way. Shake loose 10 sec.
Fri 15:00 Posture: sit tall, feet flat, shoulders down and back, hold 30 sec. Chin tucks x10. Breathe in 4, out 6, x4.
Sat 11:00 Legs: ankle circles x10 each way. Seated march x20. Toes up, heel down, hold 15 sec each leg.
Sun 16:00 Reset: slow neck turns x5 each side. Shoulder rolls x10. Look far away 20 sec, x2. Breathe in 4, out 6, x4."""

def main():
    text = PLAN.strip()
    n = len(text)
    if not 1 <= n <= 1000:
        raise SystemExit(f"gate fail: entry is {n} chars, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {n} chars, gate 1-1000 OK")

if __name__ == "__main__":
    main()
