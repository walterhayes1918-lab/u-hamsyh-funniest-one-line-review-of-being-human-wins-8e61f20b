import os
line = "Great graphics, terrible battery: eight hours offline daily, leaks from the eyes, knees expire before the warranty. ★★☆☆☆"
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w") as f:
    f.write(line + "\n")
