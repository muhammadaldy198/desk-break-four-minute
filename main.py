import os

TEXT = """7-Day Desk-Break Plan: 4:00/day, no equipment. Stable chair, feet flat, sit tall. Mild tension only; never bounce/pull/force. Stop for pain, dizziness, numbness, tingling.
Daily spine 2:00: eyes 20ft 20s + 10 blinks; chin glide back 6x3s; blade squeeze 6x3s; breathe in4/out6 x5, jaw loose. Focus 2:00:
Mon 10:30 Neck: ear to shoulder 25s/side, no hand pull; head turn 20s/side; shrug-drop x8.
Tue 14:30 Chest: shoulder rolls back x10; arms wide, thumbs back 25s x2; arm across chest 20s/side.
Wed 13:30 Back: seated twist, hips forward, 25s/side; round/arch back x8; overhead reach 30s.
Thu 16:00 Wrists: palm up, ease fingers down 20s/hand; palm down, same 20s/hand; finger spreads x10; shake 20s.
Fri 11:00 Legs: stand, hold desk lightly, march 50s; calf raises x12; ankle circles x8/side.
Sat 10:00 Hips: side bend 20s/side; ankle on knee, sit tall, lean slightly 25s/side; sit-to-stand x6.
Sun 17:00 Reset: ear to shoulder 15s/side; arms wide, thumbs back 25s; twist 15s/side; march 35s."""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
