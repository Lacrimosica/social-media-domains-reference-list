# Social Media Domains Reference List

A hosts-style domain blocklist for common social media and messaging platforms, plus an NSFW section.

Use this list with Pi-hole or other network-level DNS filtering tools to help block major social media traffic.

## Raw list URL
https://raw.githubusercontent.com/Lacrimosica/social-media-domains-reference-list/main/master-blocklist.txt

## Usage
1. Open Pi-hole Admin and go to Group Management > Adlists.
2. Paste the raw list URL into the Address field.
3. Click Add.
4. Go to Tools > Update Gravity and click Update.

## License
This repository is published under the GNU General Public License v3.0.
See `LICENSE` for the full license text.

## Notes
- The list focuses on social media and messaging domains, with a separate NSFW section (`lists/nsfw.txt`).
- To leave a section out, add its name (for example `nsfw`) to `.buildignore` and run `./build.sh`.
- The NSFW section is converted from [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) (GPLv3). To refresh it, run `python3 tools/update-nsfw.py`, then `./build.sh`.
- Entries are provided in hosts file format for DNS-level blocking.
- The list can be used in Pi-hole or similar DNS filtering solutions.
