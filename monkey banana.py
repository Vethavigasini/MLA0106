def monkey_banana():
    monkey_pos = "door"
    box_pos = "window"
    banana_pos = "middle"
    has_banana = False

    print("Monkey is at", monkey_pos)
    print("Banana is at", banana_pos)
    print("Box is at", box_pos)

    print("\nMonkey moves to", box_pos)
    monkey_pos = box_pos

    print("Monkey pushes box to", banana_pos)
    box_pos = banana_pos
    monkey_pos = banana_pos

    print("Monkey climbs on the box")
    print("Monkey picks the banana 🍌")
    has_banana = True

    if has_banana:
        print("\nGoal achieved! Monkey got the banana 🎉")

monkey_banana()
