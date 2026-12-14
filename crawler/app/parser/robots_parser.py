import re


class RobotsParser:
    @staticmethod
    def parse(content: str) -> dict | None:
        if not content or not content.strip():
            return None

        rules = {
            "allow": [],
            "disallow": [],
            "delay": 0,
        }

        flags = re.MULTILINE | re.IGNORECASE

        allows = re.findall(r"^[ \t]*Allow:[ \t]*(\S+)", content, flags)
        disallows = re.findall(r"^[ \t]*Disallow:[ \t]*(\S+)", content, flags)

        if allows:
            rules["allow"] = allows

        if disallows:
            rules["disallow"] = disallows

        delay_match = re.search(r"^[ \t]*Crawl-delay:[ \t]*(\d+(?:\.\d+)?)", content, flags)

        if delay_match:
            raw_delay = delay_match.group(1)
            rules["delay"] = float(raw_delay) if "." in raw_delay else int(raw_delay)

        return rules

    @staticmethod
    def is_allowed(url: str, rules: dict | None) -> bool:
        if not rules:
            return True

        from urllib.parse import urlparse

        path = urlparse(url).path or "/"
        matching_allow = [
            rule for rule in rules.get("allow", [])
            if rule and path.startswith(rule)
        ]
        matching_disallow = [
            rule for rule in rules.get("disallow", [])
            if rule and path.startswith(rule)
        ]

        longest_allow = max((len(rule) for rule in matching_allow), default=-1)
        longest_disallow = max((len(rule) for rule in matching_disallow), default=-1)

        if longest_allow >= longest_disallow:
            return longest_allow != -1 or longest_disallow == -1
        return False