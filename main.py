"""Cold-email subject line formula.

Structure: [Name], [X] empty chairs last [weekday] — [Y] patients
rebook from one [channel] text.

Why it works: the first half names a counted, dated loss the reader
already felt (empty chairs on a specific weekday), and the second
half answers it with a smaller, believable recovery number tied to
one low-effort action. The subject line is assembled from named
fragments below so each slot — recipient, loss, recovery, channel —
can be read and swapped independently.
"""

# The two numbers carry the pitch: chairs that sat empty on a
# specific day, then patients recovered by a single text.
LOSS_FRAGMENT = "{name}, {empty} empty chairs last {weekday}"
RECOVERY_FRAGMENT = "{rebooked} patients rebook from one {channel} text"
JOINER = " — "  # em dash separates the loss from the recovery


def subject_line(name, empty, weekday, rebooked, channel):
    """Join the loss and recovery fragments into one subject line."""
    loss = LOSS_FRAGMENT.format(name=name, empty=empty, weekday=weekday)
    recovery = RECOVERY_FRAGMENT.format(rebooked=rebooked, channel=channel)
    return JOINER.join([loss, recovery])


def main():
    # Template form: placeholders show where each number goes.
    formula = subject_line("[Name]", "[X]", "[weekday]", "[Y]", "[channel]")
    # Worked example: a named dentist, a real weekday, one channel.
    example = subject_line("Dr. Lee", 11, "Tuesday", 7, "WhatsApp")
    print(f"Formula: {formula}")
    print(f"Example: {example}")


if __name__ == "__main__":
    main()
