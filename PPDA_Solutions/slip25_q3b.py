# Slip 25 - Question 3b: Remove all comments from a C file
import os
import re

infile, outfile = "input.c", "output.c"
if not os.path.exists(infile):
    with open(infile, "w") as f:
        f.write("""#include <stdio.h>
/* multi line
   comment */
int main() {
    // single line comment
    printf("http://not-a-comment /* keep */");  // trailing
    return 0;
}
""")

# match strings/chars first so that // inside them is not removed
pattern = re.compile(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|//[^\n]*|/\*.*?\*/''', re.DOTALL)

with open(infile) as f:
    code = f.read()
clean = pattern.sub(lambda m: m.group(1) or " ", code)
with open(outfile, "w") as f:
    f.write(clean)
print(clean)
