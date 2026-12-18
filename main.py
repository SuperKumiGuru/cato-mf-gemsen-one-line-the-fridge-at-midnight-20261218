# Entry: midnight fridge = opened expecting answers, got expired condiments that judge you through the light.
import os

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I opened the fridge at midnight expecting an answer and got some expired condiments that judged me through the light.")
