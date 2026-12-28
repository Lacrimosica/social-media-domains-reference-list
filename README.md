# DNS Blocklists

A hosts-style domain blocklist for common social media and messaging platforms, plus an NSFW section.

Use this list with Pi-hole or other network-level DNS filtering tools to help block major social media traffic.

## Raw list URL
https://raw.githubusercontent.com/Lacrimosica/dns-blocklists/main/master-blocklist.txt

## Usage
1. Open Pi-hole Admin and go to Group Management > Adlists.
2. Paste the raw list URL into the Address field.
3. Click Add.
4. Go to Tools > Update Gravity and click Update.

## Automatic updates
A weekly GitHub Action (`.github/workflows/discover.yml`) runs `tools/discover.py`, which
checks certificate transparency logs (crt.sh) for YouTube hostnames missing from
`lists/youtube.txt`. If it finds any, it opens a pull
request titled "Discovered YouTube domains". Review the PR before merging: a discovered name
is not guaranteed to belong to YouTube. If nothing new is found, no pull request is opened.

To reject a name for good, add it to `tools/youtube-rejected.txt` with a short reason and
remove it from `lists/youtube.txt`. It will not be suggested again.

Hosts covered by a wildcard certificate, such as `www.youtube.com`, do not show up in these
logs, so they have to be added by hand.

To check locally without changing anything:
```
python3 tools/discover.py
```

## Changing a list
Edit the files in `lists/` and leave `master-blocklist.txt` out of your pull request. After a
merge to main, a GitHub Action (`.github/workflows/build.yml`) rebuilds it and commits the result.
Run `./build.sh` only if you want to preview the result locally.

## License
This repository is published under the GNU General Public License v3.0.
See `LICENSE` for the full license text.

## Notes
- The list focuses on social media and messaging domains, with a separate NSFW section (`lists/nsfw.txt`).
- To leave a section out, add its name (for example `nsfw`) to `.buildignore`.
- The NSFW section is converted from [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) (GPLv3). To refresh it, run `python3 tools/update-nsfw.py`.
- Entries are provided in hosts file format for DNS-level blocking.
- The list can be used in Pi-hole or similar DNS filtering solutions.
