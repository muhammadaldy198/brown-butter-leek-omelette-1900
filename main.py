from pathlib import Path
# Deterministic entry: one pan, exact amounts, timed heat cues.

TEXT = """Brown-Butter Leek & Gruyere Omelette (1 serving)
3 eggs (150g), 1/4 tsp salt, 1/8 tsp pepper, 1 tsp water; 15g butter, 40g leek sliced 2mm, 25g Gruyere, 1 tsp chives, 1/2 tsp lemon zest.
1. Whisk eggs/salt/pepper/water 20 sec, no white streaks.
2. 20cm nonstick, medium 1 min. Melt 5g butter, cook leek 2 min sweet and soft, not brown; remove.
3. Medium-high 30 sec; add 10g butter, swirl 45-60 sec to amber flecks, nutty smell.
4. Pour eggs (soft sizzle); stir small circles, shake pan 15 sec: creamy curds, glossy top.
5. Low heat; add leek/Gruyere/zest, cover 30 sec till melted, centre trembles.
6. Off heat 20 sec; fold in thirds onto warm plate seam-down, rest 1 min, chives. Golden, custardy.
Variations: A) 30g goat cheese + 40g spinach wilted 30 sec + 1 tsp honey. B) 35g smoked salmon + 1 tbsp creme fraiche + 1 tsp dill (add step 5).
Tips: 1 room-temp eggs + water steam = fluffy. 2 stop glossy; carryover finishes. 3 low heat after curds = never rubbery.
"""

def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="ascii", newline="\n")

if __name__ == "__main__":
    main()
