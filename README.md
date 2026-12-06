# AC

My honest attempt to gather as many `AC`'s as possible. Conviniently, AC is also an acronym of advent of code which
I'm currently solving in 2026. Each folder represent one [programming platform](https://en.wikipedia.org/wiki/Competitive_programming#Online_platforms).
This collection is by no means complete, I threw away most of the code I wrote, which is a shame, I wanted to see how I did when I was younger...


[projecteuler]() overview:

### [AoC](https://adventofcode.com/)

Overview:
2026 stars: 10* / 24*


They don't want us to share the input files. And encrypted zip is weak, so use this to decrypt if you the password.
```bash
# encrypt (password in password manager)
tar -czf - input | openssl enc -aes-256-cbc -salt -pbkdf2 -iter 200000 -out input.tar.gz.enc
# decrypt and decompress
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in input.tar.gz.enc | tar -xzf -
```
