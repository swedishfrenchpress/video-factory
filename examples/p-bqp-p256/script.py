"""Narration: (id, on-screen text, spoken text). v4 adds the NSA advisory list and the Schneier report to claim two."""
BEATS = [('0', 'Before we start: this video was made with AI, prompted to cite accurate sources and flag speculation. It can still contain errors, so treat it as a study guide and check the sources yourself.', 'Before we start: this video was made with AI, prompted to cite accurate sources and flag speculation. It can still contain errors, so treat it as a study guide, and check the sources yourself.'),
 ('1', "Did someone just break the internet's encryption?", "Did someone just break the internet's encryption?"),
 ('h2', 'This week, crypto Twitter caught fire over two claims: that P = BQP, and that the P-256 curve is broken.', 'This week, crypto Twitter caught fire over two claims: that P equals B Q P, and that the P two fifty-six curve is broken.'),
 ('h3', "Behind both sits an older suspicion: that the NSA built a backdoor into that curve. Let's take them one at a time.", "Behind both sits an older suspicion: that the NSA built a backdoor into that curve. Let's take them one at a time."),
 ('8', 'Claim one came from Martin Shkreli, who posted it on X, quoting headlines from his own company, Godel Terminal.', 'Claim one came from Martin Shkreli, who posted it on X, quoting headlines from his own company, Gerdel Terminal.'),
 ('9', 'The headlines, credited only to unnamed sources, said OpenAI disclosed P equals BQP to the intelligence community, with an algorithm that is presently galactic, meaning too slow to use.', 'The headlines, credited only to unnamed sources, said OpenAI disclosed P equals B Q P to the intelligence community, with an algorithm that is presently galactic, meaning too slow to use.'),
 ('m', 'So what would P = BQP actually mean?', 'So what would P equals B Q P actually mean?'),
 ('3', 'P is every problem a normal computer can solve fast.', 'P is every problem a normal computer can solve fast.'),
 ('4', 'BQP is every problem a quantum computer can solve fast.', 'B Q P is every problem a quantum computer can solve fast.'),
 ('5', 'Most experts think BQP is bigger, but nobody has proven it either way.', 'Most experts think B Q P is bigger, but nobody has proven it either way.'),
 ('6', 'RSA and elliptic-curve encryption rely on puzzles that seem to live only in that outer ring.', 'RSA and elliptic curve encryption rely on puzzles that seem to live only in that outer ring.'),
 ('7', 'If P equals BQP, the rings merge, and in theory a normal laptop could break them too.', 'If P equals B Q P, the rings merge, and in theory, a normal laptop could break them too.'),
 ('22', "But OpenAI's Dan Roberts and Mark Chen both said OpenAI has no such result.", "But OpenAI's Dan Roberts and Mark Chen both said OpenAI has no such result."),
 ('v1', 'So claim one is unproven.', 'So claim one is unproven.'),
 ('10', 'Claim two came about nine minutes later: the P-256 curve has a practical break, again citing sources.', 'Claim two came about nine minutes later: the P two fifty-six curve has a practical break, again citing sources.'),
 ('w', 'P-256 is an elliptic curve that NIST published in 2000, used in the certificates that secure websites.', 'P two fifty-six is an elliptic curve that Nist published in two thousand, used in the certificates that secure websites.'),
 ('19', 'No practical break of P-256 has been publicly shown.', 'No practical break of P two fifty-six has been publicly shown.'),
 ('23', "Still, Google says Chrome intends to stop trusting P-256 certificate authorities in March 2027, citing emerging attacks it didn't describe.", "Still, Google says Chrome intends to stop trusting P two fifty-six certificate authorities in March twenty twenty-seven, citing emerging attacks it didn't describe."),
 ('n1',
  "A second signal: this week's NSA advisory tells national security systems to check for algorithms it has not approved, including elliptic curves other than P-384 or P-521. That covers P-256.",
  "A second signal: this week's NSA advisory tells national security systems to check for algorithms it has not approved, including elliptic curves other than P three eighty-four or P five twenty-one. That covers P two fifty-six."),
 ('n2',
  "Then Bruce Schneier. On December 3, the day before Shkreli's posts, he wrote that the list points to a break in elliptic curve systems. In a later edit, he added that a source he calls reliable told him P-256 was broken. He also said cryptographers use that word differently, and that he doesn't know the details.",
  "Then, Bruce Schneier. On December third, the day before Shkreli's posts, he wrote that the list points to a break in elliptic curve systems. In a later edit, he added that a source he calls reliable told him P two fifty-six was broken. He also said cryptographers use that word differently, and that he doesn't know the details."),
 ('v2', 'So claim two is reported, but not shown.', 'So claim two is reported, but not shown.'),
 ('11', 'Now the older suspicion. P-256 was built from seeds the NSA supplied with no explanation.', 'Now the older suspicion. P two fifty-six was built from seeds the NSA supplied with no explanation.'),
 ('12', "Those seeds were hashed into the curve's numbers, meant to show nobody picked them on purpose.", "Those seeds were hashed into the curve's numbers, meant to show nobody picked them on purpose."),
 ('13', 'But for decades, nobody knew where the seeds themselves came from.', 'But for decades, nobody knew where the seeds themselves came from.'),
 ('14', 'Some feared the NSA tried seed after seed until one hid a secret weakness, though cryptographers Koblitz and Menezes called that highly implausible.', 'Some feared the NSA tried seed after seed until one hid a secret weakness, though cryptographers Koblitz and Menezes called that highly implausible.'),
 ('15', 'That fear has history in Dual EC, a NIST random number generator built on curves including P-256.', 'That fear has history in Dual E C, a Nist random number generator built on curves including P two fifty-six.'),
 ('16',
  'Its two fixed points, called P and Q, came with no explanation, and in 2007 two Microsoft researchers showed whoever chose them could predict its output. That year, Bruce Schneier warned in Wired not to use it under any circumstances.',
  'Its two fixed points, called P and Q, came with no explanation, and in two thousand seven, two Microsoft researchers showed whoever chose them could predict its output. That year, Bruce Schneier warned in Wired not to use it under any circumstances.'),
 ('17',
  'In 2013, reporting on Snowden documents described Bullrun, an NSA effort that included covertly weakening encryption standards. The New York Times reported that leaked memos suggested the NSA had built that backdoor into Dual EC. NIST advised against using it, and removed it in 2014.',
  'In twenty thirteen, reporting on Snowden documents described Bullrun, an NSA effort that included covertly weakening encryption standards. The New York Times reported that leaked memos suggested the NSA had built that backdoor into Dual E C. Nist advised against using it, and removed it in twenty fourteen.'),
 ('18', "That backdoor lived in the generator's points; the curve itself was never shown to be weak. And those points, P and Q, have nothing to do with the P in P = BQP.", "That backdoor lived in the generator's points; the curve itself was never shown to be weak. And those points, P and Q, have nothing to do with the P in P equals B Q P."),
 ('20', 'In October, Anthropic said its AI traced the P-256 seed to a 1997 random number generator, and cryptographer Filippo Valsorda reproduced it.', 'In October, Anthropic said its AI traced the P two fifty-six seed to a nineteen ninety-seven random number generator, and cryptographer Filippo Valsorda reproduced it.'),
 ('21', 'Anthropic said that makes it more confident the curves have no backdoor, though why this seed was picked over another valid one is still unexplained.', 'Anthropic said that makes it more confident the curves have no backdoor, though why this seed was picked over another valid one is still unexplained.'),
 ('v3', 'So a P-256 backdoor is unproven too.', 'So a P two fifty-six backdoor is unproven too.'),
 ('31', 'So what did the NSA actually say?', 'So what did the NSA actually say?'),
 ('32', 'On December 2, it said AI companies had disclosed discoveries that impact some cryptography in use, and told national security systems to speed up their move to post-quantum.', 'On December second, it said AI companies had disclosed discoveries that impact some cryptography in use, and told national security systems to speed up their move to post-quantum.'),
 ('33', 'The same day, the NSA, CISA and the White House cyber office said these advances do not present an immediate and widespread threat.', 'The same day, the NSA, CISA and the White House cyber office said these advances do not present an immediate and widespread threat.'),
 ('34', 'Bottom line: P = BQP is unproven, a P-256 break is reported but not shown, and a P-256 backdoor is unproven.', 'Bottom line: P equals B Q P is unproven, a P two fifty-six break is reported but not shown, and a P two fifty-six backdoor is unproven.'),
 ('35', 'That is where the evidence stands today. The sources follow.', 'That is where the evidence stands today. The sources follow.')]

# Voice settings for kit/tts.py. FIX patches phonemes the engine gets wrong (Shkreli, Goedel, CISA).
VOICE, SPEED = "am_michael", 1.10
FIX = {"ˌɛsˈeɪtʃkɹˈɛli": "ʃkɹˈɛli", "dʒˈɜːdəl": "ɡˈɜːdəl", "sˈiːsə": "sˈɪsə"}

# Music for kit/audio.py: the pad changes chord when these beats start.
MUSIC_SECTIONS = ["8", "3", "10", "11", "15", "20", "31", "34"]
MUSIC_CHORDS = ["Dm", "Dm", "Bb", "Gm", "Am", "F", "C", "Bb", "Dm"]
