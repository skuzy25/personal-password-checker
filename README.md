[README.md](https://github.com/user-attachments/files/35850298/README.md)
# Personal Password Checker

**Stepan Kuznetsov | CYB 125 Final Project | Python**

## The Problem

A lot of people make passwords from their own info, like their name, birth year or favorite team. A password like `Kuzy2004!` looks strong because it has a capital, numbers and a symbol, but it's easy to guess if someone knows a little about you.

I picked this because I'm a cybersecurity student and a hockey player, so a lot of my info (name, team, number) is already public.

## What the Program Does

First it asks you a few questions about yourself. Then you type a password, and it checks 3 rules:

1. **Length**: at least 15 characters, or 8 if you use MFA
2. **Common**: it can't be a common password like `password` or `qwerty`
3. **Personal**: it can't have your personal info in it, even if you swap letters for symbols, like `@` for `a`

If it passes all 3, the password is **STRONG**. If not, it's **WEAK** and you get a tip.

I got the length rules from NIST's password guidelines (SP 800-63B-4), which say length matters more than adding symbols.

## How to Run It

You need Python 3. Open a terminal in this folder and type:

```
python password_checker.py
```

## Example

```
=== Personal Password Checker ===
Answer a few questions. Press Enter to skip one.
Nothing you type is saved.

First name: Kuzy
Last name: Smith
Birth year: 2004
Favorite team: Pumas
Pet's name:
City: Utica
Do you use MFA on this account? (y/n): y

Type a password to check (it stays hidden):

[PASS] Length: 9 characters
[PASS] Common: not a common password
[FAIL] Personal: contains your info: Kuzy, 2004

Result: WEAK password (2/3)
Tip: try a long passphrase like 'copper lamp river jacket'
```

## How the Code Works

- `make_simple()` makes the text lowercase and changes `0` to `o`, `@` to `a` and so on, so tricks like `P@ssw0rd` still get caught.
- `check_length()`, `check_common()` and `check_personal()` each check one rule. They print PASS or FAIL and return `True` or `False`.
- The main program asks the questions with `input()`, reads the password with `getpass` so it isn't shown on screen, adds up the score and prints the result. A `while` loop lets you check more than one password.

## What I Learned

- How to split a program into functions that each do one thing
- How to use lists, loops, `if` statements and `input()` in Python
- How `getpass` hides what you type
- That newer password advice (NIST) cares more about length than symbols
- That a password can look complicated and still be easy to guess

## Source

NIST SP 800-63B-4: https://pages.nist.gov/800-63-4/sp800-63b/authenticators
