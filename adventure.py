def choose(prompt, options):
    print(f"\n{prompt}")
    for number, option in enumerate(options, 1):
        print(f"  {number}. {option}")
    while True:
        answer = input("> ").strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return int(answer)
        print(f"Enter a number from 1 to {len(options)}.")


def play():
    print("THE MOONLIT KEEP")
    print("You arrive at an old keep just as the moon rises.")

    path = choose(
        "At the gate, you find a lantern and a narrow passage.",
        ["Take the lantern and enter the great hall.",
         "Slip through the narrow passage."]
    )

    if path == 1:
        print("\nThe hall is cold and silent. A staircase leads up.")
        next_step = choose(
            "A locked door stands beneath the stairs.",
            ["Climb toward a blue light.", "Try the locked door."]
        )
        if next_step == 1:
            print("\nAt the top, you find a window overlooking the sea.")
            action = choose(
                "A rope hangs from the window.",
                ["Climb down to freedom.", "Follow the blue light."]
            )
            if action == 1:
                ending("You reach the shore safely. You escaped the keep!")
            else:
                ending("The light is a ghostly flame. The door slams shut behind you.")
        else:
            print("\nThe door opens onto a room filled with sleeping bats.")
            action = choose(
                "They begin to stir.",
                ["Run for the gate.", "Stay perfectly still."]
            )
            if action == 1:
                ending("You race into the night and leave the keep behind.")
            else:
                ending("The bats wake all at once. The keep claims another guest.")
    else:
        print("\nThe passage leads to a garden tangled with silver vines.")
        action = choose(
            "A stone fountain whispers your name.",
            ["Drink from the fountain.", "Climb over the garden wall."]
        )
        if action == 1:
            ending("The water glows. You wake outside the keep at dawn.")
        else:
            ending("The vines pull you back into the garden. The gate disappears.")


def ending(message):
    print(f"\n{message}")
    print("THE END")


if __name__ == "__main__":
    play()
