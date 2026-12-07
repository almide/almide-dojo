Make an empty name fall back to `world`: `target("")` returns `"world"`, and any other name is returned unchanged.
When the program is run with an empty name it also prints the line `warning: empty name` to standard error, before the greeting.

Preserve: the greeting line on standard output keeps its form, and nothing is printed to standard error for a name that is not empty.
