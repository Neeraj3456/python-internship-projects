import random

def roll_dice():
    """Roll two dice and return results."""
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1, die2

def display_dice(die1, die2):
    """Display dice faces as ASCII art."""
    faces = {
        1: ["┌─────────┐", "│         │", "│    ●    │", "│         │", "└─────────┘"],
        2: ["┌─────────┐", "│  ●      │", "│         │", "│      ●  │", "└─────────┘"],
        3: ["┌─────────┐", "│  ●      │", "│    ●    │", "│      ●  │", "└─────────┘"],
        4: ["┌─────────┐", "│  ●   ●  │", "│         │", "│  ●   ●  │", "└─────────┘"],
        5: ["┌─────────┐", "│  ●   ●  │", "│    ●    │", "│  ●   ●  │", "└─────────┘"],
        6: ["┌─────────┐", "│  ●   ●  │", "│  ●   ●  │", "│  ●   ●  │", "└─────────┘"],
    }
    
    face1 = faces[die1]
    face2 = faces[die2]
    
    print("\n  Die 1       Die 2")
    for row1, row2 in zip(face1, face2):
        print(f"  {row1}   {row2}")

def dice_rolling_game():
    """Main dice rolling game function."""
    print("=" * 45)
    print("       🎲  DICE ROLLING GAME  🎲")
    print("=" * 45)
    print("  Roll the dice and try your luck!")
    print("=" * 45)
    
    total_rolls = 0
    
    while True:
        input("\n  Press ENTER to roll the dice...")
        
        die1, die2 = roll_dice()
        total_rolls += 1
        
        display_dice(die1, die2)
        
        total = die1 + die2
        print(f"\n  Die 1: {die1}  |  Die 2: {die2}  |  Total: {total}")
        
        if die1 == die2:
            print("  🎉 Doubles! Lucky roll!")
        if total == 7:
            print("  ✨ Lucky number 7!")
        if total == 12:
            print("  🏆 Boxcars! Maximum roll!")
        if total == 2:
            print("  😬 Snake eyes!")
        
        print(f"\n  Total rolls this session: {total_rolls}")
        print("-" * 45)
        
        again = input("\n  Roll again? (yes/no): ").strip().lower()
        
        if again in ('no', 'n', 'nope', 'quit', 'exit', 'q'):
            break
        elif again not in ('yes', 'y', 'yeah', 'yep', ''):
            print("  (Taking that as a yes!)")
    
    print("\n" + "=" * 45)
    print(f"  Thanks for playing! You rolled {total_rolls} time(s).")
    print("=" * 45)

if __name__ == "__main__":
    dice_rolling_game()
