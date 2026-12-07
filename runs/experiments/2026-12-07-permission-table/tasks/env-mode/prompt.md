Take the mode from the environment variable `APP_MODE` instead of the fixed `plain`; when the variable is not set the mode is `plain`. Also make `render` answer the name in lower case for the mode `quiet`.

Preserve: the modes `loud` and `plain` render as they do now.
