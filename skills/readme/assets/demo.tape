# Makes the terminal clip of the README again.
# Usage, from the root of the project: vhs docs/showcase/demo.tape
Output docs/showcase/demo.gif

# Stop when the tool is not installed. Change "ls" in this file to your tool.
Require ls

Set Shell bash
Set FontSize 24
Set Width 1000
Set Height 480
Set Padding 24
Set TypingSpeed 60ms

# Steps between Hide and Show are not in the clip.
Hide
Type "export PS1='$ ' && clear"
Enter
Show

Type "ls"
Sleep 500ms
Enter
# For a slow command, use Wait+Screen with a pattern from its last line.
Sleep 2s
