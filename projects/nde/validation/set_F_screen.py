"""Set F: the word screen that adds accounts the extractor marked as giving no age reference.
An account is added if its narrative contains any of these age expressions. Fixed before coding."""
import re

NUM = (r"(?:\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|"
       r"sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty)"
       r"(?:[- ](?:one|two|three|four|five|six|seven|eight|nine))?")
SCREEN = re.compile(
    r"\b" + NUM + r"[- ]years?[- ]old\b"
    r"|\bage (?:of )?" + NUM + r"\b|\baged " + NUM + r"\b|\byears of age\b"
    r"|\bas an? (?:small |little |young )?(?:child|kid|baby|toddler|infant|teen|teenager|boy|girl)\b"
    r"|\bwhen I was (?:a )?(?:small |little |young )?(?:child|kid|baby|toddler|teen|teenager|boy|girl|" + NUM + r")\b"
    r"|\bin my (?:early |mid |late )?(?:teens|twenties|thirties|forties|fifties|sixties|seventies|20s|30s|40s|50s|60s|70s)\b"
    r"|\bmiddle[- ]aged\b|\bteenager\b|\bhigh school\b"
    r"|\b(?:\d{1,2}(?:st|nd|rd|th)|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth) grade\b",
    re.I)
