# P = BQP and P-256: sources explained

The video was generated with AI. It can contain errors, misattributions or hallucinations, so treat this list as a starting point and open each source yourself. Links were retrieved on 5 Dec 2026.

## Claim 1: P = BQP

1. **Martin Shkreli, post on X, 4 Dec 2026, 19:54:47 UTC**
   https://x.com/MartinShkreli/status/2128941103760220336
   The post that started it: he relays Godel Terminal headlines, credited to unnamed sources, saying OpenAI disclosed P = BQP to the intelligence community.

2. **Martin Shkreli, X profile bio**
   https://x.com/MartinShkreli
   His bio names him as founder and CEO of Godel Terminal, which is why the video says the headlines came from his own company.

3. **R. Lipton and K. Regan, "Galactic Algorithms", 2010**
   https://rjlipton.com/2010/10/23/galactic-algorithms
   Explains the term "galactic": an algorithm that works on paper but is far too slow to ever run in practice.

4. **E. Bernstein and U. Vazirani, "Quantum Complexity Theory", SIAM J. Comput., 1997**
   https://doi.org/10.1137/S0097539796300921
   The paper that defined BQP and showed that everything in P is also in BQP.

5. **R. de Wolf, "Quantum Computing: Lecture Notes"**
   https://arxiv.org/abs/1907.09415
   A standard textbook-style reference for the view that BQP is believed to be larger than P, though nobody has proven it.

6. **P. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer", 1997**
   https://doi.org/10.1137/S0097539795293172
   Shows that a quantum computer can quickly solve the two puzzles RSA and elliptic-curve encryption rely on.

7. **Dan Roberts (OpenAI), post on X, 4 Dec 2026, 23:33:32 UTC**
   https://x.com/danintheory/status/2128996152158904401
   An OpenAI researcher saying the company does not have this result.

8. **Mark Chen (OpenAI), post on X, 5 Dec 2026, 01:57:35 UTC**
   https://x.com/markchen90/status/2129032404861907422
   A second OpenAI denial, saying OpenAI has not proved P = BQP.

## Claim 2: P-256 is broken

9. **Martin Shkreli, post on X, 4 Dec 2026, 20:03:20 UTC**
   https://x.com/MartinShkreli/status/2128943255794630676
   The second post, 8 minutes 33 seconds after the first, claiming the P-256 curve has a practical break and again citing unnamed sources.

10. **NIST FIPS PUB 186-2, Digital Signature Standard, 27 Jan 2000**
    https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub186-2.pdf
    The official standard that published the P-256 curve, including the seed it was generated from.

11. **OfficeChai, with Nacionale, reporting on the claims, 4 to 5 Dec 2026**
    https://officechai.com/ai/martin-shkreli-claims-openai-has-disclosed-a-pbqp-result-to-us-intelligence-says-p-256-curve-has-a-practical-break
    News coverage noting that nobody has backed up the claim or demonstrated a break of P-256.

12. **Chrome Security Team, "Keeping HTTPS connections safe in Chrome", Google blog, 3 Dec 2026**
    https://blog.google/security/keeping-https-connections-safe-in-chrome
    Google's announcement that Chrome intends to stop trusting certificate authority keys using P-256 from 15 Mar 2027, mentioning emerging attacks without describing them.

13. **NSA, "Immediate Actions to Push Toward Post-Quantum", Cybersecurity Advisory, Dec 2026**
    https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF
    The advisory whose inventory step lists elliptic curves other than P-384 or P-521 among algorithms to check for, which covers P-256 by exclusion. The wording is taken from Schneier's quotation of it.

14. **B. Schneier, "NSA Urging Rapid Transition to Post-Quantum Cryptography", Schneier on Security, 3 Dec 2026**
    https://schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html
    Schneier's reading that the NSA list points to a break in elliptic curve systems, and his undated edit relaying a reliable source that P-256 was broken, with his caveats.

## Older suspicion: a backdoor in P-256

15. **Anthropic Frontier Red Team, "ECDSA curve origins", 16 Oct 2026**
    https://anthropic.com/research/ecdsa-curve-origins
    Anthropic's report that its AI traced the P-256 seed to a 1997 random number generator, which it says makes a backdoor less likely.

16. **F. Valsorda, "Announcing the NIST Elliptic Curves Seeds Bounty", 2023**
    https://words.filippo.io/seeds-bounty
    A cryptographer's bounty to find where the unexplained NIST seeds came from, showing the question was still open in 2023.

17. **F. Valsorda, "The NIST Elliptic Curves Seeds Bounty Has Been Claimed", 16 Oct 2026**
    https://words.filippo.io/seeds-solved
    Valsorda confirming he reimplemented the algorithm himself to verify Anthropic's finding.

18. **N. Koblitz and A. Menezes, "A Riddle Wrapped in an Enigma", IACR ePrint 2015/1018**
    https://eprint.iacr.org/2015/1018
    Two cryptographers examine the fear that the NSA searched for a weak seed and call it highly implausible.

## Dual EC: why the suspicion exists

19. **B. Schneier, "Did NSA Put a Secret Backdoor in New Encryption Standard?", Wired, 15 Nov 2007**
    https://schneier.com/essays/archives/2007/11/did_nsa_put_a_secret.html
    Explains the 2007 finding that whoever chose Dual EC's two points could predict its output, and advises not to use it.

20. **M. Green, "The Many Flaws of Dual_EC_DRBG", 18 Sep 2013**
    https://blog.cryptographyengineering.com/2013/09/18/the-many-flaws-of-dualecdrbg
    A cryptographer's plain-language walkthrough of how Dual EC works and why the weakness sits in its points, not in the curve.

21. **ProPublica with The New York Times and The Guardian, "The NSA's Secret Campaign to Crack, Undermine Internet Security", 5 Sep 2013**
    https://propublica.org/article/the-nsas-secret-campaign-to-crack-undermine-internet-encryption
    Reporting on Snowden documents that describes Bullrun, an NSA effort that included weakening encryption standards.

22. **The New York Times (Bits), "Government Announces Steps to Restore Confidence on Encryption Standards", 10 Sep 2013**
    https://bits.blogs.nytimes.com/2013/09/10/government-announces-steps-to-restore-confidence-on-encryption-standards
    Reports that leaked memos suggest the NSA built the backdoor into Dual EC.

23. **NIST, Supplemental ITL Bulletin for September 2013**
    https://csrc.nist.gov/files/pubs/shared/itlb/itlbul2013-09-supplemental.pdf
    NIST's own notice recommending that Dual EC no longer be used and reopening the standard for public review.

24. **J. Menn, "Secret contract tied NSA and security industry pioneer", Reuters, 20 Dec 2013**
    https://reuters.com/article/2013/12/20/us-usa-security-rsa-idUSBRE9BJ1C220131220
    Reports that the NSA paid RSA $10 million to make Dual EC a default in its software.

25. **RSA statement, 22 Dec 2013, as quoted by Princeton CITP**
    https://blog.citp.princeton.edu/2013/12/23/rsa-doesnt-quite-deny-undermining-customers-crypto
    RSA's response denying it entered a secret contract, included so the Reuters report is shown with the denial.

26. **NIST, "NIST Removes Cryptography Algorithm from Random Number Generator Recommendations", 21 Apr 2014**
    https://nist.gov/node/395286
    NIST's announcement that it removed Dual EC from its recommendations.

## What the NSA said

27. **NSA, "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems", 2 Dec 2026**
    https://nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430
    The NSA press release saying discoveries disclosed by AI companies are a significant threat to some cryptography, and telling national security systems to speed up their move to post-quantum.

28. **Joint Statement from ONCD, NSA and CISA, 2 Dec 2026**
    https://nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453
    A same-day statement from three agencies saying the advances do not present an immediate and widespread threat.
