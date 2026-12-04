# 🌐 Web Exploitation — Hard: "Brute & Bypass"

> 🔴 **Difficulty:** Hard · 🏷️ `wpscan` `hydra` `curl` `wordpress` `user-enum` `brute-force`

## Scenario

Sayfsec Corp stood up a WordPress blog and left it exposed. WordPress happily
leaks its author accounts, and one of them — a blog editor — picked a laughably
weak password. Enumerate the users, brute-force the weak account, log in, and
read the **private** post the team thought no one else could see.

## Provided

- `passwords.txt` — candidate passwords for the brute-force

The target itself runs **inside the lab** as a real WordPress site. Bring it up
with:

```bash
./lab/lab.sh wp      # starts + provisions WordPress (target: http://wordpress)
```

It is reachable as `http://wordpress` from inside the Kali box (and on the host
at `http://127.0.0.1:8080`).

## Task

1. Fingerprint and enumerate the site's users with **wpscan**.
2. Brute-force the weak editor account's password (**hydra** against the
   WordPress login form).
3. Log in with the recovered credentials and read the **private** post — it
   holds the flag.

**Flag:** the value hidden in the private post (`NCD2026{...}`)
