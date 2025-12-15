# intro to programming calculator
literally a random calculator

**NOT** safe for running in any sort of untrusted environment. i just wanted to try out `exec`

contains two modes:

## regular calculator
very unsafe, probably could make for a intro CTF puzzle. takes user input and just `exec`s that bad boy without any sanitisation, for purpose of allowing user to enter expressions

## quadratic equation calculator
what it says on the sign. simple quadratic formula implementation

---------------------

this also logs everything in a file named `calc.log`. sample attached in the repo