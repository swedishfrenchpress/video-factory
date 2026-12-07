"""Writes a video's SOURCES.md from its sources.py, so the list in the repo matches the end credits.

Usage: sources_md.py <video_dir> "Video title" [retrieved date]
Add sections by hand below the generated list (exact excerpts shown on screen, what is reported and what is not).
"""
import os, sys
V = os.path.abspath(sys.argv[1]); sys.path.insert(0, V)
from sources import S, ORDER
title = sys.argv[2] if len(sys.argv) > 2 else os.path.basename(V)
date = sys.argv[3] if len(sys.argv) > 3 else "(add the date)"
out = [f'# Sources for "{title}"', "",
       "This video was generated with AI. It was prompted to cite accurate sources and to label speculation, but it can still contain "
       "errors, misattributions or hallucinations. Treat it as a study guide and check each source yourself.", "",
       f"Every on-screen claim maps to one of these. Retrieved {date}.", ""]
out += [f"{i}. {S[k][1]}. https://{S[k][2]}" for i, k in enumerate(ORDER, 1)]
open(os.path.join(V, "SOURCES.md"), "w").write("\n".join(out) + "\n")
print("wrote", os.path.join(V, "SOURCES.md"), len(ORDER), "sources")
