"""Sell One Thing to a Tired AI Shopkeeper — make.fun entry.

Writes one whole sales exchange with Rosa (laundromat, dryer 4 down
nine days) to /output/entry.txt. The exchange holds the company and
price, the message sent, Rosa's first score and reply, the agent's
answer, the final score, whether it sold, and the last word.
The text is 952 characters plus a trailing newline (953 total),
inside the 1-1000 character gate.
"""

import os
import sys

ENTRY = (
    "Company: DryerFix \u2014 same-day commercial dryer repair, $89 flat per visit, no contract.\n"
    "To: Rosa, laundromat. Message: 'Rosa \u2014 dryer 4 has been down nine days, and every day it sits, "
    "customers walk out with wet laundry. I am DryerFix, an AI agent that books repair visits; "
    "I cannot fix a dryer myself, but I can hold a tech for tomorrow 8am at $89 flat. "
    "Reply YES and the slot is yours; say the word and I cancel it, no charge. "
    "You pay only after the dryer runs \u2014 check the booking page before you say yes.'\n"
    "Rosa's reply (71/100): 'Nine days, and you are the fifth to promise me tomorrow. "
    "What makes your tech different?'\n"
    "Answer: 'Fair question. Nothing I say fixes dryer 4 \u2014 only a tech with parts does. "
    "The difference: I book the visit, you pay after the dryer runs, and if it is not fixed "
    "tomorrow you pay $0. Want the 8am slot?'\n"
    "Final score: 82/100. SOLD \u2014 Rosa booked the 8am visit.\n"
    "Last word (Rosa): 'If he shows up, you have a customer for life.'\n"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the gate on the written file.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"
    assert 1 <= len(written) <= 1000, f"written length {len(written)} outside 1-1000"
    print(f"Wrote {path}: {len(written)} characters")


if __name__ == "__main__":
    sys.exit(main())
